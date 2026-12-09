#!/usr/bin/env python3
"""Internal Supabase sync and telemetry upload pipeline for the Raspberry Pi.

Mirrors the network-master + display-v9 database contract without altering the
kiosk UI or blocking local CSV logging:
  1. Authenticates via POST /rest/v1/rpc/authenticate using the device token.
  2. Pulls devices, device_config, experiments (top 16), and latest reading
     experiment_id over verified HTTPS.
  3. Computes the next experiment id as max(latest, cfgmax, 0) + 1 (at least 1)
     whenever CSV logging starts, freezing it for that run.
  4. Samples present bottles on a fixed grid (experiments.sample_interval_s or
     30 s default), maps 1-based bottle ids (1..4) to 0-based DB ids (0..3),
     converts invalid sensor sentinels to JSON null, and buffers up to 1200
     rows in RAM.
  5. Flushes batches of up to 24 rows sharing a sample timestamp through
     POST /rest/v1/rpc/push_readings with idempotent retries and backoff.
"""

from __future__ import annotations

from collections import deque
from datetime import datetime, timezone
import json
import math
import os
import random
import re
import ssl
import threading
import time
from typing import Any, Callable
import urllib.error
import urllib.request


DEFAULT_SUPABASE_URL = "https://mdjpqjkduyexrlimepmb.supabase.co"
DEFAULT_SUPABASE_ANON_KEY = "sb_publishable_oBhy37ygaFxOOhO69c-lww_5R8FcEwB"
DEFAULT_DEVICE_TOKEN = "RUSIM_DEVEL_TOKEN"

MIN_SAMPLE_UNIX = 1735689600  # 2025-01-01T00:00:00Z
MAX_FUTURE_SKEW_S = 600
SESSION_RENEW_MARGIN_S = 300
HTTP_TIMEOUT_S = 10.0

DEFAULT_SAMPLE_INTERVAL_S = 30.0
MIN_SAMPLE_INTERVAL_S = 5.0
BOOT_RETRY_INTERVAL_S = 5.0
PASS_INTERVAL_S = 30.0
RETRY_BASE_S = 5.0
RETRY_MAX_S = 300.0
MAX_QUEUE_ROWS = 1200
MAX_PUSH_BATCH = 24
DEFAULT_FLUSH_ROUNDS = 2
MAX_FLUSH_ROUNDS = 16
MAX_BODY_BYTES = 65536

VALID_BOTTLE_IDS = (1, 2, 3, 4)
PH_SENTINELS = (-1.0,)
PRESSURE_SENTINELS = (-1.0,)
TEMP_SENTINELS = (-999.0,)
CO2_SENTINELS = (-1.0, -2.0)
CH4_SENTINELS = (-1.0,)

_HEX_RE = re.compile(r"^[0-9a-fA-F]{32,64}$")
_ISO_RE = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})"
    r"(?:\.\d+)?(Z|[+-]\d{2}:\d{2})$"
)


def parse_iso_utc(value: Any) -> int | None:
    """Parse an explicit-timezone ISO-8601 timestamp into UTC Unix seconds."""
    if not isinstance(value, str):
        return None
    text = value.strip()
    match = _ISO_RE.match(text)
    if not match:
        return None
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        return None
    epoch = int(dt.astimezone(timezone.utc).timestamp())
    if epoch < 946684800 or epoch > 4102444800:  # 2000..2100
        return None
    return epoch


def format_utc_timestamp(unix_ts: int) -> str:
    """Format UTC Unix seconds as YYYY-MM-DDTHH:MM:SSZ."""
    return datetime.fromtimestamp(int(unix_ts), tz=timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def sanitize_sensor_value(
    val: Any, sentinels: tuple[float, ...], min_exclusive: float | None = None
) -> float | None:
    """Convert non-finite or sentinel readings to None (JSON null)."""
    if val is None or isinstance(val, bool):
        return None
    try:
        num = float(val)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(num):
        return None
    if num in sentinels:
        return None
    if min_exclusive is not None and num <= min_exclusive:
        return None
    return num


def compute_next_experiment_id(
    db_latest: int, cfg_max: int, max_pushed_exp: int = -1
) -> int:
    """Mirror display-v9 next-id calculation: max(latest, cfgmax) + 1."""
    latest_base = db_latest if db_latest >= 0 else 0
    base = max(latest_base, cfg_max, max_pushed_exp)
    return max(1, base + 1)


def push_flush_budget(sample_interval_s: float) -> int:
    """Compute max upload rounds per 30 s pass, matching network-master."""
    period = max(MIN_SAMPLE_INTERVAL_S, float(sample_interval_s))
    if period >= PASS_INTERVAL_S:
        return DEFAULT_FLUSH_ROUNDS
    per_cycle = math.ceil(PASS_INTERVAL_S / period)
    return min(MAX_FLUSH_ROUNDS, max(DEFAULT_FLUSH_ROUNDS, 2 * per_cycle + 1))


def build_push_rows(
    bottles: list[dict[str, Any]],
    experiment_id: int,
    sample_unix: int,
    bottle_count: int,
) -> tuple[list[dict[str, Any]], int]:
    """Convert 1-based slave bottle dicts into 0-based push_readings rows."""
    rows: list[dict[str, Any]] = []
    skipped = 0
    by_id: dict[int, dict[str, Any]] = {}
    for b in bottles:
        if not isinstance(b, dict):
            continue
        b_id = b.get("id")
        if isinstance(b_id, bool) or not isinstance(b_id, int):
            continue
        if b_id not in VALID_BOTTLE_IDS:
            continue
        by_id[b_id] = b

    for b_id in sorted(by_id):
        db_bottle_id = b_id - 1
        if bottle_count > 0 and db_bottle_id >= bottle_count:
            skipped += 1
            continue
        b = by_id[b_id]
        rows.append(
            {
                "bottle_id": db_bottle_id,
                "experiment_id": int(experiment_id),
                "sample_unix": int(sample_unix),
                "ph": sanitize_sensor_value(b.get("ph"), PH_SENTINELS),
                "pressure": sanitize_sensor_value(b.get("press"), PRESSURE_SENTINELS),
                "temp": sanitize_sensor_value(
                    b.get("temp"), TEMP_SENTINELS, min_exclusive=-50.0
                ),
                "co2": sanitize_sensor_value(b.get("co2"), CO2_SENTINELS),
                "ch4": sanitize_sensor_value(b.get("methane"), CH4_SENTINELS),
            }
        )
        if len(rows) >= MAX_PUSH_BATCH:
            break
    return rows, skipped


def classify_http_error(status_code: int, body_text: str) -> tuple[str, str]:
    """Classify a PostgREST/Supabase error into (fault_kind, sqlstate)."""
    sqlstate = ""
    if body_text:
        try:
            parsed = json.loads(body_text)
            if isinstance(parsed, dict) and isinstance(parsed.get("code"), str):
                sqlstate = parsed["code"]
        except ValueError:
            pass

    if status_code in (401, 403) or sqlstate in ("28000", "28P01", "42501"):
        return "auth", sqlstate
    if status_code == 429 or status_code >= 500 or status_code == 0:
        return "net", sqlstate
    if sqlstate.startswith(("22", "23")):
        return "payload", sqlstate
    if status_code == 404:
        return "schema", sqlstate
    if 400 <= status_code < 500:
        return "payload", sqlstate
    return "net", sqlstate


def parse_retry_after(headers: Any) -> int:
    """Parse integer Retry-After seconds from response headers."""
    if not headers:
        return 0
    raw = headers.get("Retry-After") or headers.get("retry-after")
    if not raw:
        return 0
    try:
        secs = int(str(raw).strip())
        return max(0, min(secs, 3600))
    except ValueError:
        return 0


class DbSyncManager:
    """Background Supabase config-pull and reading-upload manager."""

    def __init__(
        self,
        supabase_url: str | None = None,
        anon_key: str | None = None,
        device_token: str | None = None,
        is_clock_synced: Callable[[], bool] | None = None,
        time_fn: Callable[[], float] | None = None,
        monotonic_fn: Callable[[], float] | None = None,
        ssl_context: ssl.SSLContext | None = None,
        log_fn: Callable[[str], None] | None = None,
    ) -> None:
        self.supabase_url = (
            supabase_url
            if supabase_url is not None
            else os.environ.get("RUSIM_SUPABASE_URL", DEFAULT_SUPABASE_URL)
        ).rstrip("/")
        self.anon_key = (
            anon_key
            if anon_key is not None
            else os.environ.get("RUSIM_SUPABASE_ANON_KEY", DEFAULT_SUPABASE_ANON_KEY)
        )
        self.device_token = (
            device_token
            if device_token is not None
            else os.environ.get("RUSIM_DEVICE_TOKEN", DEFAULT_DEVICE_TOKEN)
        )
        self._is_clock_synced = is_clock_synced or (
            lambda: self._time() >= MIN_SAMPLE_UNIX
        )
        self._time = time_fn or time.time
        self._monotonic = monotonic_fn or time.monotonic
        self._ssl_context = ssl_context or ssl.create_default_context()
        self._log = log_fn or print

        self._lock = threading.Lock()
        self._wake_event = threading.Event()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

        # Session & config state
        self._session_token = ""
        self._session_device_id: int | None = None
        self._session_expiry_unix = 0
        self._queue_device_id: int | None = None
        self._db_bottle_count = -1
        self._last_cfg_mismatch_logged: tuple[int, int] | None = None
        self._experiments: dict[int, dict[str, Any]] = {}
        self._cfg_max = -1
        self._db_latest = -2  # -2 unknown, -1 empty readings, >=0 latest id
        self._max_pushed_exp_id = -1
        self._max_queued_exp_id = -1
        self._config_ready = False
        self._fault = "none"

        # Active run & enqueue state
        self._run_requested = False
        self._run_active = False
        self._run_experiment_id = -1
        self._run_sample_interval_s = DEFAULT_SAMPLE_INTERVAL_S
        self._next_enqueue_mono: float | None = None
        self._last_queued_unix = 0

        # Upload queue & backoff state
        self._queue: deque[dict[str, Any]] = deque(maxlen=MAX_QUEUE_ROWS)
        self._drops = 0
        self._bottle_skips = 0
        self._ack_rounds = 0
        self._backoff_s = 0.0
        self._next_push_mono = 0.0
        self._purged_for_count = -1
        self._last_skip_logged = 0

    def start(self) -> None:
        """Start the background DB sync daemon thread once."""
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                return
            self._stop_event.clear()
            self._thread = threading.Thread(
                target=self._worker_loop, name="db-sync-worker", daemon=True
            )
            self._thread.start()

    def stop(self, timeout: float = 2.0) -> None:
        """Signal the background worker to stop (mainly for tests)."""
        self._stop_event.set()
        self._wake_event.set()
        t = self._thread
        if t is not None and t.is_alive():
            t.join(timeout=timeout)

    def _is_configured(self) -> bool:
        return bool(self.supabase_url and self.anon_key and self.device_token)

    def _freeze_run_locked(self) -> None:
        exp_id = compute_next_experiment_id(
            self._db_latest,
            self._cfg_max,
            max(self._max_pushed_exp_id, self._max_queued_exp_id),
        )
        cfg = self._experiments.get(exp_id)
        raw_interval = cfg.get("sample_interval_s") if cfg else None
        if isinstance(raw_interval, int) and raw_interval > 0:
            interval_s = max(MIN_SAMPLE_INTERVAL_S, float(raw_interval))
        else:
            interval_s = DEFAULT_SAMPLE_INTERVAL_S

        self._run_experiment_id = exp_id
        self._run_sample_interval_s = interval_s
        self._run_active = True
        self._next_enqueue_mono = None
        self._log(
            f"[DB] run exp={exp_id} started: interval={int(interval_s)}s "
            f"(latest={self._db_latest}, cfgmax={self._cfg_max})"
        )

    def set_logging_active(self, active: bool) -> None:
        """Mirror CSV logging toggles as experiment run start/stop."""
        wake = False
        with self._lock:
            if active:
                if self._run_requested:
                    return
                self._run_requested = True
                if self._config_ready:
                    self._freeze_run_locked()
                else:
                    wake = True
                    self._log(
                        "[DB] CSV logging started; waiting for first DB config pull "
                        "to assign experiment_id"
                    )
            else:
                was_active = self._run_active
                self._run_requested = False
                self._run_active = False
                self._next_enqueue_mono = None
                if was_active:
                    self._log(
                        f"[DB] CSV logging stopped (exp={self._run_experiment_id}, "
                        f"queued={len(self._queue)})"
                    )
                if self._queue:
                    wake = True
        if wake:
            self._wake_event.set()

    def maybe_enqueue(
        self,
        bottles: list[dict[str, Any]],
        now_mono: float | None = None,
        now_unix: float | None = None,
        slave_fresh: bool = True,
    ) -> bool:
        """Sample fresh bottle readings on the active run's fixed grid."""
        if not slave_fresh or not bottles:
            return False
        if not self._is_clock_synced():
            return False

        now_m = self._monotonic() if now_mono is None else float(now_mono)
        now_u = int(self._time() if now_unix is None else now_unix)
        if now_u < MIN_SAMPLE_UNIX:
            return False

        with self._lock:
            if not self._run_active:
                return False
            period = self._run_sample_interval_s
            if self._next_enqueue_mono is None:
                self._next_enqueue_mono = now_m + period
            elif now_m < self._next_enqueue_mono:
                return False
            else:
                self._next_enqueue_mono += period
                if now_m - self._next_enqueue_mono > period:
                    self._next_enqueue_mono = now_m + period

            if now_u <= self._last_queued_unix:
                return False

            rows, skipped = build_push_rows(
                bottles,
                self._run_experiment_id,
                now_u,
                self._db_bottle_count,
            )
            if skipped > 0:
                self._bottle_skips += skipped
                if self._last_skip_logged == 0 or (
                    self._bottle_skips - self._last_skip_logged
                ) >= 20:
                    self._last_skip_logged = self._bottle_skips
                    self._log(
                        f"[DB] skipped {skipped} bottle(s) beyond "
                        f"bottle_count={self._db_bottle_count}"
                    )
            if not rows:
                return False

            for row in rows:
                if len(self._queue) == MAX_QUEUE_ROWS:
                    self._drops += 1
                self._queue.append(row)
            if self._run_experiment_id > self._max_queued_exp_id:
                self._max_queued_exp_id = self._run_experiment_id
            self._last_queued_unix = now_u
            return True

    def get_snapshot(self) -> dict[str, Any]:
        """Return a copy of internal state (used by unit tests/diagnostics)."""
        with self._lock:
            return {
                "config_ready": self._config_ready,
                "run_requested": self._run_requested,
                "run_active": self._run_active,
                "run_experiment_id": self._run_experiment_id,
                "run_sample_interval_s": self._run_sample_interval_s,
                "db_latest": self._db_latest,
                "cfg_max": self._cfg_max,
                "db_bottle_count": self._db_bottle_count,
                "session_device_id": self._session_device_id,
                "queued": len(self._queue),
                "drops": self._drops,
                "bottle_skips": self._bottle_skips,
                "ack_rounds": self._ack_rounds,
                "fault": self._fault,
            }

    def _http_request(
        self,
        method: str,
        path_and_query: str,
        body_obj: Any = None,
        session_token: str = "",
    ) -> tuple[int, str, Any]:
        url = f"{self.supabase_url}{path_and_query}"
        headers = {
            "apikey": self.anon_key,
            "Accept": "application/json",
        }
        data: bytes | None = None
        if method == "GET":
            headers["Accept-Profile"] = "device_data"
        else:
            headers["Content-Profile"] = "device_data"
            headers["Content-Type"] = "application/json"
            data = json.dumps(body_obj, separators=(",", ":")).encode("utf-8")
        if session_token:
            headers["x-device-session"] = session_token

        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(
                req, timeout=HTTP_TIMEOUT_S, context=self._ssl_context
            ) as resp:
                raw = resp.read(MAX_BODY_BYTES + 1)
                if len(raw) > MAX_BODY_BYTES:
                    return 200, "", {"truncated": True, "headers": resp.headers}
                return (
                    int(resp.status),
                    raw.decode("utf-8", errors="replace"),
                    {"truncated": False, "headers": resp.headers},
                )
        except urllib.error.HTTPError as exc:
            try:
                raw = b""
                if exc.fp is not None:
                    try:
                        raw = exc.fp.read(MAX_BODY_BYTES + 1)[:MAX_BODY_BYTES]
                    except Exception:
                        raw = b""
                return (
                    int(exc.code),
                    raw.decode("utf-8", errors="replace"),
                    {"truncated": False, "headers": exc.headers},
                )
            finally:
                exc.close()
        except Exception as exc:
            return 0, str(exc), {"truncated": False, "headers": None}

    def _authenticate(self) -> bool:
        if not self._is_configured():
            with self._lock:
                self._fault = "auth"
            return False
        if not self._is_clock_synced():
            with self._lock:
                self._fault = "clock"
            return False

        code, body, meta = self._http_request(
            "POST", "/rest/v1/rpc/authenticate", {"p_token": self.device_token}
        )
        if code != 200:
            fault, sqlstate = classify_http_error(code, body)
            with self._lock:
                self._fault = fault
            self._log(
                f"[DB] authenticate failed HTTP {code}"
                f"{' ' + sqlstate if sqlstate else ''}"
            )
            return False
        if meta.get("truncated"):
            with self._lock:
                self._fault = "payload"
            return False

        try:
            rows = json.loads(body)
        except ValueError:
            with self._lock:
                self._fault = "payload"
            return False

        if not isinstance(rows, list) or not rows or not isinstance(rows[0], dict):
            with self._lock:
                self._fault = "payload"
            self._log("[DB] authenticate reply was not a non-empty object array")
            return False

        row = rows[0]
        token = row.get("session_token")
        dev = row.get("device_id")
        bottles = row.get("bottle_count")
        expires_unix = parse_iso_utc(row.get("expires_at"))

        if not isinstance(token, str) or not _HEX_RE.match(token):
            with self._lock:
                self._fault = "payload"
            return False
        if isinstance(dev, bool) or not isinstance(dev, int) or dev < 0:
            with self._lock:
                self._fault = "payload"
            return False
        if isinstance(bottles, bool) or not isinstance(bottles, int) or not (1 <= bottles <= 99):
            with self._lock:
                self._fault = "payload"
            return False
        now_u = int(self._time())
        if expires_unix is None or expires_unix <= now_u + 60:
            with self._lock:
                self._fault = "clock"
            self._log("[DB] authenticate expires_at invalid or not in the future")
            return False

        with self._lock:
            self._session_token = token
            self._session_device_id = dev
            self._session_expiry_unix = expires_unix
            self._db_bottle_count = bottles
            if self._queue_device_id is None:
                self._queue_device_id = dev
            elif self._queue_device_id != dev:
                self._fault = "identity"
                self._log(
                    f"[DB] identity mismatch: queue={self._queue_device_id} "
                    f"auth={dev}; uploads blocked"
                )
                return True
            if self._fault == "identity":
                self._fault = "none"
        return True

    def _ensure_session(self) -> str | None:
        with self._lock:
            token = self._session_token
            expiry = self._session_expiry_unix
        now_u = int(self._time())
        if not token or expiry - now_u <= SESSION_RENEW_MARGIN_S:
            if not self._authenticate():
                return None
            with self._lock:
                token = self._session_token
        return token or None

    def _invalidate_session(self) -> None:
        with self._lock:
            self._session_token = ""
            self._session_expiry_unix = 0

    def _get_json(self, path_and_query: str) -> tuple[str, Any]:
        """GET JSON with a single re-auth retry on auth rejection."""
        for attempt in range(2):
            token = self._ensure_session()
            if not token:
                return "auth", None
            code, body, meta = self._http_request(
                "GET", path_and_query, session_token=token
            )
            if code == 200:
                if meta.get("truncated"):
                    with self._lock:
                        self._fault = "payload"
                    return "payload", None
                try:
                    return "ok", json.loads(body)
                except ValueError:
                    with self._lock:
                        self._fault = "payload"
                    return "payload", None

            fault, _ = classify_http_error(code, body)
            if fault == "auth" and attempt == 0:
                self._invalidate_session()
                continue
            with self._lock:
                self._fault = fault
            return fault, None
        return "auth", None

    def _pull_config(self) -> bool:
        # 1. devices (authoritative bottle_count + live session check)
        for attempt in range(2):
            status, dev_rows = self._get_json(
                "/rest/v1/devices?select=device_id,bottle_count,owner_name,owner_email"
            )
            if status != "ok":
                return False
            if isinstance(dev_rows, list) and len(dev_rows) == 0:
                # RLS returns [] when the session row has expired/been revoked.
                self._invalidate_session()
                if attempt == 0:
                    continue
                with self._lock:
                    self._fault = "auth"
                return False
            break

        if (
            not isinstance(dev_rows, list)
            or not dev_rows
            or not isinstance(dev_rows[0], dict)
        ):
            with self._lock:
                self._fault = "payload"
            return False

        dev_row = dev_rows[0]
        dev_id = dev_row.get("device_id")
        bottles = dev_row.get("bottle_count")
        with self._lock:
            sess_dev = self._session_device_id
        if isinstance(dev_id, bool) or not isinstance(dev_id, int) or dev_id != sess_dev:
            with self._lock:
                self._fault = "identity"
            return False
        if isinstance(bottles, bool) or not isinstance(bottles, int) or not (1 <= bottles <= 99):
            with self._lock:
                self._fault = "payload"
            return False

        # 2. device_config (comparison only)
        status, cfg_rows = self._get_json(
            "/rest/v1/device_config?select=bottle_count,owner_name,owner_email,updated_at"
        )
        if status != "ok" or not isinstance(cfg_rows, list):
            return False
        if cfg_rows and isinstance(cfg_rows[0], dict):
            cfg_bottles = cfg_rows[0].get("bottle_count")
            if (
                not isinstance(cfg_bottles, bool)
                and isinstance(cfg_bottles, int)
                and cfg_bottles != bottles
            ):
                pair = (cfg_bottles, bottles)
                with self._lock:
                    should_log = self._last_cfg_mismatch_logged != pair
                    self._last_cfg_mismatch_logged = pair
                if should_log:
                    self._log(
                        f"[DB] device_config bottle_count={cfg_bottles} differs "
                        f"from devices={bottles}; using devices"
                    )

        # 3. experiments (top 16 desc)
        status, exp_rows = self._get_json(
            "/rest/v1/experiments?select=experiment_id,duration_h,sample_interval_s,"
            "setpoints&order=experiment_id.desc&limit=16"
        )
        if status != "ok" or not isinstance(exp_rows, list):
            return False

        experiments: dict[int, dict[str, Any]] = {}
        cfg_max = -1
        for row in exp_rows:
            if not isinstance(row, dict):
                with self._lock:
                    self._fault = "payload"
                return False
            eid = row.get("experiment_id")
            if isinstance(eid, bool) or not isinstance(eid, int) or eid < 0:
                with self._lock:
                    self._fault = "payload"
                return False
            experiments[eid] = row
            if eid > cfg_max:
                cfg_max = eid

        # 4. latest reading experiment_id
        status, read_rows = self._get_json(
            "/rest/v1/readings?select=experiment_id&order=experiment_id.desc&limit=1"
        )
        if status != "ok" or not isinstance(read_rows, list):
            return False

        latest = -1
        if read_rows and isinstance(read_rows[0], dict):
            eid = read_rows[0].get("experiment_id")
            if not isinstance(eid, bool) and isinstance(eid, int) and eid >= 0:
                latest = eid

        with self._lock:
            self._db_bottle_count = bottles
            self._experiments = experiments
            self._cfg_max = cfg_max
            self._db_latest = latest
            self._config_ready = True
            if self._queue_device_id is not None and self._session_device_id is not None:
                if self._queue_device_id != self._session_device_id:
                    self._fault = "identity"
                else:
                    self._fault = "none"
            else:
                self._fault = "none"

            if self._run_requested and not self._run_active:
                self._freeze_run_locked()

        return True

    def _purge_out_of_range_locked(self) -> None:
        if (
            self._db_bottle_count > 0
            and self._db_bottle_count != self._purged_for_count
        ):
            kept: deque[dict[str, Any]] = deque(maxlen=MAX_QUEUE_ROWS)
            removed = 0
            for row in self._queue:
                if row["bottle_id"] < self._db_bottle_count:
                    kept.append(row)
                else:
                    removed += 1
            self._queue = kept
            self._purged_for_count = self._db_bottle_count
            if removed > 0:
                self._bottle_skips += removed
                self._log(
                    f"[DB] purged {removed} queued rows beyond "
                    f"bottle_count={self._db_bottle_count}"
                )

    def _apply_push_backoff(self, fault: str, retry_after_s: int) -> None:
        now_m = self._monotonic()
        with self._lock:
            if self._backoff_s <= 0.0:
                self._backoff_s = RETRY_BASE_S
            else:
                self._backoff_s = min(RETRY_MAX_S, self._backoff_s * 2.0)
            if fault in ("payload", "schema"):
                self._backoff_s = RETRY_MAX_S
            wait_s = self._backoff_s + random.uniform(0.0, 0.5)
            if retry_after_s > wait_s:
                wait_s = float(retry_after_s)
            self._next_push_mono = now_m + wait_s
            self._fault = fault

    def _push_one_round(self) -> bool:
        with self._lock:
            if not self._queue:
                return True
            if (
                self._queue_device_id is not None
                and self._session_device_id is not None
                and self._queue_device_id != self._session_device_id
            ):
                self._fault = "identity"
                self._next_push_mono = self._monotonic() + RETRY_MAX_S
                return False

            self._purge_out_of_range_locked()
            if not self._queue:
                return True

            head_ts = self._queue[0]["sample_unix"]
            batch: list[dict[str, Any]] = []
            for row in self._queue:
                if row["sample_unix"] != head_ts or len(batch) >= MAX_PUSH_BATCH:
                    break
                batch.append(row)

        payload_rows = [
            {
                "bottle_id": r["bottle_id"],
                "experiment_id": r["experiment_id"],
                "timestamp": format_utc_timestamp(r["sample_unix"]),
                "ph": r["ph"],
                "pressure": r["pressure"],
                "temp": r["temp"],
                "co2": r["co2"],
                "ch4": r["ch4"],
            }
            for r in batch
        ]
        body_obj = {"p_readings": payload_rows}

        for attempt in range(2):
            token = self._ensure_session()
            if not token:
                self._apply_push_backoff("auth", 0)
                return False

            code, body, meta = self._http_request(
                "POST", "/rest/v1/rpc/push_readings", body_obj, session_token=token
            )
            if 200 <= code < 300:
                if meta.get("truncated"):
                    self._apply_push_backoff("payload", 0)
                    return False
                try:
                    acked = int(body.strip())
                except ValueError:
                    self._log("[DB] push_readings returned non-integer ack; batch kept")
                    self._apply_push_backoff("payload", 0)
                    return False
                if not (0 <= acked <= len(batch)):
                    self._log(
                        f"[DB] push_readings ack={acked} out of range 0..{len(batch)}; "
                        "batch kept"
                    )
                    self._apply_push_backoff("payload", 0)
                    return False

                with self._lock:
                    for _ in range(len(batch)):
                        if self._queue:
                            popped = self._queue.popleft()
                            if popped["experiment_id"] > self._max_pushed_exp_id:
                                self._max_pushed_exp_id = popped["experiment_id"]
                    self._ack_rounds += 1
                    self._backoff_s = 0.0
                    self._next_push_mono = self._monotonic()
                    self._fault = "none"
                return True

            fault, sqlstate = classify_http_error(code, body)
            retry_after = parse_retry_after(meta.get("headers"))
            if fault == "auth" and attempt == 0:
                self._invalidate_session()
                continue
            self._log(
                f"[DB] push_readings failed HTTP {code}"
                f"{' ' + sqlstate if sqlstate else ''} ({fault}); batch kept"
            )
            self._apply_push_backoff(fault, retry_after)
            return False

        return False

    def run_pass(self) -> bool:
        """Execute one full config pull + bounded queue flush pass."""
        if not self._is_configured():
            with self._lock:
                self._fault = "auth"
            return False
        if not self._is_clock_synced() or self._time() < MIN_SAMPLE_UNIX:
            with self._lock:
                self._fault = "clock"
            return False

        if not self._pull_config():
            return False

        with self._lock:
            budget = push_flush_budget(self._run_sample_interval_s)

        for _ in range(budget):
            with self._lock:
                if not self._queue:
                    break
                if self._monotonic() < self._next_push_mono:
                    break
            if not self._push_one_round():
                break
        return True

    def _worker_loop(self) -> None:
        while not self._stop_event.is_set():
            try:
                self.run_pass()
            except Exception as exc:
                self._log(f"[DB] unexpected sync pass error: {exc}")

            with self._lock:
                wait_s = PASS_INTERVAL_S if self._config_ready else BOOT_RETRY_INTERVAL_S
            self._wake_event.wait(timeout=wait_s)
            self._wake_event.clear()

#!/usr/bin/env python3
"""Local tests for legacy/pi/water-control-system/db_sync.py."""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
from pathlib import Path
import py_compile
import sys
import threading
import unittest


APP_DIR = Path(__file__).resolve().parents[1] / "water-control-system"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import db_sync  # noqa: E402


class PureHelpersTest(unittest.TestCase):
    def test_parse_iso_utc(self) -> None:
        self.assertEqual(
            db_sync.parse_iso_utc("2026-12-09T05:30:00Z"),
            1796794200,
        )
        self.assertEqual(
            db_sync.parse_iso_utc("2026-12-09T05:30:00.123456+00:00"),
            1796794200,
        )
        self.assertIsNone(db_sync.parse_iso_utc("2026-12-09T05:30:00"))
        self.assertIsNone(db_sync.parse_iso_utc("not-a-date"))

    def test_format_utc_timestamp(self) -> None:
        self.assertEqual(
            db_sync.format_utc_timestamp(1796794200),
            "2026-12-09T05:30:00Z",
        )

    def test_sanitize_sensor_value(self) -> None:
        self.assertIsNone(db_sync.sanitize_sensor_value(-1, db_sync.PH_SENTINELS))
        self.assertIsNone(db_sync.sanitize_sensor_value(-1.0, db_sync.PH_SENTINELS))
        self.assertIsNone(
            db_sync.sanitize_sensor_value(
                -999.0, db_sync.TEMP_SENTINELS, min_exclusive=-50.0
            )
        )
        self.assertIsNone(db_sync.sanitize_sensor_value(-2, db_sync.CO2_SENTINELS))
        self.assertIsNone(
            db_sync.sanitize_sensor_value(float("nan"), db_sync.PH_SENTINELS)
        )
        self.assertIsNone(
            db_sync.sanitize_sensor_value(float("inf"), db_sync.PH_SENTINELS)
        )
        self.assertIsNone(db_sync.sanitize_sensor_value(True, db_sync.PH_SENTINELS))
        self.assertAlmostEqual(
            db_sync.sanitize_sensor_value(6.82, db_sync.PH_SENTINELS), 6.82
        )

    def test_compute_next_experiment_id(self) -> None:
        self.assertEqual(db_sync.compute_next_experiment_id(-1, -1), 1)
        self.assertEqual(db_sync.compute_next_experiment_id(0, -1), 1)
        self.assertEqual(db_sync.compute_next_experiment_id(3, 6), 7)
        self.assertEqual(db_sync.compute_next_experiment_id(8, 5), 9)
        self.assertEqual(db_sync.compute_next_experiment_id(8, 5, 9), 10)

    def test_build_push_rows_sparse_and_filtered(self) -> None:
        bottles = [
            {
                "id": 3,
                "temp": -999.0,
                "ph": 6.5,
                "methane": 120.0,
                "co2": -1.0,
                "press": 101325.0,
            },
            {
                "id": 1,
                "temp": 38.5,
                "ph": -1.0,
                "methane": -1.0,
                "co2": 450.0,
                "press": -1.0,
            },
        ]
        rows, skipped = db_sync.build_push_rows(
            bottles, experiment_id=4, sample_unix=1796794200, bottle_count=2
        )
        self.assertEqual(skipped, 1)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["bottle_id"], 0)
        self.assertEqual(rows[0]["experiment_id"], 4)
        self.assertIsNone(rows[0]["ph"])
        self.assertIsNone(rows[0]["ch4"])
        self.assertIsNone(rows[0]["pressure"])
        self.assertAlmostEqual(rows[0]["temp"], 38.5)
        self.assertAlmostEqual(rows[0]["co2"], 450.0)


class _MockSupabaseState:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.token_counter = 0
        self.active_token = ""
        self.device_id = 0
        self.bottle_count = 4
        self.experiments: list[dict] = [
            {"experiment_id": 5, "duration_h": 24, "sample_interval_s": 30, "setpoints": {}},
        ]
        self.latest_reading_exp: int | None = 3
        self.pushed_batches: list[list[dict]] = []
        self.auth_calls = 0
        self.fail_next_push_code: int | None = None
        self.fail_next_push_body: str = ""
        self.bad_ack_once = False


def _make_handler(state: _MockSupabaseState):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args) -> None:
            pass

        def _send_json(self, code: int, payload) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self) -> None:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8")
            data = json.loads(raw) if raw else {}

            if self.path == "/rest/v1/rpc/authenticate":
                with state.lock:
                    state.auth_calls += 1
                    if data.get("p_token") != "TEST_TOKEN":
                        self._send_json(401, {"code": "28000", "message": "Invalid token"})
                        return
                    state.token_counter += 1
                    state.active_token = f"{state.token_counter:064x}"
                    self._send_json(
                        200,
                        [
                            {
                                "session_token": state.active_token,
                                "device_id": state.device_id,
                                "bottle_count": state.bottle_count,
                                "owner_name": "RUSIM",
                                "owner_email": "test@example.com",
                                "expires_at": "2099-01-01T00:00:00+00:00",
                            }
                        ],
                    )
                return

            if self.path == "/rest/v1/rpc/push_readings":
                with state.lock:
                    if self.headers.get("x-device-session") != state.active_token:
                        self._send_json(
                            400, {"code": "28000", "message": "No live device session."}
                        )
                        return
                    if state.fail_next_push_code is not None:
                        code = state.fail_next_push_code
                        body_txt = state.fail_next_push_body
                        state.fail_next_push_code = None
                        state.fail_next_push_body = ""
                        raw_bytes = body_txt.encode("utf-8")
                        self.send_response(code)
                        self.send_header("Content-Type", "application/json")
                        self.send_header("Content-Length", str(len(raw_bytes)))
                        self.end_headers()
                        self.wfile.write(raw_bytes)
                        return
                    if state.bad_ack_once:
                        state.bad_ack_once = False
                        raw_bytes = b'{"unexpected":"object"}'
                        self.send_response(200)
                        self.send_header("Content-Type", "application/json")
                        self.send_header("Content-Length", str(len(raw_bytes)))
                        self.end_headers()
                        self.wfile.write(raw_bytes)
                        return

                    rows = data.get("p_readings", [])
                    state.pushed_batches.append(rows)
                    for r in rows:
                        if (
                            state.latest_reading_exp is None
                            or r["experiment_id"] > state.latest_reading_exp
                        ):
                            state.latest_reading_exp = r["experiment_id"]
                    self._send_json(200, len(rows))
                return

            self._send_json(404, {"message": "Not found"})

        def do_GET(self) -> None:
            with state.lock:
                if self.headers.get("x-device-session") != state.active_token:
                    if self.path.startswith("/rest/v1/devices"):
                        self._send_json(200, [])
                    else:
                        self._send_json(401, {"code": "28000", "message": "Invalid session"})
                    return

                if self.path.startswith("/rest/v1/devices?"):
                    self._send_json(
                        200,
                        [
                            {
                                "device_id": state.device_id,
                                "bottle_count": state.bottle_count,
                                "owner_name": "RUSIM",
                                "owner_email": "test@example.com",
                            }
                        ],
                    )
                    return
                if self.path.startswith("/rest/v1/device_config?"):
                    self._send_json(
                        200,
                        [
                            {
                                "bottle_count": state.bottle_count,
                                "owner_name": "RUSIM",
                                "owner_email": "test@example.com",
                                "updated_at": "2026-12-09T00:00:00Z",
                            }
                        ],
                    )
                    return
                if self.path.startswith("/rest/v1/experiments?"):
                    self._send_json(200, state.experiments)
                    return
                if self.path.startswith("/rest/v1/readings?"):
                    if state.latest_reading_exp is None:
                        self._send_json(200, [])
                    else:
                        self._send_json(200, [{"experiment_id": state.latest_reading_exp}])
                    return

            self._send_json(404, {"message": "Not found"})

    return Handler


class DbSyncIntegrationTest(unittest.TestCase):
    def setUp(self) -> None:
        self.state = _MockSupabaseState()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _make_handler(self.state))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        host, port = self.server.server_address
        self.base_url = f"http://{host}:{port}"
        self.fake_mono = 100.0
        self.fake_unix = 1796794200
        self.clock_synced = True
        self.logs: list[str] = []
        self.mgr = db_sync.DbSyncManager(
            supabase_url=self.base_url,
            anon_key="anon-key",
            device_token="TEST_TOKEN",
            is_clock_synced=lambda: self.clock_synced,
            time_fn=lambda: float(self.fake_unix),
            monotonic_fn=lambda: self.fake_mono,
            log_fn=self.logs.append,
        )

    def tearDown(self) -> None:
        self.mgr.stop()
        self.server.shutdown()
        self.server.server_close()

    def _sample_bottles(self) -> list[dict]:
        return [
            {"id": 1, "temp": 38.8, "ph": 6.75, "methane": 410.2, "co2": 820.0, "press": 101200.0},
            {"id": 2, "temp": -999.0, "ph": -1.0, "methane": -1.0, "co2": -1.0, "press": -1.0},
        ]

    def test_pull_and_upload_lifecycle(self) -> None:
        # Logging starts before first pull -> defers until first pass finishes.
        self.mgr.set_logging_active(True)
        self.assertFalse(self.mgr.get_snapshot()["run_active"])
        self.assertFalse(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))

        # First pass pulls cfgmax=5, latest=3 -> exp_id = max(3, 5) + 1 = 6.
        self.assertTrue(self.mgr.run_pass())
        snap = self.mgr.get_snapshot()
        self.assertTrue(snap["config_ready"])
        self.assertTrue(snap["run_active"])
        self.assertEqual(snap["run_experiment_id"], 6)
        self.assertEqual(snap["run_sample_interval_s"], 30.0)

        # First enqueue happens immediately on the active run.
        self.assertTrue(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))
        # Calling again 5s later (before 30s period) does not enqueue.
        self.fake_mono += 5.0
        self.fake_unix += 5
        self.assertFalse(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))

        # Next pass pushes the queued round.
        self.assertTrue(self.mgr.run_pass())
        self.assertEqual(len(self.state.pushed_batches), 1)
        batch = self.state.pushed_batches[0]
        self.assertEqual(len(batch), 2)
        self.assertEqual(batch[0]["bottle_id"], 0)
        self.assertEqual(batch[0]["experiment_id"], 6)
        self.assertEqual(batch[0]["timestamp"], "2026-12-09T05:30:00Z")
        self.assertEqual(batch[1]["bottle_id"], 1)
        self.assertIsNone(batch[1]["temp"])
        self.assertIsNone(batch[1]["ph"])
        self.assertEqual(self.mgr.get_snapshot()["queued"], 0)

        # Stopping logging stops new enqueues, then starting again bumps to exp 7.
        self.mgr.set_logging_active(False)
        self.fake_mono += 30.0
        self.fake_unix += 30
        self.assertFalse(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))

        self.mgr.set_logging_active(True)
        self.assertEqual(self.mgr.get_snapshot()["run_experiment_id"], 7)

    def test_reauth_and_retry_keep_batch_until_acked(self) -> None:
        self.assertTrue(self.mgr.run_pass())
        self.mgr.set_logging_active(True)
        self.assertTrue(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))

        # Simulate server rejecting stale session with SQLSTATE 28000 -> re-auths & replays.
        with self.state.lock:
            self.state.active_token = "expired"
        self.assertTrue(self.mgr.run_pass())
        self.assertEqual(self.state.auth_calls, 2)
        self.assertEqual(len(self.state.pushed_batches), 1)
        self.assertEqual(self.mgr.get_snapshot()["queued"], 0)

        # Simulate transient 500 error -> batch is kept and retried after backoff.
        self.fake_mono += 30.0
        self.fake_unix += 30
        self.assertTrue(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))
        with self.state.lock:
            self.state.fail_next_push_code = 500
            self.state.fail_next_push_body = '{"message":"server error"}'
        self.assertTrue(self.mgr.run_pass())
        self.assertEqual(self.mgr.get_snapshot()["queued"], 2)
        self.assertEqual(self.mgr.get_snapshot()["fault"], "net")

        # Advance monotonic past max backoff and verify flush succeeds.
        self.fake_mono += 400.0
        self.assertTrue(self.mgr.run_pass())
        self.assertEqual(self.mgr.get_snapshot()["queued"], 0)
        self.assertEqual(len(self.state.pushed_batches), 2)

    def test_unreadable_ack_keeps_batch(self) -> None:
        self.assertTrue(self.mgr.run_pass())
        self.mgr.set_logging_active(True)
        self.assertTrue(self.mgr.maybe_enqueue(self._sample_bottles(), slave_fresh=True))
        with self.state.lock:
            self.state.bad_ack_once = True
        self.assertTrue(self.mgr.run_pass())
        self.assertEqual(self.mgr.get_snapshot()["queued"], 2)
        self.assertEqual(self.mgr.get_snapshot()["fault"], "payload")

    def test_clock_gate_and_compile_check(self) -> None:
        self.clock_synced = False
        self.assertFalse(self.mgr.run_pass())
        self.assertEqual(self.mgr.get_snapshot()["fault"], "clock")
        self.assertFalse(math.isnan(0.0))
        py_compile.compile(str(APP_DIR / "db_sync.py"), doraise=True)
        py_compile.compile(str(APP_DIR / "web_control.py"), doraise=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)

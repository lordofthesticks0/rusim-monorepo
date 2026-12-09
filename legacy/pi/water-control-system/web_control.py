#!/usr/bin/env python3
import io
import os
import re
import ssl
import glob
import json
import time
import base64
import socket
import shutil
import threading
import subprocess
import urllib.error
import urllib.request
from collections import deque
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urljoin, urlparse
from flask import (
    Flask, render_template, render_template_string,
    jsonify, request, send_from_directory
)
import serial
from db_sync import DbSyncManager

try:
    import qrcode
    QR_AVAILABLE = True
except ImportError:
    QR_AVAILABLE = False

app = Flask(__name__)

# --- FILE SYSTEM & HOTSPOT CONFIGURATION ---
LOG_DIR = 'logs'
MOUNT_POINT = '/media/usb'
SLAVE_STALE_SECONDS = 12.0
STATUS_POLL_INTERVAL_SECONDS = 0.5
CSV_LOG_INTERVAL_SECONDS = 1.0
MASTER_SILENCE_RECONNECT_SECONDS = 10.0
VALID_BOTTLE_IDS = (1, 2, 3, 4)
REQUIRED_BOTTLE_KEYS = ('id', 'temp', 'ph', 'methane', 'co2', 'press')
# Water-level thresholds. The Pi is the source of truth: it sends these to
# the master via THRESH:... on serial connect (and again if the master's
# reported thresholds drift). The master keeps them in RAM only, so it
# forgets them on reboot and falls back to these same defaults.
# To tweak: edit these values and restart Flask, or POST them live (see
# /control action "thresholds"). No reflash needed.
OUT_PUMP_STOP_ADC = 385
WATER_DRY_THRESHOLD = 445
IN_PUMP_STOP_ADC = 535
LEAK_THRESHOLD = 200

# Volatile runtime copy of the thresholds. Initialised from the file
# constants above; POST /control action "thresholds" updates this dict
# and re-sends THRESH:... immediately. Lost on Flask restart (falls back
# to the file constants). Trip-only: no recover deadbands.
thresholds = {
    'out_stop': OUT_PUMP_STOP_ADC,
    'dry': WATER_DRY_THRESHOLD,
    'in_stop': IN_PUMP_STOP_ADC,
    'leak': LEAK_THRESHOLD,
}

HOTSPOT_CON_NAME = "invitro-hotspot"
HOTSPOT_SSID = "InVitro-Hotspot"
HOTSPOT_WIFI_PASS = "invitrowifi"
PORTAL_USER = "invitro"
PORTAL_PASS = "password"

# --- DIRECT CSV DOWNLOAD SERVER ---
# A minimal HTTP server that serves the selected CSV over the LAN.
# It intentionally has no HTML UI: every request returns the file.
DOWNLOAD_PORT = 7514
download_target = None

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(MOUNT_POINT, exist_ok=True)

serial_write_lock = threading.Lock()
raw_lines_lock = threading.Lock()
raw_lines = deque(maxlen=500)
raw_line_seq = 0
serial_conn = None
logging_active = False
last_slave_rx_time = -1000.0
last_master_rx_time = -1000.0
last_serial_rx_mono = -1000.0

# Actuators start OFF. These are sent once on the first serial connection so
# the master is off even when it was flashed with AUTO boot defaults.
BOOT_DEFAULT_COMMANDS = ("HEATER_OFF", "PUMP1_OFF", "PUMP2_OFF", "STIR:0:10:30")
boot_defaults_applied = False
# Thresholds are re-sent on every serial reconnect (master forgets on reboot)
# and re-sent if the master's reported values drift from the constants above.
thresholds_sent = False
last_thresh_send_mono = -1000.0
state_sent = False
last_state_send_mono = -1000.0
last_user_cmd_mono = -1000.0

desired_state = {
    'system_mode': 'AUTO',
    'heater_mode': 'OFF',
    'pump1_mode': 'OFF',
    'pump2_mode': 'OFF',
    'pwm_d3': 255,
    'pwm_d7': 255,
    'pwm_d4': 255,
    'stir_mode': 'OFF',
    'stir_int_min': 10,
    'stir_pulse_sec': 30,
    'stir_timed_min': 15,
    'stir_started_mono': -1000.0,
    'target_temp': 39.0,
    'hysteresis': 0.3,
}

packet_stats = {
    'total': 0,
    'outgoing': 0,
    'incoming': 0,
    'rx_master': 0,
    'rx_slave': 0,
    'lost': 0,
    'loss_pct': 0.0
}

current_data = {
    'temp': -999.0,
    'bottle_avg_temp': -999.0,
    'heater': False,
    'pump': False,
    'pump1': False,
    'pump2': False,
    'stirrer': False,
    'heater_mode': 'OFF',
    'pump_mode': 'OFF',
    'pump1_mode': 'OFF',
    'pump2_mode': 'OFF',
    'pwm_d3': 255,
    'pwm_d7': 255,
    'pwm_d4': 255,
    'out_d3': 0,
    'out_d7': 0,
    'out_d4': 0,
    'stir_mode': 'OFF',
    'stir_int_min': 10,
    'stir_pulse_sec': 30,
    'stir_timed_min': 15,
    'stir_rem_sec': 0,
    'target_temp': 39.0,
    'hysteresis': 0.3,
    'water_low': False,
    'water_crit': False,
    'water_full': False,
    'water_adc': -1,
    'water_thr': 445,
    'out_stop_thr': 385,
    'in_stop_thr': 535,
    'analog_visual_only': True,
    'float_enabled': False,
    'float_high': False,
    'float_low': False,
    'float_anomaly': False,
    'float_state': '--',
    'leak_enabled': False,
    'pump_leak': False,
    'leak_adc': -1,
    'leak_thr': 200,
    'system_mode': 'AUTO',
    'bottles': []
}

# pH arrives from the Mega slave in pH units: the slave now applies its own
# per-bottle 3-point calibration (PH_V_401/686/918 in legacy/slave/new-slave.cpp)
# and sends -1 for an invalid reading. Do not convert it here again.

cached_sys_stats = {
    "cpu_percent": 0.0,
    "ram_percent": 0.0,
    "ram_used_mb": 0,
    "ram_total_mb": 0,
    "cpu_temp": 0.0,
    "disk_percent": 0.0,
    "power_ok": True
}

CACHED_TIMEZONES = []
try:
    CACHED_TIMEZONES = subprocess.check_output(['timedatectl', 'list-timezones']).decode('utf-8').splitlines()
except Exception:
    CACHED_TIMEZONES = ["Asia/Jakarta", "UTC"]

# --- LAN HTTP CLOCK SYNC (CAPTIVE-PORTAL SAFE, NO LOGIN) ---
# When connected to the campus LAN behind a captive portal, UDP/123 (NTP) to
# internet pools is blocked until someone logs in. However, HTTP/HTTPS servers
# reachable on the LAN (either the probe target when open, or the captive
# portal / gateway login server when walled) still return a standard UTC
# `Date:` header in their HTTP response.
CLOCK_PROBE_URLS = (
    "http://connectivitycheck.gstatic.com/generate_204",
    "http://example.com/",
)
CLOCK_RETRY_SECONDS = 5.0
CLOCK_RESYNC_SECONDS = 900.0
clock_synced = False
manual_time_set = False
db_sync = DbSyncManager(is_clock_synced=lambda: clock_synced or manual_time_set)

_prev_cpu_times = None


def get_clock_payload():
    now = datetime.now()
    return {
        "time": now.strftime("%H:%M"),
        "date": f"{now.strftime('%a, %b')} {now.day}",
        "iso": now.strftime("%Y-%m-%dT%H:%M"),
        "synced": clock_synced,
    }

def update_packet_metrics():
    tx = packet_stats['outgoing']
    rx_m = packet_stats['rx_master']
    rx_s = packet_stats['rx_slave']
    packet_stats['incoming'] = rx_m + rx_s
    packet_stats['total'] = tx + packet_stats['incoming']
    lost = max(0, tx - rx_m)
    packet_stats['lost'] = lost
    packet_stats['loss_pct'] = round((lost / tx) * 100.0, 1) if tx > 0 else 0.0

def is_valid_bottle_payload(b):
    if not isinstance(b, dict):
        return False
    b_id = b.get('id')
    if isinstance(b_id, bool) or not isinstance(b_id, int) or b_id not in VALID_BOTTLE_IDS:
        return False
    for k in REQUIRED_BOTTLE_KEYS:
        val = b.get(k)
        if val is None or isinstance(val, bool) or not isinstance(val, (int, float)):
            return False
    return True

def close_serial_conn():
    global serial_conn
    conn = serial_conn
    serial_conn = None
    if conn is not None:
        try:
            conn.close()
        except Exception:
            pass

def send_serial_cmd(cmd_str):
    """Thread-safe helper to send a command line to the Master Arduino."""
    conn = serial_conn
    if conn:
        try:
            with serial_write_lock:
                conn.write(f"{cmd_str}\n".encode('utf-8'))
            packet_stats['outgoing'] += 1
            update_packet_metrics()
            return True
        except Exception:
            close_serial_conn()
    return False

STIR_MODE_MAP = {'OFF': 0, 'ON': 1, 'PULSE': 2, 'TIMED': 3}

def stir_command():
    """Build the STIR:... line from `desired_state`."""
    s_mode = desired_state['stir_mode']
    m_int = STIR_MODE_MAP.get(s_mode, 0)
    if s_mode == 'TIMED':
        elapsed_sec = max(0.0, time.monotonic() - desired_state['stir_started_mono'])
        rem_sec = max(60.0, (desired_state['stir_timed_min'] * 60.0) - elapsed_sec)
        mins = max(1, int(round(rem_sec / 60.0)))
    else:
        mins = desired_state['stir_int_min']
    secs = desired_state['stir_pulse_sec']
    return f"STIR:{m_int}:{mins}:{secs}"

def desired_state_commands():
    """Build the full list of serial commands to restore `desired_state` on the Master."""
    return [
        f"MODE_{desired_state['system_mode']}",
        f"HEATER_{desired_state['heater_mode']}",
        f"PUMP1_{desired_state['pump1_mode']}",
        f"PUMP2_{desired_state['pump2_mode']}",
        f"PWM:D3:{desired_state['pwm_d3']}",
        f"PWM:D7:{desired_state['pwm_d7']}",
        f"PWM:D4:{desired_state['pwm_d4']}",
        stir_command(),
        f"TEMP:{desired_state['target_temp']:.1f}:{desired_state['hysteresis']:.1f}",
    ]

def state_mismatch_commands():
    """Return serial commands for any Master settings that drifted from `desired_state`."""
    cmds = []
    if current_data.get('system_mode') != desired_state['system_mode']:
        cmds.append(f"MODE_{desired_state['system_mode']}")
    if current_data.get('heater_mode') != desired_state['heater_mode']:
        cmds.append(f"HEATER_{desired_state['heater_mode']}")
    if current_data.get('pump1_mode') != desired_state['pump1_mode']:
        cmds.append(f"PUMP1_{desired_state['pump1_mode']}")
    if current_data.get('pump2_mode') != desired_state['pump2_mode']:
        cmds.append(f"PUMP2_{desired_state['pump2_mode']}")
    if int(current_data.get('pwm_d3', 255)) != desired_state['pwm_d3']:
        cmds.append(f"PWM:D3:{desired_state['pwm_d3']}")
    if int(current_data.get('pwm_d7', 255)) != desired_state['pwm_d7']:
        cmds.append(f"PWM:D7:{desired_state['pwm_d7']}")
    if int(current_data.get('pwm_d4', 255)) != desired_state['pwm_d4']:
        cmds.append(f"PWM:D4:{desired_state['pwm_d4']}")

    s_mode = desired_state['stir_mode']
    if current_data.get('stir_mode') != s_mode:
        cmds.append(stir_command())
    elif s_mode == 'PULSE' and (
        int(current_data.get('stir_int_min', 10)) != desired_state['stir_int_min']
        or int(current_data.get('stir_pulse_sec', 30)) != desired_state['stir_pulse_sec']
    ):
        cmds.append(stir_command())

    try:
        t_diff = abs(float(current_data.get('target_temp', 39.0)) - desired_state['target_temp'])
        h_diff = abs(float(current_data.get('hysteresis', 0.3)) - desired_state['hysteresis'])
        if t_diff > 0.05 or h_diff > 0.05:
            cmds.append(f"TEMP:{desired_state['target_temp']:.1f}:{desired_state['hysteresis']:.1f}")
    except (TypeError, ValueError):
        cmds.append(f"TEMP:{desired_state['target_temp']:.1f}:{desired_state['hysteresis']:.1f}")

    return cmds

def threshold_command():
    """Build the THRESH:... line from the live `thresholds` dict."""
    t = thresholds
    return f"THRESH:{t['out_stop']}:{t['dry']}:{t['in_stop']}:{t['leak']}"

def thresholds_match_current():
    """True when the last reported master thresholds match `thresholds`."""
    t = thresholds
    try:
        return (
            int(current_data.get('out_stop_thr', t['out_stop'])) == t['out_stop']
            and int(current_data.get('water_thr', t['dry'])) == t['dry']
            and int(current_data.get('in_stop_thr', t['in_stop'])) == t['in_stop']
            and int(current_data.get('leak_thr', t['leak'])) == t['leak']
        )
    except (TypeError, ValueError):
        return False

def validate_thresholds(new):
    """Check ADC ranges (mirrors the master; trip-only, no deadbands)."""
    try:
        vals = [int(new[k]) for k in ('out_stop', 'dry', 'in_stop', 'leak')]
    except (KeyError, TypeError, ValueError):
        return False
    return all(0 <= v <= 1023 for v in vals)

def make_qr_data_uri(payload_text):
    if not QR_AVAILABLE:
        return ""
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=6, border=2)
    qr.add_data(payload_text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#1c1c1e", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"

hotspot_active = False


class CsvDownloadHandler(BaseHTTPRequestHandler):
    """Serve one CSV file. No index page, no login form, no directory listing."""

    def _resolve_filename(self, path):
        path = unquote(urlparse(path).path)
        if path in ("", "/"):
            if download_target:
                return download_target
            files = sorted(glob.glob(os.path.join(LOG_DIR, "*.csv")), reverse=True)
            return os.path.basename(files[0]) if files else None
        return os.path.basename(path)

    def _send_csv(self, include_body=True):
        filename = self._resolve_filename(self.path)
        if not filename or not filename.lower().endswith(".csv"):
            self.send_error(404, "No CSV selected")
            return

        filepath = os.path.join(LOG_DIR, filename)
        if not os.path.isfile(filepath):
            self.send_error(404, "CSV not found")
            return

        try:
            size = os.path.getsize(filepath)
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
            self.send_header("Content-Length", str(size))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if include_body:
                with open(filepath, "rb") as f:
                    shutil.copyfileobj(f, self.wfile, length=64 * 1024)
        except (BrokenPipeError, ConnectionResetError):
            pass
        except OSError:
            pass

    def do_GET(self):
        self._send_csv(include_body=True)

    def do_HEAD(self):
        self._send_csv(include_body=False)

    def log_message(self, fmt, *args):
        pass


def start_download_server():
    try:
        server = ThreadingHTTPServer(("0.0.0.0", DOWNLOAD_PORT), CsvDownloadHandler)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
    except OSError:
        pass


def get_interface_ip(ifname):
    try:
        out = subprocess.check_output(["ip", "-4", "-o", "addr", "show", ifname], timeout=1.0).decode()
        for part in out.split():
            if "/" in part and not part.startswith("127."):
                return part.split("/")[0]
    except Exception:
        pass
    return None

def get_lan_ip():
    ip = get_interface_ip("eth0")
    if ip:
        return ip
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 1))
        ip = s.getsockname()[0]
        s.close()
        if ip and not ip.startswith("10.42."):
            return ip
    except Exception:
        pass
    return "Disconnected"

def get_wlan_ip():
    for _ in range(5):
        ip = get_interface_ip("wlan0")
        if ip:
            return ip
        time.sleep(0.4)
    return "10.42.0.1"

def disable_wifi_client_and_stop_hotspot():
    """
    Reserves wlan0 exclusively for on-demand log download hotspot:
    - Disables autoconnect and default routing on all 802-11-wireless profiles
      so wlan0 never joins external Wi-Fi as a client or hijacks eth0 LAN routing.
    - Brings down the hotspot and turns off the Wi-Fi radio while idle.
    """
    global hotspot_active
    hotspot_active = False
    try:
        out = subprocess.check_output(
            ["nmcli", "-t", "-f", "UUID,TYPE", "connection", "show"],
            timeout=3.0
        ).decode("utf-8", errors="ignore")
        for line in out.splitlines():
            parts = line.strip().split(":")
            if len(parts) >= 2 and parts[1] == "802-11-wireless":
                uuid = parts[0]
                subprocess.run(
                    ["sudo", "nmcli", "connection", "modify", uuid,
                     "connection.autoconnect", "no",
                     "ipv4.never-default", "yes"],
                    check=False, timeout=3
                )
    except Exception:
        pass

    try:
        subprocess.run(["sudo", "nmcli", "con", "down", HOTSPOT_CON_NAME], check=False, timeout=4)
        subprocess.run(["sudo", "nmcli", "device", "disconnect", "wlan0"], check=False, timeout=4)
        subprocess.run(["sudo", "nmcli", "radio", "wifi", "off"], check=False, timeout=4)
        subprocess.run(["sudo", "nmcli", "device", "connect", "eth0"], check=False, timeout=4)
    except Exception:
        pass


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _parse_http_date_header(headers):
    if not headers:
        return None
    date_hdr = headers.get("Date") or headers.get("date")
    if not date_hdr:
        return None
    try:
        dt = parsedate_to_datetime(date_hdr)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        else:
            dt = dt.astimezone(timezone.utc)
        if dt.year >= 2025:
            return dt
    except Exception:
        pass
    return None


def _extract_portal_redirect_url(base_url, headers, body_text):
    if headers:
        loc = headers.get("Location") or headers.get("location")
        if loc:
            resolved = urljoin(base_url, loc.strip())
            if resolved.startswith(("http://", "https://")):
                return resolved
    if body_text:
        m = re.search(
            r'window\.location(?:\.href)?\s*=\s*["\']([^"\']+)["\']',
            body_text,
            re.IGNORECASE,
        )
        if not m:
            m = re.search(
                r'http-equiv=["\']?refresh["\']?[^>]*content=["\'][^"\']*url=([^"\'\s>]+)',
                body_text,
                re.IGNORECASE,
            )
        if m:
            resolved = urljoin(base_url, m.group(1).strip())
            if resolved.startswith(("http://", "https://")):
                return resolved
    return None


def _fetch_http_date(url, follow_portal=True):
    """
    Fetch an HTTP/HTTPS URL without logging into any captive portal and return
    its UTC `Date` header as a timezone-aware datetime.
    - Unverified SSL context is used so an out-of-sync Pi clock or captive-portal
      certificate does not block reading the response headers.
    - If a captive-portal interceptor replies with a bare JS redirect stub that
      lacks a `Date` header, we follow that redirect URL once (still without
      submitting credentials) to read the `Date` header from the portal web server.
    """
    ctx = ssl._create_unverified_context()
    opener = urllib.request.build_opener(
        _NoRedirectHandler(),
        urllib.request.HTTPSHandler(context=ctx),
    )
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"},
    )
    headers = None
    body_text = ""
    try:
        with opener.open(req, timeout=4.0) as resp:
            headers = resp.headers
            dt = _parse_http_date_header(headers)
            if dt is not None:
                return dt
            if follow_portal:
                body_text = resp.read(2048).decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        headers = e.headers
        dt = _parse_http_date_header(headers)
        if dt is not None:
            return dt
        if follow_portal and e.fp is not None:
            try:
                body_text = e.fp.read(2048).decode("utf-8", errors="ignore")
            except Exception:
                pass
    except Exception:
        return None

    if follow_portal:
        portal_url = _extract_portal_redirect_url(url, headers, body_text)
        if portal_url and portal_url != url:
            return _fetch_http_date(portal_url, follow_portal=False)
    return None


def _get_default_gateway_ip():
    try:
        out = subprocess.check_output(
            ["ip", "-4", "route", "show", "default"],
            timeout=1.5,
        ).decode("utf-8", errors="ignore")
        for line in out.splitlines():
            parts = line.split()
            if "via" in parts:
                idx = parts.index("via")
                if idx + 1 < len(parts):
                    return parts[idx + 1]
    except Exception:
        pass
    return None


def sync_clock_from_lan_http():
    """
    Synchronize the Pi system clock from an HTTP `Date` header over the LAN.
    Works whether the LAN port is open or walled behind a captive portal, and
    never attempts a captive-portal login.
    """
    global clock_synced
    if manual_time_set:
        return True
    if get_lan_ip() == "Disconnected":
        return False

    candidate_urls = list(CLOCK_PROBE_URLS)
    gw = _get_default_gateway_ip()
    if gw:
        candidate_urls.extend([
            f"https://{gw}:1003/",
            f"https://{gw}/",
            f"http://{gw}/",
        ])

    utc_dt = None
    for url in candidate_urls:
        utc_dt = _fetch_http_date(url, follow_portal=True)
        if utc_dt is not None:
            break

    if utc_dt is None:
        return False

    try:
        drift = abs(utc_dt.timestamp() - time.time())
        if not clock_synced or drift > 2.0:
            utc_str = utc_dt.strftime("%Y-%m-%d %H:%M:%S")
            subprocess.run(["sudo", "timedatectl", "set-ntp", "false"], check=False, timeout=4)
            subprocess.run(["sudo", "date", "-u", "-s", utc_str], check=True, timeout=4)
            if hasattr(time, "tzset"):
                time.tzset()
        clock_synced = True
        return True
    except Exception:
        return False


def clock_sync_worker():
    while True:
        if manual_time_set:
            time.sleep(CLOCK_RESYNC_SECONDS)
            continue
        ok = sync_clock_from_lan_http()
        time.sleep(CLOCK_RESYNC_SECONDS if ok else CLOCK_RETRY_SECONDS)


# --- BACKGROUND WORKER 0: ZERO-SUBPROCESS HARDWARE TELEMETRY ---
def telemetry_worker():
    global _prev_cpu_times
    while True:
        try:
            with open("/proc/stat", "r") as f:
                fields = [float(x) for x in f.readline().split()[1:]]
            idle = fields[3] + (fields[4] if len(fields) > 4 else 0)
            total = sum(fields)
            if _prev_cpu_times is not None:
                prev_idle, prev_total = _prev_cpu_times
                d_total = total - prev_total
                d_idle = idle - prev_idle
                if d_total > 0:
                    cached_sys_stats["cpu_percent"] = round((1.0 - (d_idle / d_total)) * 100.0, 1)
            _prev_cpu_times = (idle, total)
        except Exception:
            pass

        try:
            mem = {}
            with open("/proc/meminfo", "r") as f:
                for line in f:
                    parts = line.split(":")
                    if len(parts) == 2:
                        mem[parts[0].strip()] = int(parts[1].strip().split()[0])
            total_kb = mem.get("MemTotal", 0)
            avail_kb = mem.get("MemAvailable", mem.get("MemFree", 0))
            if total_kb > 0:
                used_kb = total_kb - avail_kb
                cached_sys_stats["ram_percent"] = round((used_kb / total_kb) * 100.0, 1)
                cached_sys_stats["ram_used_mb"] = round(used_kb / 1024)
                cached_sys_stats["ram_total_mb"] = round(total_kb / 1024)
        except Exception:
            pass

        try:
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                cached_sys_stats["cpu_temp"] = round(int(f.read().strip()) / 1000.0, 1)
        except Exception:
            pass

        try:
            usage = shutil.disk_usage("/")
            cached_sys_stats["disk_percent"] = round((usage.used / usage.total) * 100.0, 1)
        except Exception:
            pass

        try:
            if os.path.exists("/sys/class/hwmon/hwmon1/in0_lcrit_alarm"):
                with open("/sys/class/hwmon/hwmon1/in0_lcrit_alarm", "r") as f:
                    cached_sys_stats["power_ok"] = (f.read().strip() == "0")
        except Exception:
            pass

        time.sleep(4.0)


# --- BACKGROUND WORKER 1: LOCK-FREE SERIAL INGESTION ---
def serial_worker():
    global serial_conn, last_slave_rx_time, last_master_rx_time, last_serial_rx_mono, raw_line_seq
    possible_ports = ['/dev/ttyACM0', '/dev/ttyUSB0', '/dev/ttyACM1', '/dev/ttyUSB1']

    while True:
        if serial_conn is None:
            for p in possible_ports:
                if os.path.exists(p):
                    try:
                        s = serial.Serial(p, 115200, timeout=0.2, write_timeout=1.0)
                        time.sleep(2)
                        last_serial_rx_mono = time.monotonic()
                        serial_conn = s
                        print(f"Serial connected successfully on {p}")
                        break
                    except Exception:
                        pass
            time.sleep(2)
            continue

        try:
            if serial_conn and serial_conn.in_waiting:
                wire_line = serial_conn.readline().decode('utf-8', errors='ignore').rstrip('\r\n')
                raw_line = wire_line.strip()
                if wire_line:
                    last_serial_rx_mono = time.monotonic()
                    with raw_lines_lock:
                        raw_line_seq += 1
                        raw_lines.append({
                            'seq': raw_line_seq,
                            'ts': time.time(),
                            'line': wire_line
                        })
            else:
                if serial_conn and (time.monotonic() - last_serial_rx_mono) >= MASTER_SILENCE_RECONNECT_SECONDS:
                    print("Serial RX silent for >10s; reopening port to recover master")
                    close_serial_conn()
                    time.sleep(1.0)
                    continue
                time.sleep(0.02)
                continue

            if raw_line.startswith('{') and raw_line.endswith('}'):
                try:
                    payload = json.loads(raw_line)
                    now_mono = time.monotonic()

                    if 'bottles' in payload or payload.get('type') == 'slave_telemetry':
                        new_bottles = payload.get('bottles', [])
                        valid_incoming = [
                            nb for nb in new_bottles
                            if is_valid_bottle_payload(nb)
                        ] if isinstance(new_bottles, list) else []
                        if valid_incoming:
                            packet_stats['rx_slave'] += 1
                            last_slave_rx_time = now_mono
                            existing_map = {
                                b['id']: b
                                for b in current_data['bottles']
                                if is_valid_bottle_payload(b)
                            }
                            for nb in valid_incoming:
                                existing_map[nb['id']] = nb
                            current_data['bottles'] = [existing_map[i] for i in sorted(existing_map)]

                    elif is_valid_bottle_payload(payload):
                        packet_stats['rx_slave'] += 1
                        last_slave_rx_time = now_mono
                        existing_map = {
                            b['id']: b
                            for b in current_data['bottles']
                            if is_valid_bottle_payload(b)
                        }
                        existing_map[payload['id']] = payload
                        current_data['bottles'] = [existing_map[i] for i in sorted(existing_map)]

                    elif payload.get('type') == 'master_status':
                        packet_stats['rx_master'] += 1
                        last_master_rx_time = now_mono
                        current_data['temp'] = float(payload.get('water_temp', current_data['temp']))
                        current_data['bottle_avg_temp'] = float(payload.get('bottle_temp_avg', current_data['bottle_avg_temp']))
                        current_data['heater'] = bool(payload.get('heater', 0))
                        current_data['pump'] = bool(payload.get('pump', 0))
                        current_data['pump1'] = bool(payload.get('pump1', payload.get('pump', 0)))
                        current_data['pump2'] = bool(payload.get('pump2', 0))
                        current_data['stirrer'] = bool(payload.get('stirrer', 0))
                        current_data['heater_mode'] = payload.get('heater_mode', current_data['heater_mode'])
                        current_data['pump_mode'] = payload.get('pump_mode', current_data['pump_mode'])
                        current_data['pump1_mode'] = payload.get('pump1_mode', current_data['pump_mode'])
                        current_data['pump2_mode'] = payload.get('pump2_mode', current_data['pump2_mode'])
                        if 'pwm_d3' in payload:
                            current_data['pwm_d3'] = int(payload.get('pwm_d3', 255))
                        if 'pwm_d7' in payload:
                            current_data['pwm_d7'] = int(payload.get('pwm_d7', 255))
                        if 'pwm_d4' in payload:
                            current_data['pwm_d4'] = int(payload.get('pwm_d4', 255))
                        if 'out_d3' in payload:
                            current_data['out_d3'] = int(payload.get('out_d3', 0))
                        if 'out_d7' in payload:
                            current_data['out_d7'] = int(payload.get('out_d7', 0))
                        if 'out_d4' in payload:
                            current_data['out_d4'] = int(payload.get('out_d4', 0))
                        current_data['stir_mode'] = payload.get('stir_mode', current_data['stir_mode'])
                        current_data['stir_int_min'] = int(payload.get('stir_int_min', current_data['stir_int_min']))
                        current_data['stir_pulse_sec'] = int(payload.get('stir_pulse_sec', current_data['stir_pulse_sec']))
                        current_data['stir_timed_min'] = int(payload.get('stir_timed_min', current_data['stir_timed_min']))
                        current_data['stir_rem_sec'] = int(payload.get('stir_rem_sec', 0))
                        if (
                            desired_state['stir_mode'] == 'TIMED'
                            and payload.get('stir_mode') == 'OFF'
                            and current_data['stir_rem_sec'] == 0
                            and (now_mono - desired_state['stir_started_mono']) >= (desired_state['stir_timed_min'] * 60.0) - 2.0
                        ):
                            desired_state['stir_mode'] = 'OFF'
                        current_data['target_temp'] = float(payload.get('target_temp', current_data['target_temp']))
                        current_data['hysteresis'] = float(payload.get('hysteresis', current_data['hysteresis']))
                        current_data['water_low'] = bool(payload.get('water_low', 0))
                        if 'water_crit' in payload:
                            current_data['water_crit'] = bool(payload.get('water_crit', 0))
                        if 'water_full' in payload:
                            current_data['water_full'] = bool(payload.get('water_full', 0))
                        if 'water_adc' in payload:
                            current_data['water_adc'] = int(payload.get('water_adc', -1))
                        if 'water_thr' in payload:
                            current_data['water_thr'] = int(payload.get('water_thr', WATER_DRY_THRESHOLD))
                        if 'out_stop_thr' in payload:
                            current_data['out_stop_thr'] = int(payload.get('out_stop_thr', OUT_PUMP_STOP_ADC))
                        if 'in_stop_thr' in payload:
                            current_data['in_stop_thr'] = int(payload.get('in_stop_thr', IN_PUMP_STOP_ADC))
                        current_data['analog_visual_only'] = bool(payload.get('analog_visual_only', 0))
                        float_enabled = bool(payload.get('float_enabled', 0))
                        current_data['float_enabled'] = float_enabled
                        if float_enabled:
                            current_data['float_high'] = bool(payload.get('float_high', 0))
                            current_data['float_low'] = bool(payload.get('float_low', 0))
                            current_data['float_anomaly'] = bool(payload.get('float_anomaly', 0))
                            current_data['float_state'] = str(payload.get('float_state', 'UNKNOWN'))
                        else:
                            current_data['float_high'] = False
                            current_data['float_low'] = False
                            current_data['float_anomaly'] = False
                            current_data['float_state'] = '--'
                        leak_enabled = bool(payload.get('leak_enabled', 0))
                        current_data['leak_enabled'] = leak_enabled
                        if leak_enabled:
                            current_data['pump_leak'] = bool(payload.get('pump_leak', 0))
                            if 'leak_adc' in payload:
                                current_data['leak_adc'] = int(payload.get('leak_adc', -1))
                        else:
                            current_data['pump_leak'] = False
                            current_data['leak_adc'] = -1
                        if 'leak_thr' in payload:
                            current_data['leak_thr'] = int(payload.get('leak_thr', LEAK_THRESHOLD))
                        if (now_mono - last_user_cmd_mono) < 1.2:
                            # Hold optimistic mode/setpoint values while an operator
                            # command is still in flight so a pre-command STATUS
                            # frame does not briefly revert the UI.
                            current_data['heater_mode'] = desired_state['heater_mode']
                            current_data['pump1_mode'] = desired_state['pump1_mode']
                            current_data['pump_mode'] = desired_state['pump1_mode']
                            current_data['pump2_mode'] = desired_state['pump2_mode']
                            current_data['pwm_d3'] = desired_state['pwm_d3']
                            current_data['pwm_d7'] = desired_state['pwm_d7']
                            current_data['pwm_d4'] = desired_state['pwm_d4']
                            current_data['stir_mode'] = desired_state['stir_mode']
                            current_data['stir_int_min'] = desired_state['stir_int_min']
                            current_data['stir_pulse_sec'] = desired_state['stir_pulse_sec']
                            current_data['stir_timed_min'] = desired_state['stir_timed_min']
                            current_data['target_temp'] = desired_state['target_temp']
                            current_data['hysteresis'] = desired_state['hysteresis']
                            current_data['system_mode'] = desired_state['system_mode']
                        else:
                            current_data['system_mode'] = payload.get('system_mode', current_data['system_mode'])

                    elif isinstance(payload, dict):
                        packet_stats['rx_master'] += 1
                        last_master_rx_time = now_mono
                        for k, v in payload.items():
                            if k != 'bottles' and k in current_data:
                                current_data[k] = v

                    update_packet_metrics()
                except json.JSONDecodeError:
                    pass
        except Exception:
            close_serial_conn()
            time.sleep(2)


# --- BACKGROUND WORKER 2: POLLING & LOGGING ---
def polling_worker():
    global boot_defaults_applied, state_sent, last_state_send_mono, thresholds_sent, last_thresh_send_mono
    last_csv_log_mono = -1000.0
    while True:
        if serial_conn:
            if not boot_defaults_applied:
                # Force OFF on first connection only, so a later reconnect does
                # not override a mode the operator selected.
                if all(send_serial_cmd(c) for c in BOOT_DEFAULT_COMMANDS):
                    boot_defaults_applied = True
                    current_data['heater_mode'] = 'OFF'
                    current_data['pump_mode'] = 'OFF'
                    current_data['pump1_mode'] = 'OFF'
                    current_data['pump2_mode'] = 'OFF'
                    current_data['stir_mode'] = 'OFF'
                    current_data['heater'] = False
                    current_data['pump'] = False
                    current_data['pump1'] = False
                    current_data['pump2'] = False
                    current_data['stirrer'] = False
                    print("Boot defaults applied: heater OFF, pump OFF, stirrer OFF")
            if not state_sent:
                # Master keeps actuator modes, PWM limits, and setpoints in RAM
                # only, so restore the operator's desired state on every serial
                # (re)connect.
                cmds = desired_state_commands()
                if all(send_serial_cmd(c) for c in cmds):
                    state_sent = True
                    last_state_send_mono = time.monotonic()
                    print(f"Desired state synced: {', '.join(cmds)}")
            else:
                mismatched = state_mismatch_commands()
                if mismatched:
                    now_mono = time.monotonic()
                    if (now_mono - last_state_send_mono) >= 2.0 and (now_mono - last_user_cmd_mono) >= 1.5:
                        if all(send_serial_cmd(c) for c in mismatched):
                            last_state_send_mono = now_mono
                            print(f"Re-synced drifted Master state: {', '.join(mismatched)}")
            if not thresholds_sent:
                # Master keeps thresholds in RAM only, so re-send on every
                # (re)connect. The master validates the deadbands itself and
                # ignores a malformed line.
                if send_serial_cmd(threshold_command()):
                    thresholds_sent = True
                    last_thresh_send_mono = time.monotonic()
                    print(f"Thresholds sent: {threshold_command()}")
            elif not thresholds_match_current():
                # Master rebooted silently while the Pi stayed connected:
                # its RAM thresholds fell back to defaults. Re-send (debounced
                # so a plain mismatch does not spam at 1 Hz).
                now_mono = time.monotonic()
                if (now_mono - last_thresh_send_mono) >= 2.0:
                    if send_serial_cmd(threshold_command()):
                        last_thresh_send_mono = now_mono
            send_serial_cmd("STATUS")
        else:
            # Serial dropped; force state and THRESH resend on the next connect.
            state_sent = False
            thresholds_sent = False
            if logging_active:
                packet_stats['outgoing'] += 1
                update_packet_metrics()

        if logging_active:
            now_mono = time.monotonic()
            if (now_mono - last_csv_log_mono) >= CSV_LOG_INTERVAL_SECONDS:
                log_data_to_csv()
                last_csv_log_mono = now_mono
            db_sync.maybe_enqueue(
                list(current_data.get('bottles', [])),
                now_mono=now_mono,
                now_unix=time.time(),
                slave_fresh=(now_mono - last_slave_rx_time) < SLAVE_STALE_SECONDS,
            )

        time.sleep(STATUS_POLL_INTERVAL_SECONDS)


# --- LEGIBLE, ALIGNED CSV LOGGING ENGINE ---
CSV_COLUMNS = [
    ("Timestamp",    10), ("Bath_C",        7), ("BAvg_C",        7),
    ("Targ_C",        7), ("Heater",        6), ("Pump",          5),
    ("Stir",          5), ("Water",         6), ("Pkt_Tot",       8),
    ("Pkt_TX",        7), ("Pkt_RX",        7), ("Pkt_Lost",      8),
    ("Loss_%",        7),
]
for _i in range(1, 5):
    _p = f"B{_i}"
    CSV_COLUMNS.extend([
        (f"{_p}_Temp",  8), (f"{_p}_pH",    7), (f"{_p}_CH4",   9),
        (f"{_p}_CH4mL", 8), (f"{_p}_CO2",   8), (f"{_p}_CO2mL", 8),
        (f"{_p}_Pa",    9),
    ])

def fmt_val(val, decimals=2, sentinels=(-999, -999.0, -1, -1.0)):
    if val is None or val == "":
        return "null"
    try:
        n = float(val)
        if n in sentinels or n <= -50.0:
            return "null"
        if decimals == 0 or n.is_integer():
            return str(int(round(n)))
        return f"{n:.{decimals}f}"
    except (ValueError, TypeError):
        return "null"

def format_aligned_row(values):
    padded = []
    for (col_name, width), val in zip(CSV_COLUMNS, values):
        s = str(val)
        if col_name in ("Timestamp", "Heater", "Pump", "Stir", "Water"):
            padded.append(s.ljust(width))
        else:
            padded.append(s.rjust(width))
    return " , ".join(padded) + "\n"

def get_todays_filename():
    return os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y-%m-%d')}.csv")

def write_headers_if_new(filepath):
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        header_names = [col[0] for col in CSV_COLUMNS]
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(format_aligned_row(header_names))

def log_data_to_csv():
    if not logging_active:
        return
    try:
        fp = get_todays_filename()
        write_headers_if_new(fp)

        now_mono = time.monotonic()
        master_fresh = (now_mono - last_master_rx_time) < SLAVE_STALE_SECONDS
        slave_fresh = (now_mono - last_slave_rx_time) < SLAVE_STALE_SECONDS

        row = [
            datetime.now().strftime("%H:%M:%S"),
            fmt_val(current_data.get('temp'), 2) if master_fresh else "null",
            fmt_val(current_data.get('bottle_avg_temp'), 2) if slave_fresh else "null",
            fmt_val(current_data.get('target_temp'), 1) if master_fresh else "null",
            "ON" if (master_fresh and current_data.get('heater')) else ("OFF" if master_fresh else "null"),
            "ON" if (master_fresh and current_data.get('pump')) else ("OFF" if master_fresh else "null"),
            "ON" if (master_fresh and current_data.get('stirrer')) else ("OFF" if master_fresh else "null"),
            "LOW" if (master_fresh and current_data.get('water_low')) else ("OK" if master_fresh else "null"),
            packet_stats['total'],
            packet_stats['outgoing'],
            packet_stats['incoming'],
            packet_stats['lost'],
            f"{packet_stats['loss_pct']:.1f}%"
        ]

        bottles = current_data.get('bottles', []) if slave_fresh else []
        b_map = {b.get('id'): b for b in bottles if isinstance(b, dict) and 'id' in b}

        for i in range(1, 5):
            b = b_map.get(i)
            if b and slave_fresh:
                row.extend([
                    fmt_val(b.get('temp'), 2, (-999, -999.0)),
                    fmt_val(b.get('ph'), 2, (-1, -1.0)),
                    fmt_val(b.get('methane'), 1, (-1, -1.0)),
                    fmt_val(b.get('ch4_ml'), 2, (-1, -1.0)),
                    fmt_val(b.get('co2'), 0, (-1, -1.0, -2)),
                    fmt_val(b.get('co2_ml'), 2, (-1, -1.0)),
                    fmt_val(b.get('press'), 0, (-1, -1.0))
                ])
            else:
                row.extend(['null', 'null', 'null', 'null', 'null', 'null', 'null'])

        with open(fp, 'a', encoding='utf-8') as f:
            f.write(format_aligned_row(row))
    except Exception:
        pass

# Disabled for WiFi
# threading.Thread(target=disable_wifi_client_and_stop_hotspot, daemon=True).start()
threading.Thread(target=start_download_server, daemon=True).start()
threading.Thread(target=clock_sync_worker, daemon=True).start()
threading.Thread(target=telemetry_worker, daemon=True).start()
threading.Thread(target=serial_worker, daemon=True).start()
threading.Thread(target=polling_worker, daemon=True).start()
db_sync.start()


MOBILE_PORTAL_HTML = """
<!doctype html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
    <title>InVitro Log Download</title>
    <style>
        * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        body {
            margin: 0; min-height: 100vh; display: flex; align-items: center; justify-content: center;
            background: #e4ecf7; padding: 20px; color: #1c1c1e;
        }
        .card {
            background: #ffffff; border: 1px solid #dfe4ec; border-radius: 20px;
            padding: 26px 22px; width: 100%; max-width: 360px; text-align: center;
        }
        h2 { margin: 0 0 6px 0; font-size: 20px; }
        .file-pill {
            display: inline-block; background: #edf1f7; color: #007aff; font-weight: 600;
            font-size: 13px; padding: 5px 12px; border-radius: 10px; margin-bottom: 18px;
        }
        .field { text-align: left; margin-bottom: 12px; }
        label { display: block; font-size: 11px; font-weight: 600; color: #58585c; text-transform: uppercase; margin-bottom: 4px; }
        input {
            width: 100%; padding: 10px 12px; font-size: 16px; border-radius: 10px;
            border: 1px solid #dfe4ec; background: #edf1f7;
        }
        button {
            width: 100%; padding: 12px; font-size: 15px; font-weight: 600; color: #004099;
            background: #d6e8ff; border: 1px solid #8ec0ff; border-radius: 12px; cursor: pointer; margin-top: 6px;
        }
        .err { color: #ff3b30; font-size: 13px; font-weight: 600; margin-bottom: 10px; }
    </style>
</head>
<body>
    <div class="card">
        <h2>InVitro Log Portal</h2>
        <div class="file-pill">{{ filename }}</div>
        {% if error %}<div class="err">{{ error }}</div>{% endif %}
        <form method="POST">
            <div class="field"><label>Username</label><input type="text" name="username" placeholder="invitro" required autocapitalize="none" /></div>
            <div class="field"><label>Password</label><input type="password" name="password" placeholder="••••••••" required /></div>
            <button type="submit">LOG IN & DOWNLOAD CSV</button>
        </form>
    </div>
</body>
</html>
"""


# --- WEB & REST ROUTES ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/status')
def status():
    now_mono = time.monotonic()
    master_fresh = (now_mono - last_master_rx_time) < SLAVE_STALE_SECONDS
    slave_fresh = (now_mono - last_slave_rx_time) < SLAVE_STALE_SECONDS
    res = current_data.copy()
    if not master_fresh:
        res['temp'] = -999.0
        res['bottle_avg_temp'] = -999.0
        res['water_adc'] = -1
        res['float_state'] = '--'
    if not slave_fresh:
        res['bottles'] = []
        res['bottle_avg_temp'] = -999.0
    else:
        res['bottles'] = [b for b in res.get('bottles', []) if is_valid_bottle_payload(b)]
    res['logging'] = logging_active
    res['packets'] = packet_stats
    res['sys'] = cached_sys_stats
    res['clock'] = get_clock_payload()
    return jsonify(res)

@app.route('/raw')
def raw():
    try:
        limit = int(request.args.get('limit', '100'))
        after_arg = request.args.get('after')
        after = int(after_arg) if after_arg is not None else None
        if limit < 1 or (after is not None and after < 0):
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({'error': 'after must be non-negative and limit must be at least 1'}), 400

    limit = min(limit, 500)
    with raw_lines_lock:
        buffered_lines = list(raw_lines)
        newest_seq = raw_line_seq
        selected = buffered_lines[-limit:] if after is None else [line for line in buffered_lines if line['seq'] > after][:limit]
        response = jsonify({
            'seq': newest_seq,
            'count': len(selected),
            'buffered': len(buffered_lines),
            'connected': serial_conn is not None,
            'lines': selected
        })
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.route('/control', methods=['POST'])
def control_api():
    """Handles Heater, Pump, Stirrer, and Hysteresis Target updates from the Controls tab."""
    global thresholds, last_user_cmd_mono
    body = request.json or {}
    action = body.get('action')

    water_adc = current_data.get('water_adc', -1)
    try:
        water_adc = int(water_adc)
    except (TypeError, ValueError):
        water_adc = -1
    out_stop_thr = int(current_data.get('out_stop_thr', OUT_PUMP_STOP_ADC))
    in_stop_thr = int(current_data.get('in_stop_thr', IN_PUMP_STOP_ADC))
    # Heater shares the OUT pump's critical-dry cutoff.
    # When analog_visual_only is True, A9 is telemetry-only and does not gate the heater.
    float_dry = bool(current_data.get('float_enabled')) and (
        bool(current_data.get('float_low')) or bool(current_data.get('float_anomaly'))
    )
    analog_dry = (not bool(current_data.get('analog_visual_only'))) and (0 <= water_adc <= out_stop_thr)
    heater_water_low = bool(current_data.get('water_crit')) or float_dry or analog_dry
    leak_trip = bool(current_data.get('leak_enabled') and current_data.get('pump_leak'))
    heater_safety_trip = bool(heater_water_low or leak_trip)

    if action == 'heater':
        mode = body.get('mode', 'AUTO')
        if mode in ('AUTO', 'ON', 'OFF'):
            desired_state['heater_mode'] = mode
            last_user_cmd_mono = time.monotonic()
            send_serial_cmd(f"HEATER_{mode}")
            current_data['heater_mode'] = mode
            if mode == 'ON' and not heater_safety_trip:
                current_data['heater'] = True
            elif mode == 'OFF' or heater_safety_trip:
                current_data['heater'] = False
            return jsonify({'status': 'success'})

    elif action in ('pump', 'pump1', 'pump2'):
        mode = body.get('mode', 'AUTO')
        if mode in ('AUTO', 'ON', 'OFF'):
            # FORCE ON is debug-only in the master: naively on/off, ignoring
            # water-level interlocks (MODE_OFF/leak still cut it there).
            # Mirror that here optimistically; STATUS telemetry confirms.
            if action == 'pump1':
                desired_state['pump1_mode'] = mode
                last_user_cmd_mono = time.monotonic()
                send_serial_cmd(f"PUMP1_{mode}")
                current_data['pump1_mode'] = mode
                current_data['pump_mode'] = mode
                current_data['pump1'] = (mode == 'ON') and not leak_trip and current_data.get('pwm_d3', 255) > 0
            elif action == 'pump2':
                desired_state['pump2_mode'] = mode
                last_user_cmd_mono = time.monotonic()
                send_serial_cmd(f"PUMP2_{mode}")
                current_data['pump2_mode'] = mode
                current_data['pump2'] = (mode == 'ON') and not leak_trip and current_data.get('pwm_d7', 255) > 0
            else:
                desired_state['pump1_mode'] = mode
                desired_state['pump2_mode'] = mode
                last_user_cmd_mono = time.monotonic()
                send_serial_cmd(f"PUMP_{mode}")
                current_data['pump_mode'] = mode
                current_data['pump1_mode'] = mode
                current_data['pump2_mode'] = mode
                current_data['pump1'] = (mode == 'ON') and not leak_trip and current_data.get('pwm_d3', 255) > 0
                current_data['pump2'] = (mode == 'ON') and not leak_trip and current_data.get('pwm_d7', 255) > 0
            current_data['pump'] = bool(current_data.get('pump1') or current_data.get('pump2'))
            return jsonify({'status': 'success'})

    elif action == 'mosfet_pwm':
        pin = str(body.get('pin', '')).strip().upper()
        if pin in ('D3', 'D7', 'D4'):
            try:
                pwm_val = max(0, min(255, int(body.get('pwm', 255))))
            except (TypeError, ValueError):
                return jsonify({'status': 'error', 'message': 'Invalid PWM value'}), 400
            desired_state[f"pwm_{pin.lower()}"] = pwm_val
            last_user_cmd_mono = time.monotonic()
            send_serial_cmd(f"PWM:{pin}:{pwm_val}")
            current_data[f"pwm_{pin.lower()}"] = pwm_val
            return jsonify({'status': 'success', 'pin': pin, 'pwm': pwm_val})

    elif action == 'stirrer':
        mode_str = body.get('mode', 'OFF')
        mode_map = {'OFF': 0, 'ON': 1, 'PULSE': 2, 'TIMED': 3}
        m_int = mode_map.get(mode_str, 0)


        mins = max(1, int(body.get('minutes', 10)))
        secs = max(1, int(body.get('seconds', 30)))
        if mode_str not in mode_map:
            mode_str = 'OFF'
        desired_state['stir_mode'] = mode_str
        if mode_str == 'PULSE':
            desired_state['stir_int_min'] = mins
            desired_state['stir_pulse_sec'] = secs
        elif mode_str == 'TIMED':
            desired_state['stir_timed_min'] = mins
            desired_state['stir_started_mono'] = time.monotonic()
        last_user_cmd_mono = time.monotonic()
        send_serial_cmd(f"STIR:{m_int}:{mins}:{secs}")
        current_data['stir_mode'] = mode_str
        if mode_str == 'PULSE':
            current_data['stir_int_min'] = mins
            current_data['stir_pulse_sec'] = secs
        elif mode_str == 'TIMED':
            current_data['stir_timed_min'] = mins
            current_data['stir_rem_sec'] = mins * 60
        current_data['stirrer'] = (mode_str != 'OFF') and not leak_trip
        return jsonify({'status': 'success'})

    elif action == 'temp_target':
        target = round(float(body.get('target', 39.0)), 1)
        hyst = round(float(body.get('hysteresis', 0.3)), 1)
        target = max(20.0, min(50.0, target))
        hyst = max(0.1, min(5.0, hyst))
        desired_state['target_temp'] = target
        desired_state['hysteresis'] = hyst
        last_user_cmd_mono = time.monotonic()
        send_serial_cmd(f"TEMP:{target:.1f}:{hyst:.1f}")
        current_data['target_temp'] = target
        current_data['hysteresis'] = hyst
        return jsonify({'status': 'success'})

    elif action == 'thresholds':
        # POST {"action": "thresholds", "out_stop": .., "dry": ..,
        #       "in_stop": .., "leak": ..}
        # Volatile: updates the live dict and re-sends THRESH:... now.
        # Lost on Flask restart (falls back to the file constants).
        # Trip-only: no recover deadbands.
        # Trip-only: no recover deadbands.
        try:
            new = {
                'out_stop': int(body.get('out_stop')),
                'dry': int(body.get('dry')),
                'in_stop': int(body.get('in_stop')),
                'leak': int(body.get('leak')),
            }
        except (TypeError, ValueError):
            return jsonify({'status': 'error',
                            'message': 'All four thresholds are required ints'}), 400
        if not validate_thresholds(new):
            return jsonify({'status': 'error',
                            'message': 'Invalid thresholds: need 0..1023 each'}), 400
        thresholds = new
        send_serial_cmd(threshold_command())
        current_data['out_stop_thr'] = new['out_stop']
        current_data['water_thr'] = new['dry']
        current_data['in_stop_thr'] = new['in_stop']
        current_data['leak_thr'] = new['leak']
        return jsonify({'status': 'success', 'thresholds': new,
                        'command': threshold_command()})

    return jsonify({'status': 'error', 'message': 'Invalid control action'}), 400

@app.route('/sys_stats')
def sys_stats():
    out = cached_sys_stats.copy()
    out['packets'] = packet_stats
    return jsonify(out)

@app.route('/reset_packets', methods=['POST'])
def reset_packets():
    for k in ('total', 'outgoing', 'incoming', 'rx_master', 'rx_slave', 'lost'):
        packet_stats[k] = 0
    packet_stats['loss_pct'] = 0.0
    return jsonify({'status': 'success', 'packets': packet_stats})

@app.route('/toggle_logging', methods=['POST'])
def toggle_logging():
    global logging_active
    logging_active = not logging_active
    db_sync.set_logging_active(logging_active)
    if logging_active:
        log_data_to_csv()
        now_mono = time.monotonic()
        db_sync.maybe_enqueue(
            list(current_data.get('bottles', [])),
            now_mono=now_mono,
            now_unix=time.time(),
            slave_fresh=(now_mono - last_slave_rx_time) < SLAVE_STALE_SECONDS,
        )
    return jsonify({'status': 'success', 'logging': logging_active})

@app.route('/download/info', methods=['POST'])
def download_info():
    global download_target
    filename = os.path.basename((request.json or {}).get('filename', ''))
    if not filename or not filename.lower().endswith('.csv') or not os.path.exists(os.path.join(LOG_DIR, filename)):
        return jsonify({'status': 'error', 'message': 'Select a valid log file first.'}), 400

    ip = get_lan_ip()
    if ip == "Disconnected":
        return jsonify({'status': 'error', 'message': 'No LAN connection available.'}), 503

    download_target = filename
    url = f"http://{ip}:{DOWNLOAD_PORT}/"
    return jsonify({
        'status': 'success',
        'filename': filename,
        'ip': ip,
        'port': DOWNLOAD_PORT,
        'url': url,
        'url_qr': make_qr_data_uri(url)
    })

@app.route('/m/<path:filename>', methods=['GET', 'POST'])
def mobile_download_portal(filename):
    safe_name = os.path.basename(filename)
    filepath = os.path.join(LOG_DIR, safe_name)
    if not os.path.exists(filepath):
        return "Log file not found.", 404

    error = None
    if request.method == 'POST':
        if request.form.get('username', '').strip() == PORTAL_USER and request.form.get('password', '') == PORTAL_PASS:
            return send_from_directory(os.path.abspath(LOG_DIR), safe_name, as_attachment=True, download_name=safe_name)
        error = "Invalid username or password."

    return render_template_string(MOBILE_PORTAL_HTML, filename=safe_name, error=error)

@app.route('/set_mode', methods=['POST'])
def set_mode():
    mode = request.json.get('mode')
    if mode in ['AUTO', 'OFF']:
        global last_user_cmd_mono
        desired_state['system_mode'] = mode
        last_user_cmd_mono = time.monotonic()
        send_serial_cmd(f"MODE_{mode}")
        current_data['system_mode'] = mode
        return jsonify({'status': 'success', 'system_mode': mode})
    return jsonify({'status': 'error'})

@app.route('/command', methods=['POST'])
def command():
    if request.json.get('command') == "SHUTDOWN":
        subprocess.run(["sync"])
        subprocess.Popen(["sudo", "shutdown", "-h", "now"])
        return jsonify({'status': 'shutting down'})
    return jsonify({'status': 'ignored'})

@app.route('/files')
def list_files():
    files = glob.glob(os.path.join(LOG_DIR, "*.csv"))
    names = sorted([os.path.basename(f) for f in files], reverse=True)
    return jsonify(names)

@app.route('/read_log')
def read_log():
    filename = os.path.basename(request.args.get('filename', ''))
    max_lines = min(int(request.args.get('lines', 40)), 200)
    filepath = os.path.join(LOG_DIR, filename)

    if not filename or not os.path.exists(filepath):
        return jsonify({'status': 'error'}), 404

    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            first_line = f.readline()
            tail_lines = list(deque(f, maxlen=max_lines))

        raw_text = first_line + "".join(reversed(tail_lines))
        return jsonify({
            'status': 'success',
            'filename': filename,
            'total_shown': len(tail_lines),
            'raw': raw_text
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/get_drives')
def get_drives():
    drives = []
    try:
        out = subprocess.check_output(['lsblk', '-r', '-n', '-o', 'NAME,TYPE,MOUNTPOINT']).decode('utf-8')
        for line in out.strip().split('\n'):
            parts = line.split()
            if len(parts) >= 1 and parts[0].startswith('sd'):
                dev = f"/dev/{parts[0]}"
                if not os.path.ismount(MOUNT_POINT):
                    subprocess.run(f"sudo mount -o uid=1000,gid=1000 {dev} {MOUNT_POINT}", shell=True)
                break
    except Exception:
        pass

    if os.path.ismount(MOUNT_POINT):
        try:
            total, used, free = shutil.disk_usage(MOUNT_POINT)
            drives.append({
                'path': MOUNT_POINT,
                'name': "USB Drive",
                'free_gb': round(free / (2**30), 1),
                'total_gb': round(total / (2**30), 1)
            })
        except Exception:
            pass
    return jsonify(drives)

@app.route('/export', methods=['POST'])
def export_data():
    target = request.json.get('filename')
    dest = request.json.get('dest_path')
    src = os.path.join(LOG_DIR, target)
    out_file = os.path.join(dest, target)
    if not os.path.exists(src) or not os.path.ismount(dest):
        return jsonify({'status': 'error', 'message': 'Drive or log unavailable.'})
    try:
        shutil.copy2(src, out_file)
        subprocess.run(["sync"])
        return jsonify({'status': 'success', 'message': 'Export Successful!'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/get_ip')
def get_ip():
    ip = get_lan_ip()
    mode_str = "Ethernet (LAN) · Hotspot Active" if hotspot_active else "Ethernet (LAN)"
    return jsonify({'ip': ip, 'ssid': mode_str})

@app.route('/get_timezones')
def get_timezones():
    return jsonify(CACHED_TIMEZONES)

@app.route('/set_timezone', methods=['POST'])
def set_timezone():
    try:
        tz = (request.json or {}).get('timezone', '').strip()
        if not tz:
            return jsonify({'status': 'error'}), 400
        subprocess.run(['sudo', 'timedatectl', 'set-timezone', tz], check=True, timeout=5)
        if hasattr(time, 'tzset'):
            time.tzset()
        return jsonify({'status': 'success', 'clock': get_clock_payload()})
    except Exception:
        return jsonify({'status': 'error'})

@app.route('/set_time', methods=['POST'])
def set_time():
    global manual_time_set, clock_synced
    try:
        dt_str = (request.json or {}).get('datetime', '').strip()
        if not dt_str:
            return jsonify({'status': 'error'}), 400
        subprocess.run(['sudo', 'timedatectl', 'set-ntp', 'false'], check=False, timeout=5)
        subprocess.run(['sudo', 'date', '-s', dt_str], check=True, timeout=5)
        if hasattr(time, 'tzset'):
            time.tzset()
        manual_time_set = True
        clock_synced = True
        return jsonify({'status': 'success', 'clock': get_clock_payload()})
    except Exception:
        return jsonify({'status': 'error'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)

# Repository Index

Scope: every part of the repository, and the document that describes it. Use this
to find the right file before reading anything else.

All documentation lives in `docs/`. Agent-written documents close with an
`Updated at YYYY-MM-DD-HH:MM.` footer. `docs/hardware.md` and `docs/calibration.md`
are human-owned: read them, never edit them, and report outdated content to the
user instead.

## 1. Repository layout

| Path | Contents |
|---|---|
| [`firmware/`](../firmware/) | One directory per PlatformIO program. All microcontroller code. |
| [`firmware/tests/`](../firmware/tests/) | One-off test sketches, one subdirectory per PlatformIO environment. Scratch code, not a subsystem, and not documented. |
| [`dashboard/`](../dashboard/) | React + TypeScript + Vite dashboard, its Supabase project, and the dev database script. |
| [`scripts-hardware/`](../scripts-hardware/) | Bun hardware tools and the PlatformIO WT32 passthrough upload hook. |
| [`verification/`](../verification/) | Report data collection: serial capture, analysis, boot loop, fake Mega slave, fidelity check, SQL check suites, live write-contract test, dashboard load test. Runs land in `verification/runs/` (git-ignored). [verification-toolkit.md](verification-toolkit.md) |
| [`video-demo/`](../video-demo/) | Rust/fframes project that renders the slow walkthrough video of the display-v9 UI from simulator snapshots. [video-demo.md](video-demo.md) |
| [`video-demo/hyperframes/`](../video-demo/hyperframes/) | Separate HyperFrames (HTML-to-video) project: the 142 s dashboard walkthrough ending on a QR code, built from frame-exact captures of the real app (`capture/capture.ts`). [dashboard-demo-video.md](dashboard-demo-video.md) |
| [`video-demo/hyperframes-mobile/`](../video-demo/hyperframes-mobile/) | The same walkthrough on the dashboard's phone layout: a 390 px touch screen shown as a phone in a landscape film. [dashboard-demo-video.md](dashboard-demo-video.md) |
| [`video-demo/hyperframes-presentasi/`](../video-demo/hyperframes-presentasi/) | The Indonesian presentation film of the project (in progress): five sections, Indonesian variants of the display and dashboard demos, the voice-over script in `NASKAH.md` and every on-screen text in `TEKS-LAYAR.md`. [presentation-video-handover.md](plans-and-audits/presentation-video-handover.md) |
| [`platformio.ini`](../platformio.ini) | Every firmware build environment. |
| [`docs/`](.) | All documentation, human and agent-written. |
| [`docs/raspi-docs/`](raspi-docs/) | Documentation of the live Raspberry Pi `invitrocontroller` system: board, OS, kiosk, backend, firmware, logging, network. |
| [`docs/plans-and-audits/`](plans-and-audits/) | Plans, reviews and audits: documents about work, not about a subsystem as built. |
| [`.backup/`](../.backup/) | Local full-flash images and digests. Git-ignored, not committed. |
| [`.pio/`](../.pio/) | PlatformIO build output. Git-ignored. |
| [`compile_commands.json`](../compile_commands.json) | Editor tooling: the clangd compilation database, merged from every PlatformIO environment by [`gen-compile-db.sh`](../gen-compile-db.sh) |

## 2. Firmware

A subsystem is one microcontroller, one backend, or one frontend. Only these are
documented. Test sketches in `firmware/tests/` are not subsystems.

| Directory | Board | Document |
|---|---|---|
| [`firmware/display-v9/`](../firmware/display-v9/) | ESP32-S3 DevKitC-1 | [display-docs.md](display-docs.md), [link-serial-protocol.md](link-serial-protocol.md), [display-provisioning-ap.md](display-provisioning-ap.md) (retired), [display-sim.md](display-sim.md), [display-debug-flag.md](display-debug-flag.md), [verification-toolkit.md](verification-toolkit.md) (`display-v9-metrics`) |
| [`firmware/wt32-eth01_captive-recon/`](../firmware/wt32-eth01_captive-recon) | WT32-ETH01 | [wt32-eth01-captive-recon.md](wt32-eth01-captive-recon.md) |
| [`firmware/network-master/`](../firmware/network-master) | WT32-ETH01 | [network-master.md](network-master.md) (production), [link-serial-protocol.md](link-serial-protocol.md), [verification-toolkit.md](verification-toolkit.md) (`network-master-metrics`) |
| [`firmware/motor-driver/`](../firmware/motor-driver) | ATmega328 Nano | [platformio-environments.md](platformio-environments.md) §3 (L298N PWM ramp demo) |
| [`firmware/methane-calibrate/`](../firmware/methane-calibrate) | ATmega2560 Mega Mini | [sensor-calibration-firmware.md](sensor-calibration-firmware.md) §4 |
| [`firmware/pressure-calibrate/`](../firmware/pressure-calibrate) | ATmega328 Uno | [sensor-calibration-firmware.md](sensor-calibration-firmware.md) §3 |
| [`firmware/temp-probe/`](../firmware/temp-probe) | ATmega2560 Mega Mini | [sensor-calibration-firmware.md](sensor-calibration-firmware.md) §5 |
| [`firmware/co2-calibrate/`](../firmware/co2-calibrate) | ATmega2560 Mega Mini | [sensor-calibration-firmware.md](sensor-calibration-firmware.md) §2 |
| [`firmware/ph-calibrate/`](../firmware/ph-calibrate) | ATmega2560 Mega Mini | [sensor-calibration-firmware.md](sensor-calibration-firmware.md) §6 |

### Firmware documents

| Document | Covers |
|---|---|
| [platformio-environments.md](platformio-environments.md) | `platformio.ini`: environment table, source filters, display build flags, commands, fixed defects |
| [verification-toolkit.md](verification-toolkit.md) | Report data collection: `display-v9-metrics` / `network-master-metrics` builds, `MET` line reference, `DBG` fault injection, host tools in `verification/`, procedures per measurement, what each number includes, `sample_interval_s` enqueue change |
| [compile-commands.md](compile-commands.md) | `compile_commands.json` and `gen-compile-db.sh`: the clangd compilation database, regeneration, and which errors it cannot remove |
| [display-docs.md](display-docs.md) | The `display-v9` UI: real WT32 sensor model, unavailable-data semantics, USB controls, hold-to-confirm |
| [sensor-calibration-firmware.md](sensor-calibration-firmware.md) | The five sensor calibration programs |
| [methane-calibration-report.md](methane-calibration-report.md) | Script that builds methane calibration charts and tables from `results.txt` |
| [pressure-calibration-plot.md](pressure-calibration-plot.md) | Script that builds an interactive (hover) HTML chart from `firmware/pressure-calibrate/results.txt`, with the mean of each stable pressure step |
| [wt32-eth01-captive-recon.md](wt32-eth01-captive-recon.md) | Captive portal recon firmware |
| [network-master.md](network-master.md) | Production WT32 firmware: WT32-hosted portal login page, database configuration pull, run snapshots and sensor upload |
| [link-serial-protocol.md](link-serial-protocol.md) | `rusim-line` v1 wire spec: wiring, line rules, credential-free command set, log forwarding, `PASSTH`, RS485 follow-on |
| [display-wt32-link.md](display-wt32-link.md) | Retired: replaced by `link-serial-protocol.md` |
| [db-sync-experiment-ntp.md](db-sync-experiment-ntp.md) | Supabase latest-experiment sync, mismatch warn, NTP (backlog #1/#9/#12) |
| [display-provisioning-ap.md](display-provisioning-ap.md) | Retired display-hosted provisioning; login form is served by the WT32 (`network-master.md`) |
| [display-sim.md](display-sim.md) | `[env:display-sim]`: native PC/SDL build of the display-v9 UI |
| [display-debug-flag.md](display-debug-flag.md) | `IS_DEBUG`: compile-time debug gate (login bypass on `/setup`) |
| [display-lvgl-9-6-port.md](display-lvgl-9-6-port.md) | LVGL 9.3.0 -> 9.6.0 port: config + deprecated-API changes |
| [memory-safety-hardening.md](memory-safety-hardening.md) | Change record: RAII ownership on `display-v9`, bounded buffers and queue on `network-master`, and what the later link rework superseded |
| [flash-factory-tool.md](flash-factory-tool.md) | `scripts-hardware/flash-factory.ts` and the factory image |
| [captive-portal-login-script.md](captive-portal-login-script.md) | `legacy/pi/captive-portal-login.sh`: the firmware login sequence as a one-shot bash script |
| [legacy-slave.md](legacy-slave.md) | `legacy/slave/new-slave.cpp`: 4-bottle sensor slave, JSON protocol, USB stream, HX711 init trap, known gaps |
| [legacy-slave-flowchart.md](legacy-slave-flowchart.md) | `legacy/slave/new-slave.cpp`: 11 flowcharts (Mermaid source, Indonesian labels) for the report, rendered to `docs/img/legacy-slave-flowchart/` as SVG and PNG |
| [legacy-master.md](legacy-master.md) | `legacy/master/master.cpp`: water-bath master firmware, MOSFET PWM pump and stirrer ramping, hysteresis, Pi USB serial commands |

## 3. Dashboard

| Path | Role |
|---|---|
| [`dashboard/src/App.tsx`](../dashboard/src/App.tsx) | Root component, routing, panels |
| [`dashboard/src/data.ts`](../dashboard/src/data.ts) | All Supabase reads, the session lifecycle, parameter metadata |
| [`dashboard/src/auth.ts`](../dashboard/src/auth.ts) | `useAuth` hook, `localStorage` session, client-side backoff |
| [`dashboard/src/supabase.ts`](../dashboard/src/supabase.ts) | Typed client factory, `device_data` schema default, session header |
| [`dashboard/src/csv.ts`](../dashboard/src/csv.ts) | RFC 4180 export of an experiment's readings |
| [`dashboard/src/types/domain.ts`](../dashboard/src/types/domain.ts) | Domain types shared across the app |
| [`dashboard/src/types/database.ts`](../dashboard/src/types/database.ts) | Generated from the live database |
| [`dashboard/src/metrics.ts`](../dashboard/src/metrics.ts) | Opt-in (`?metrics`) timing records for the verification report |
| [`dashboard/src/styles.css`](../dashboard/src/styles.css) | All styling and the motion layer |
| [`dashboard/src/motion.ts`](../dashboard/src/motion.ts) | Sliding indicator and once-per-visit entrance hooks |
| [`dashboard/scripts/dev-db.ts`](../dashboard/scripts/dev-db.ts) | Local Postgres bootstrap, migrations, seeding, token application |
| [`dashboard/supabase/migrations/`](../dashboard/supabase/migrations) | Applied in filename order |
| [`dashboard/supabase/seed.sql`](../dashboard/supabase/seed.sql) | Development seed data |
| [`dashboard/supabase/config.toml`](../dashboard/supabase/config.toml) | Supabase CLI project config |
| [`dashboard/netlify.toml`](../dashboard/netlify.toml) | Build, publish directory, security headers, SPA redirect |

### Dashboard documents

| Document | Covers |
|---|---|
| [dashboard.md](dashboard.md) | Full walkthrough: running it, auth end to end, from a row to a chart point, statistics, CSV export, `dev-db`, deployment |
| [dashboard-demo-video.md](dashboard-demo-video.md) | The dashboard demo videos (`video-demo/hyperframes/` and its phone-layout version `video-demo/hyperframes-mobile/`): how the app is recorded frame by frame, how the films are built, how to re-capture and render |
| [database.md](database.md) | Schema catalog for `device_data` and the unused `public` schema, relation inventories, exposure |

## 3a. Legacy / Raspberry Pi

| Path | Role |
|---|---|
| [`legacy/pi/water-control-system/`](../legacy/pi/water-control-system) | Mirror of the live Pi project: `web_control.py`, `db_sync.py`, `templates/index.html`, `water_control_arduino/`, `logs/`. Edit here, then copy to the Pi. [pi-water-control-system-mirror.md](pi-water-control-system-mirror.md). The kiosk text is scaled by 20 %; see [pi-kiosk-font-scale.md](pi-kiosk-font-scale.md). Manual deploy plus automatic master-firmware flash: [`sync_pi.sh`](../sync_pi.sh), also installed at `/home/invitro/sync_pi.sh` on the Pi — [pi-sync-script.md](pi-sync-script.md). Unshipped stylesheet experiment for the kiosk page (the file was deleted; it is kept for reference): [pi-kiosk-ui-css-redesign.md](pi-kiosk-ui-css-redesign.md). |
| [`legacy/pi/captive-portal-login.sh`](../legacy/pi/captive-portal-login.sh) | Bash reimplementation of the master firmware's captive-portal login sequence. [captive-portal-login-script.md](captive-portal-login-script.md). |
| [`legacy/pi/install-leaf.sh`](../legacy/pi/install-leaf.sh) | Installs the `leaf` terminal reader on the Pi. [raspi-docs/14-leaf-reader.md](raspi-docs/14-leaf-reader.md). |
| [`legacy/slave/new-slave.cpp`](../legacy/slave/new-slave.cpp) | ATmega2560 Mega Mini sensor slave: 4 bottles of pH, CH4, temperature, CO2 and pressure, published as JSON over RS485 and USB. [legacy-slave.md](legacy-slave.md). |
| [`legacy/master/master.cpp`](../legacy/master/master.cpp) | ATmega2560 Mega Mini water-bath master controller: bath DS18B20, Slave UART poller, heater/pump overrides, and 3-second MOSFET PWM ramping on D3 for the pump and D4 for the stirrer. [legacy-master.md](legacy-master.md). |
| [`legacy/pi/water-control-system/flask_cli.py`](../legacy/pi/water-control-system/flask_cli.py) | Python CLI for the Flask server: every `/control` action plus all `POST`/`GET` endpoints and `SHUTDOWN`, with friendly subcommand names. [legacy-flask-cli.md](legacy-flask-cli.md). |
| [`scripts-hardware/read-legacy-slave.ts`](../scripts-hardware/read-legacy-slave.ts) | Bun wrapper that reads the slave's JSON stream and prints a per-bottle table. [legacy-slave-json-wrapper.md](legacy-slave-json-wrapper.md). |
| [`scripts-hardware/monitor-legacy-pi.ts`](../scripts-hardware/monitor-legacy-pi.ts) | Bun monitor for the master on the Pi over SSH: `/status` polling by default, `--raw` follows the Flask app's `/raw` buffer without stopping the service. [legacy-pi-remote-monitor.md](legacy-pi-remote-monitor.md). |
| [`scripts-hardware/legacy-master-usb.ts`](../scripts-hardware/legacy-master-usb.ts) | Bun interactive REPL for the legacy master over direct USB serial (115200 baud): sends `STATUS`/`MODE_*`/`HEATER_*`/`PUMP_*`/`PWM:*`/`STIR:*`/`TEMP:*` commands and prints `master_status` + forwarded slave telemetry. [legacy-master-usb-tool.md](legacy-master-usb-tool.md). |

## 3b. Raspberry Pi system documentation (`raspi-docs/`)

Documentation of the live `invitrocontroller` Raspberry Pi 3B system, produced
from SSH inspection. Index: [raspi-docs/README.md](raspi-docs/README.md).

| Document | Covers |
|---|---|
| [raspi-docs/README.md](raspi-docs/README.md) | Overview, quick facts, architecture at a glance, current runtime state |
| [raspi-docs/01-hardware-and-os.md](raspi-docs/01-hardware-and-os.md) | Board, OS, toolchain, packages |
| [raspi-docs/02-boot-and-kiosk.md](raspi-docs/02-boot-and-kiosk.md) | Autologin, LightDM, openbox, PM2, Chromium kiosk |
| [raspi-docs/03-project-overview.md](raspi-docs/03-project-overview.md) | `water-control-system` and its three copies |
| [raspi-docs/04-backend-web-control.md](raspi-docs/04-backend-web-control.md) | Flask backend, routes, workers, CSV logging |
| [raspi-docs/05-frontend-ui.md](raspi-docs/05-frontend-ui.md) | Kiosk dashboard: tabs, indicators, bottle grid |
| [raspi-docs/06-master-firmware.md](raspi-docs/06-master-firmware.md) | Arduino master sketch `water_control_arduino.ino` |
| [raspi-docs/07-data-and-logging.md](raspi-docs/07-data-and-logging.md) | CSV schema, logs, USB export |
| [raspi-docs/08-auxiliary-tools.md](raspi-docs/08-auxiliary-tools.md) | Helper scripts, analog readings, rpi-clone |
| [raspi-docs/09-network-and-services.md](raspi-docs/09-network-and-services.md) | Network, enabled services, cloudflared |
| [raspi-docs/10-security-and-caveats.md](raspi-docs/10-security-and-caveats.md) | Risks, offline state, observations |
| [raspi-docs/11-key-paths.md](raspi-docs/11-key-paths.md) | Quick path reference |
| [raspi-docs/12-copies-and-git-state.md](raspi-docs/12-copies-and-git-state.md) | The three project copies, their divergence, and the current git state |
| [raspi-docs/13-rest-api-reference.md](raspi-docs/13-rest-api-reference.md) | Every Flask route with request/response shapes, heater-off procedure, stopping the service safely |
| [raspi-docs/14-leaf-reader.md](raspi-docs/14-leaf-reader.md) | `leaf` 0.2.0 terminal reader: aarch64 cross-compile on the dev machine, verification, rebuild script |

## 3c. Plans and audits

Documents about work rather than about a subsystem as built: proposals, working
plans, reviews and audits. They record intent and findings at a point in time;
where one disagrees with a subsystem document above, the subsystem document
describes the code as it is.

| Document | Covers |
|---|---|
| [comms-rework-plan.md](plans-and-audits/comms-rework-plan.md) | Implemented plan that produced `rusim-line` v1 (blueprint; the wire spec is `link-serial-protocol.md`) |
| [network-master-database-plan.md](plans-and-audits/network-master-database-plan.md) | Implemented firmware/database communication plan: HTTPS RPC contract, sensor enqueue, sessions, experiment/config snapshot choices, recovery, and acceptance criteria |
| [esp-db-sync.md](plans-and-audits/esp-db-sync.md) | ESP to database round trip: the missing push path, write grants, sensor chain, token exposure |
| [migration-plan.md](plans-and-audits/migration-plan.md) | ESP pulls telemetry from the legacy Mega slave over UART1 (implemented, log-only); pH converted in the slave; enqueue deferred |
| [captive-portal-workaround.md](plans-and-audits/captive-portal-workaround.md) | Plan for headless captive portal authentication on the WT32-ETH01 |
| [lvgl-redesign.md](plans-and-audits/lvgl-redesign.md) | `display-v9` UI redesign working document: as-built layout and behaviour per state and tab, empty redesign tables |
| [lvgl-ui-ux-audit.md](plans-and-audits/lvgl-ui-ux-audit.md) | `display-v9` UI user-experience and aesthetics audit: findings by severity (run stopped by re-login/reboot, full-screen rebuilds, fake controls, wake tap, touch targets), visual findings within render-cost limits, file references |
| [migration-notes.md](plans-and-audits/migration-notes.md) | LVGL v8 to v9 migration report: changes made and the required code edits |
| [display-info-reboot.md](plans-and-audits/display-info-reboot.md) | `/info` reboot triage: heap-walk hang, backtrace decode, CPU gauge + `MEM` command, open corruption hunt |
| [security-report.md](plans-and-audits/security-report.md) | Dashboard public-deployment audit: findings ordered by severity, with verification queries |
| [documentation-review-legacy.md](plans-and-audits/documentation-review-legacy.md) | Audit of every document in `docs/` cross-checked against the repository (first pass covered `legacy/`); fixes applied and open items |
| [WT32-audit.md](plans-and-audits/WT32-audit.md) | WT32 (`network-master`) database authentication and startup latency audit: why `ready=1` can take up to ~5 min and block experiment starts, root causes, verification steps, and recommended fixes |
| [presentation-video-handover.md](plans-and-audits/presentation-video-handover.md) | Handover for the presentation film in `video-demo/hyperframes-presentasi/`: the team's decisions, sources, status and the remaining build steps |

## 4. Hardware references

These describe boards rather than this project's code.

| Document | Board |
|---|---|
| [atmega2560-mega-mini.md](atmega2560-mega-mini.md) | ATmega2560 Mega Mini: pinout, bootloader, differences from the Arduino Mega 2560 |
| [SUNTON-luna.md](SUNTON-luna.md) | ESP32-8048S050C: signal map, bring-up, factory firmware, archive map |
| [SUNTON-qwen.md](SUNTON-qwen.md) | ESP32-8048S050: memory, display, touch, LVGL and ESP-IDF recommendations |
| [wt32-eth01.md](wt32-eth01.md) | WT32-ETH01: specifications, pinout, variants, Ethernet configuration, gotchas |

## 5. Human documents

| Path | Covers |
|---|---|
| [`docs/hardware.md`](hardware.md) | PCB documentation: module pinouts, the full Mega pin map, sensors, MAX485 |
| [`docs/calibration.md`](calibration.md) | Recorded calibration values and dates, per sensor |

## 6. Where new work belongs

- Firmware change: read [platformio-environments.md](platformio-environments.md)
  for the build, the subsystem document above for the code, then update that
  subsystem document.
- Dashboard change: read [dashboard.md](dashboard.md) for the app
  and [database.md](database.md) for the schema.
  [`dashboard/src/supabase.ts`](../dashboard/src/supabase.ts) carries an
  instruction to update `database.md` on every schema change.
- Hardware change: read [docs/hardware.md](hardware.md) first and do not edit
  it. Report discrepancies to the user instead.
- Any new documentation goes in `docs/`, not elsewhere, and closes with the
  `Updated at YYYY-MM-DD-HH:MM.` footer. Tests are not subsystems and are not
  documented.
- A plan, review or audit goes in `docs/plans-and-audits/`, also with the footer,
  and is indexed in section 3c.

---
Updated at 2026-12-09-12:34.

# Graph Report - rusim-monorepo  (2026-12-08)

## Corpus Check
- 243 files · ~348,166 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 22 file(s) not represented in the graph (top: (none) 11, .lock 3, .toml 3)

## Summary
- 3231 nodes · 5819 edges · 193 communities (177 shown, 16 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 901 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ebf04d91`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_display_sensors.cpp
- Display Link Serial Protocol
- Flask Server Imports
- Dashboard Chart UI
- Hardware Reference Docs
- Legacy Pi Monitor CLI
- network-master-passthrough.py
- Display Link Stub
- authenticate
- db-check.ts
- lib.rs
- wt32-eth01_captive-recon/main.cpp
- ui_mk_button
- dev-db.ts
- main_native.cpp
- Display DB Fetch State Machine
- Dashboard Package Manifest
- Dashboard — full walkthrough
- read-legacy-slave.ts
- PWM Pin Readout Sketch
- Captive Portal Login Flow
- master.cpp
- Dashboard TypeScript Config
- 5. Checklist
- serial_worker
- millis
- render_current
- screen_data.cpp
- Migration plan: ESP pulls telemetry from the legacy Mega slave
- ATmega2560 Mega Mini — Development & Reference Documentation
- capture/capture.ts
- legacy-master-usb.ts
- Dashboard CSV Export
- Dashboard History Data
- Host Serial Buffer
- Agent Rules Document
- sim/Arduino.h
- Comms rework plan: display <-> WT32 (Modbus RTU -> raw line commands)
- DB Contract Envelope
- Dashboard Compare View
- 3. States
- run_shots
- Captive Portal Login Script
- Factory Flash Tool
- Documentation Index
- screen_setup_poll
- Display UI — LLM Documentation (`display-v9`, WT32 sensor feed)
- hyperframes-mobile/capture/capture.ts
- link_emit_db
- Database schema catalog
- analyze.ts
- Temperature Probe Sketch
- boot-loop.ts
- data.ts
- Sample Schema
- Push Row Schema
- ref_node_fs
- DB Contract Host Tests
- viaDrawer
- polling_worker
- 3. States
- DB Pass States
- CSV Download Handler
- _fetch_http_date
- ESP32-8048S050C · Board & Archive Guide
- capture.ts
- Verification toolkit (report data collection)
- Legacy Master Firmware (`legacy/master/master.cpp`)
- Host ESP Heap Shim
- Display <-> WT32 link: `rusim-line` v1
- metrics.cpp
- Endpoint details
- Display Demo Video (`video-demo/`)
- delay
- slave.cpp
- VideoDemoVideo
- WT32-ETH01 — LLM Documentation
- screen_control.cpp
- screen_home.cpp
- db-replay.ts
- LVGL v8 to v9 migration report
- runRepl
- Sensor calibration firmware
- index.md
- my_touchpad_read
- Chart
- authenticate
- network-master/main.cpp
- Network master ↔ database communication plan
- ESP32-8048S050 — LLM Generated Summary
- DbFault
- main.rs
- network-master-database-plan.md
- Legacy slave firmware (`legacy/slave/new-slave.cpp`)
- hyperframes-mobile/hyperframes.json
- fake-slave.ts
- hyperframes/capture/package.json
- compile_commands.json and gen-compile-db.sh
- Stack
- CALIBRATION NOTES
- hyperframes-mobile/capture/package.json
- Raspberry Pi `water-control-system` mirror
- 3.2.1 Redesign plan — `/home`
- dashboard-load.ts
- fidelity.ts
- status
- Legacy Master USB Tool (`scripts-hardware/legacy-master-usb.ts`)
- ui_modal_show_sev
- 1. Hardware & OS
- Legacy slave JSON table wrapper (`scripts-hardware/read-legacy-slave.ts`)
- HoldBtnCtx
- sync_pi.sh
- 2. Boot & kiosk session model
- `leaf` terminal reader on the Pi
- 10. ESP-IDF Recommendations
- 6. Common Pin Map Reference
- co2-calibrate/main.cpp
- Display LVGL 9.3.0 -> 9.6.0 port
- BeatScene
- hyperframes.json
- my_disp_flush
- compilerOptions
- 8. Auxiliary tools & scripts
- scripts
- 11. LVGL Recommendations
- 12. Arduino / PlatformIO Notes
- 14. Boot, Flashing, and Debugging
- 16. Performance and Stability Checklist
- 13. ESPHome Notes
- 15. Filesystem and Asset Storage
- 4. Display Subsystem
- 5. Touch Variants
- scripts
- Route
- log_data_to_csv
- flask_cli.py
- Display `IS_DEBUG` flag
- .new
- DbReply
- Review: RuSim dashboard demo, mobile UI
- MetBoot
- delay
- Dashboard public-deploy security report
- TouchPending
- LazyLock
- clamp
- TouchResult
- metrics.ts
- Kiosk text scale
- Review: RuSim dashboard demo
- SensPending
- screen_home.cpp
- SensResult
- Documentation review — all of `docs/`
- 5. Frontend UI — `templates/index.html`
- link_serial.cpp
- Easing
- Storylines: RuSim dashboard demo
- delay
- forceAllOff
- video-demo
- BootMark
- build-sfx.sh
- SPEC.md
- SystemMode
- 10. Security & caveats
- hyperframes-mobile/capture/build-sfx.sh
- 11. Key paths quick reference
- gen-compile-db.sh
- hyperframes-mobile/SPEC.md
- MosfetChannel
- hyperframes-presentasi/hyperframes.json
- dash-id/hyperframes.json
- phone-id/hyperframes.json
- SPEC: RuSim presentation film
- Pi sync script — `sync_pi.sh`
- 6. Master firmware — `legacy/master/master.cpp`
- scripts
- scripts
- scripts
- Captive portal login from Linux (bash)
- 3. Project overview — `water-control-system`
- 4. Authentication, end to end
- 9. Development tooling: `bun run dev-db`
- Storylines
- DbMethod
- SystemMode
- dash-id/SPEC.md
- phone-id/SPEC.md

## God Nodes (most connected - your core abstractions)
1. `millis()` - 76 edges
2. `Dashboard()` - 36 edges
3. `delay()` - 33 edges
4. `logf()` - 31 edges
5. `sens_apply_real()` - 26 edges
6. `loop()` - 25 edges
7. `2. Figures` - 25 edges
8. `dbPassTick()` - 24 edges
9. `render()` - 23 edges
10. `Chart()` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Link (`rusim-line` v1)` --references--> `authenticate()`  [INFERRED]
  docs/db-sync-experiment-ntp.md → dashboard/src/data.ts
- `4. Why the device must not send `token_hash`` --references--> `authenticate()`  [INFERRED]
  docs/plans-and-audits/esp-db-sync.md → dashboard/src/data.ts
- ``authenticate()` is unthrottled` --references--> `authenticate()`  [INFERRED]
  docs/plans-and-audits/esp-db-sync.md → dashboard/src/data.ts
- `2. High — `authenticate()` has no brute-force protection` --references--> `authenticate()`  [INFERRED]
  docs/plans-and-audits/security-report.md → dashboard/src/data.ts
- `3.1.1 `SENS` sensor values` --references--> `sens_apply_real()`  [INFERRED]
  docs/link-serial-protocol.md → firmware/display-v9/fake_data.cpp

## Import Cycles
- None detected.

## Communities (193 total, 16 thin omitted)

### Community 0 - "test_display_sensors.cpp"
Cohesion: 0.09
Nodes (51): 6. Bell / NULL semantics, 2.4 Real vs fake labelling, 3.2.1.3 State and data model changes needed, 2.2 Display reboot reports "stopped", 3.1 Bell and "invalid" counter are always red, clear_bottle(), fake_any_null(), fake_clamp() (+43 more)

### Community 1 - "Display Link Serial Protocol"
Cohesion: 0.11
Nodes (24): fake_override_age_ms(), link_serial_db_state(), link_serial_debug_print(), link_serial_get_db_ack_age_ms(), link_serial_get_db_active_dur(), link_serial_get_db_active_exp(), link_serial_get_db_active_src(), link_serial_get_db_bottles() (+16 more)

### Community 2 - "Flask Server Imports"
Cohesion: 0.10
Nodes (18): download_info(), export_data(), get_clock_payload(), get_drives(), get_interface_ip(), get_ip(), get_lan_ip(), get_timezones() (+10 more)

### Community 3 - "Dashboard Chart UI"
Cohesion: 0.08
Nodes (34): ArrowIcon(), BrandHooks, ChartInteraction, CompareActivePoint, CompareIcon(), CompareSeries, Dashboard(), DashboardView (+26 more)

### Community 4 - "Hardware Reference Docs"
Cohesion: 0.05
Nodes (39): 1. Motor Driver Module, 2. WT32-ETH01, 3. ESP32-8048S050, 4.4 DS18B20 (temperature), 4. ATmega2560 Mega Mini, 5.1 HX710B (pressure), 5.2 TGS2611 (CH4), 5.3 MH-Z19C (CO2) (+31 more)

### Community 5 - "Legacy Pi Monitor CLI"
Cohesion: 0.07
Nodes (45): 1. Usage, 2. The two sources, 3. Output, 4. How `--raw` works, 5. Side effects, 6. Failure handling, 7. Limits, 8. Related documents (+37 more)

### Community 6 - "network-master-passthrough.py"
Cohesion: 0.09
Nodes (15): _after_upload(), _arm_tunnel(), _before_upload(), _cleanup_after_failed_upload(), _close_tunnel(), _configure_tty(), _configured_port(), _display_ports() (+7 more)

### Community 7 - "Display Link Stub"
Cohesion: 0.05
Nodes (6): SimSerial, link_serial_get_sens(), link_serial_init(), link_serial_poll(), link_serial_set_exp_state(), main()

### Community 8 - "authenticate"
Cohesion: 0.11
Nodes (24): dependencies, react@19.1.1, react-dom@19.1.1, App(), BrandMark(), BrandStage(), AuthState, readStoredSession() (+16 more)

### Community 9 - "db-check.ts"
Cohesion: 0.14
Nodes (7): Block, { flags }, outDir, REPO, sql, stamp, vars

### Community 10 - "lib.rs"
Cohesion: 0.04
Nodes (50): ACCENT_SOFT, BASE_SCALE, BEZEL, BOTTLE, CLOSE, CONTROL, CROSSFADE, DIM (+42 more)

### Community 11 - "wt32-eth01_captive-recon/main.cpp"
Cohesion: 0.08
Nodes (33): 1. Environment, 2. What it does, 3. Memory behaviour, 4. Capturing the output, 5. Serial credential entry, 6. Limits, 7. Related documents, WT32-ETH01 Captive Portal Recon (`firmware/wt32-eth01_captive-recon`) (+25 more)

### Community 12 - "ui_mk_button"
Cohesion: 0.15
Nodes (17): 3.4.1.1 Removed content, 3.4.1.2 Layout (content coordinates, panel 800x436), 3.4.1.3 Tile contents, 3.4.1.4 Behaviour kept, 3.4.1 Redesign plan — `/data/X` cluster, 3.4 Route `/data/X` — cluster, 3.8.1.1 Removed content, 3.8.1.2 Layout (bar is 800×44, coordinates are bar-relative) (+9 more)

### Community 13 - "dev-db.ts"
Cohesion: 0.10
Nodes (26): DEFAULTS, DELETE_EXPERIMENT, ENV_PATH, FieldRule, FIELDS, FlagMap, INSERT_READINGS, kebabCase() (+18 more)

### Community 14 - "main_native.cpp"
Cohesion: 0.16
Nodes (6): DispBufDeleter, lvgl_tick_get(), fmt_age(), set_tile(), style_tab(), ui_update_nav()

### Community 15 - "Display DB Fetch State Machine"
Cohesion: 0.11
Nodes (40): Auth used, Build, DB experiment sync + NTP (change record), Link (`rusim-line` v1), Master (`firmware/network-master/main.cpp`), 6.1 Database path (configuration, runs and uploads), 6.2 Metrics build (`network-master-metrics`), 6. Memory and limits (+32 more)

### Community 16 - "Dashboard Package Manifest"
Cohesion: 0.05
Nodes (40): @supabase/supabase-js@2.57.4, devDependencies, netlify-cli@23.8.0, @types/bun@1.3.3, @types/react@19.1.13, @types/react-dom@19.1.9, typescript@5.9.2, vite@7.1.7 (+32 more)

### Community 17 - "Dashboard — full walkthrough"
Cohesion: 0.08
Nodes (31): createChartPoints(), getMetricValue(), getParameterValue(), ReadingWithStatus, summarizeParameter(), Metadata, 10.1 Security headers, 10.2 The legacy `public` schema (+23 more)

### Community 18 - "read-legacy-slave.ts"
Cohesion: 0.12
Nodes (21): ALIGN, Bottle, configurePort(), createLineGate(), Device, formatCell(), formatInt(), formatNumber() (+13 more)

### Community 19 - "PWM Pin Readout Sketch"
Cohesion: 0.16
Nodes (21): millis(), Channel, haveReading, haveRise, level, periodUs, pin, readHighUs (+13 more)

### Community 20 - "Captive Portal Login Flow"
Cohesion: 0.11
Nodes (32): The Backlog, 2. The steps, 3. Helper functions and their firmware counterparts, network-master: bounded buffers, 5. Portal login (`doLogin()`), 7.1 `Serial` becomes the link, 7.2 Link plumbing, 7.3 State machine (semantics kept, shape changed) (+24 more)

### Community 21 - "master.cpp"
Cohesion: 0.11
Nodes (38): 10. Known Gaps, 1. Overview, 2. Pin Assignment, 3. Boot Defaults, 4.1 Trip thresholds, 4.2 Asymmetric Fast-Trip / Leaky-Bucket Recovery Debouncing, 4.3 Dual Magnetic Float Switches (`D8` High / `D9` Low), 4.4 Optional Pump Leak Detection Probe (`A8`) (+30 more)

### Community 22 - "Dashboard TypeScript Config"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, allowJs, jsx, lib, module, moduleDetection, moduleResolution (+12 more)

### Community 23 - "5. Checklist"
Cohesion: 0.07
Nodes (29): 1. What Are We Doing?, 2.1 Hardware Platform: WT32-ETH01, 2.2 Software Architecture, 2.3 Key Challenges, 2.4 What the Unpad Portal Actually Does (measured 2026-10-02), 2.5 Browser capture findings (`pintas.unpad.ac.id_Archive...har`, 2026-10-02), 2. How Can We Do It?, 3. Relevant Document Links, Datasheets, and Repositories (+21 more)

### Community 24 - "serial_worker"
Cohesion: 0.15
Nodes (16): 4. Backend — `web_control.py`, Background workers, `POST /control` Actions, Raw line buffer, REST routes, `serial_worker` (daemon thread), Architecture at a glance, Current runtime state (2026-10-20 re-inspection) (+8 more)

### Community 25 - "millis"
Cohesion: 0.14
Nodes (24): millis(), link_emit_hello(), link_emit_loginreq(), link_emit_net(), link_emit_truth(), link_heartbeat_tick(), link_log_dump(), log_eth_event() (+16 more)

### Community 26 - "render_current"
Cohesion: 0.11
Nodes (34): 1.1 Router (`ui_shell.cpp`, `s_route`), 3.5 Route `/data/X/bottle_Y` — chamber detail, fake_sensor_text(), fake_sensor_value_text(), mk_equipment(), mk_stepper_row(), screen_control_show(), bottle_refresh() (+26 more)

### Community 27 - "screen_data.cpp"
Cohesion: 0.40
Nodes (5): Page, P_BOTTLE, P_CLUSTER, P_NONE, P_PICKER

### Community 28 - "Migration plan: ESP pulls telemetry from the legacy Mega slave"
Cohesion: 0.27
Nodes (12): link_serial_passthrough_active(), link_serial_passthrough_set(), loop(), met_tick(), handle_line(), parse_onoff(), print_help(), print_mem() (+4 more)

### Community 29 - "ATmega2560 Mega Mini — Development & Reference Documentation"
Cohesion: 0.08
Nodes (23): Analog Inputs (A0–A15), ATmega2560 Mega Mini — Development & Reference Documentation, Bootloader, Bootloader Behavior, Bypassing the Bootloader (ICSP), Common Use Cases, Communication Interfaces, Custom Board Definition (Optional) (+15 more)

### Community 30 - "capture/capture.ts"
Cohesion: 0.09
Nodes (24): begin(), ch4Points, chartHeads, CLIPS, csvLines, csvName, DATA, FRAMES (+16 more)

### Community 31 - "legacy-master-usb.ts"
Cohesion: 0.13
Nodes (20): Bottle, BOTTLE_ALIGN, BOTTLE_HEADERS, BOTTLE_WIDTHS, clock(), Device, formatCell(), formatInt() (+12 more)

### Community 32 - "Dashboard CSV Export"
Cohesion: 0.22
Nodes (6): fakeFetch(), parsed, requests, RESERVED, table, value()

### Community 33 - "Dashboard History Data"
Cohesion: 0.13
Nodes (22): ChevronIcon(), csvDisabledReason(), downloadExperimentCsv(), ExperimentHistoryView(), csvFileName(), downloadCsv(), ParameterStats, ChamberSummary (+14 more)

### Community 34 - "Host Serial Buffer"
Cohesion: 0.15
Nodes (3): HostSerial, rx_, tx_

### Community 35 - "Agent Rules Document"
Cohesion: 0.14
Nodes (13): Context Management, Dashboard, Description, Documentation, Documentation Format, Firmware, General, General Requirements (+5 more)

### Community 36 - "sim/Arduino.h"
Cohesion: 0.15
Nodes (3): What is shared vs stubbed, random(), randomSeed()

### Community 37 - "Comms rework plan: display <-> WT32 (Modbus RTU -> raw line commands)"
Cohesion: 0.09
Nodes (21): 10. Failure modes summary, 11. Follow-on: RS485 (later phase, separate firmware work), 12. Documentation updates to make when implementing, 1. Scope, 2. Current state (what is being replaced), 3. Target physical layer, 4.1 Line rules (normative), 4.2 Command set (+13 more)

### Community 38 - "DB Contract Envelope"
Cohesion: 0.21
Nodes (16): bottleInRange(), civilFromDays(), daysFromCivil(), findField(), formatPushEnvelope(), formatUtcTimestamp(), formatValue(), nextObject() (+8 more)

### Community 39 - "Dashboard Compare View"
Cohesion: 0.10
Nodes (29): displayChamberNumber(), FIRST_INTERNAL_CHAMBER_ID, internalChamberIds(), splitBottlesByPresence(), COLUMNS, formatCell(), headerRow(), toCsv() (+21 more)

### Community 40 - "3. States"
Cohesion: 0.09
Nodes (36): EXPERIMENT_WINDOW_MS, ExperimentRead, ExperimentSummary, fetchDevice(), fetchExperimentBounds(), edge(), fetchExperimentIds(), fetchExperimentList() (+28 more)

### Community 41 - "run_shots"
Cohesion: 0.13
Nodes (26): Decoded backtrace, 3.12 Bell and invalid-field list, 3.8.1.4 Functions in `ui_shell.cpp` / `ui_shell.h`, 3.4 Back button on a node page goes to Home, on_back_cluster(), on_back_picker(), on_pick_bottle(), on_pick_cluster() (+18 more)

### Community 42 - "Captive Portal Login Script"
Cohesion: 0.24
Nodes (19): attempt_login(), curl_rc_meaning(), do_curl(), extract_window_location(), form_action(), log(), log_lines(), log_network() (+11 more)

### Community 43 - "Factory Flash Tool"
Cohesion: 0.14
Nodes (21): 1. What it flashes, 2. Running it, 3. Port selection, 4. Flashing and retry, 5. Requirements, 6. Local assets, 7. Known gaps, 8. Related documents (+13 more)

### Community 45 - "Documentation Index"
Cohesion: 0.17
Nodes (12): 1. Repository layout, 2. Firmware, 3. Dashboard, 3a. Legacy / Raspberry Pi, 3b. Raspberry Pi system documentation (`raspi-docs/`), 3c. Plans and audits, 4. Hardware references, 5. Human documents (+4 more)

### Community 46 - "screen_setup_poll"
Cohesion: 0.16
Nodes (16): 11. Setup route, 4. Screen tree / state machine (as built), 3.1 Route `/setup`, link_serial_take_login_request(), link_serial_take_result(), on_debug_bypass(), open_setup(), paint_address() (+8 more)

### Community 47 - "Display UI — LLM Documentation (`display-v9`, WT32 sensor feed)"
Cohesion: 0.09
Nodes (27): 12. WT32 login page QR, 13. Light theme and the /setup QR, 14. Debug flag `IS_DEBUG`, 15.1 Render cost, 15.2 Grid, 15.3 Colour and text, 15.4 Refresh and input, 15. Layout, colour and refresh rules (+19 more)

### Community 48 - "hyperframes-mobile/capture/capture.ts"
Cohesion: 0.08
Nodes (22): ch4, ch4Points, chartHeads, chartR, CLIPS, csvLines, csvName, DATA (+14 more)

### Community 49 - "link_emit_db"
Cohesion: 0.19
Nodes (13): 1. Symptom and Display Gate, 2. Startup Path (Boot to `ready=1`), 3.1 30-second cooldown on every startup failure, 3.2 Late, blocking NTP sync that resets SNTP on every retry, 3.3 Five all-or-nothing cold-TLS HTTPS calls before `ready=1`, 3.5 Potential socket-timeout stall on chunked responses, 3. Root Causes, 4. Verification on Hardware (+5 more)

### Community 50 - "Database schema catalog"
Cohesion: 0.10
Nodes (20): Access control, Chamber numbering, Database schema catalog, Development tooling, `device_data`: active application schema, `device_data.device_config`, `device_data.devices`, `device_data.experiments` (+12 more)

### Community 51 - "analyze.ts"
Cohesion: 0.11
Nodes (19): csv(), { flags, positional }, json, LIMIT, linkIn, md, met, metas (+11 more)

### Community 52 - "Temperature Probe Sketch"
Cohesion: 0.23
Nodes (18): CompareView(), updateRow(), addSelection(), canAddSelection(), COMPARE_SERIES_COLORS, CompareSelection, compareSeriesColor(), compareSeriesLabel() (+10 more)

### Community 53 - "boot-loop.ts"
Cohesion: 0.08
Nodes (20): board, { flags }, header, md, method, onLine(), open(), outDir (+12 more)

### Community 54 - "data.ts"
Cohesion: 0.25
Nodes (7): Data: 5 points per sensor, Formulas, How the two simulated points are made, Limits, Methane calibration report generator, Output files, Run

### Community 55 - "Sample Schema"
Cohesion: 0.20
Nodes (10): BottleSample, bottleId, ch4, co2, nullMask, ph, pressure, tempC (+2 more)

### Community 56 - "Push Row Schema"
Cohesion: 0.20
Nodes (10): PushRow, bottleId, ch4, co2, experimentId, nullMask, ph, pressure (+2 more)

### Community 57 - "ref_node_fs"
Cohesion: 0.18
Nodes (7): configurePort(), Device, LinePort, listPorts(), openLinePort(), finish(), resolvePort()

### Community 58 - "DB Contract Host Tests"
Cohesion: 0.30
Nodes (10): contains(), main(), row(), test_ack_and_errors(), test_array_iteration(), test_bottle_range(), test_envelope(), test_field_parsing() (+2 more)

### Community 59 - "viaDrawer"
Cohesion: 0.22
Nodes (13): begin(), freeze(), log(), navItem(), rectOf(), rects(), scrollTo(), scrollY() (+5 more)

### Community 60 - "polling_worker"
Cohesion: 0.17
Nodes (10): Global state, `polling_worker` (daemon thread), control_api(), desired_state_commands(), polling_worker(), state_mismatch_commands(), stir_command(), threshold_command() (+2 more)

### Community 61 - "3. States"
Cohesion: 0.06
Nodes (36): 2.1 Styling, 2.2 Navigation, 2.3 Data refresh, 2.5 Write commands, 2.6 LVGL configuration, 2.7 Shared hold-to-confirm round button, 2. Cross-cutting, 3.10 Overheat warning, 41 °C (+28 more)

### Community 62 - "DB Pass States"
Cohesion: 0.22
Nodes (9): DbPass, DB_PASS_AUTH, DB_PASS_CONFIG, DB_PASS_DEVICES, DB_PASS_EXPERIMENTS, DB_PASS_IDLE, DB_PASS_LATEST, DB_PASS_PUSH (+1 more)

### Community 64 - "_fetch_http_date"
Cohesion: 0.20
Nodes (8): `clock_sync_worker` (daemon thread), clock_sync_worker(), _extract_portal_redirect_url(), _fetch_http_date(), _get_default_gateway_ip(), _NoRedirectHandler, _parse_http_date_header(), sync_clock_from_lan_http()

### Community 65 - "ESP32-8048S050C · Board & Archive Guide"
Cohesion: 0.10
Nodes (20): 1. Prepare the toolchain, 2. Open the simplest display example, 3. Build and upload, 4. Add capacitive touch, Archive map and reference documents, Board at a glance, Board-specific cautions from the archive, Bring-up checkpoints (+12 more)

### Community 66 - "capture.ts"
Cohesion: 0.14
Nodes (16): baud, { flags }, label, meta, onLine(), open(), outDir, port (+8 more)

### Community 67 - "Verification toolkit (report data collection)"
Cohesion: 0.10
Nodes (20): 1. Overview, 2. Metrics builds, 3.1 Display, 3.2 WT32, 3. `MET` line reference, 4. Commands, 5. Host tools, 6.1 Display (checklist §3) (+12 more)

### Community 68 - "Legacy Master Firmware (`legacy/master/master.cpp`)"
Cohesion: 0.11
Nodes (30): BottleChart(), Chart(), onKeyDown(), setFromPointer(), chartAreaPath(), chartGeometry(), chartPath(), CompareChart() (+22 more)

### Community 70 - "Display <-> WT32 link: `rusim-line` v1"
Cohesion: 0.11
Nodes (19): 10. Bench checks, 1. Physical layer, 2. Line rules (normative), 3.1.1 `SENS` sensor values, 3.1 Display <- WT32, 3.2.1 `DB` configuration fields, 3.2 WT32 <- display, 3.3 Gone from the Modbus design (+11 more)

### Community 71 - "metrics.cpp"
Cohesion: 0.11
Nodes (28): 16. Verification metrics build (`display-v9-metrics`), handle_sens(), setup(), BootMark, ms, stage, finish_touch(), gap_track() (+20 more)

### Community 72 - "Endpoint details"
Cohesion: 0.11
Nodes (19): 10. `GET|POST /m/<filename>`, 11. `POST /set_mode`, 12. `POST /command`, 13. `GET /files`, 14. `GET /read_log`, 15. `GET /get_drives`, 16. `POST /export`, 17. `GET /get_ip` (+11 more)

### Community 73 - "Display Demo Video (`video-demo/`)"
Cohesion: 0.22
Nodes (9): Build, Commands, Display Demo Video (`video-demo/`), How the video works, Layout, Limitations, Refreshing the snapshots, Sound (+1 more)

### Community 75 - "delay"
Cohesion: 0.13
Nodes (28): Box, boxOnto(), BrandPhase, camera(), CameraFrame, cameraShift(), centreOf(), css() (+20 more)

### Community 76 - "slave.cpp"
Cohesion: 0.09
Nodes (30): 4.1 pH, 4.4 Pressure (HX711 / HX710B), 5.1 Request, 5.2 Response, 5.3 Which port gets the reply, 5.4 USB stream, 5. Serial protocol, 1. How to read the diagrams (+22 more)

### Community 77 - "VideoDemoVideo"
Cohesion: 0.11
Nodes (6): Touch, VideoDemoVideo, .BACKGROUND_COLOR, .FPS, .HEIGHT, .WIDTH

### Community 78 - "WT32-ETH01 — LLM Documentation"
Cohesion: 0.11
Nodes (17): 1. Overview, 2. Key Specifications, 3.1 Debug / Programming Header (6 pins), 3.2 Main IO Header (2×10 pins), 3.3 Critical Pin Warnings, 3. Pinout (WT32‑ETH01 & WT32‑ETH02), 4. Product Variants, 5. Power Supply (+9 more)

### Community 79 - "screen_control.cpp"
Cohesion: 0.10
Nodes (31): 10. WT32 link (`rusim-line` v1, production), 2.1 Re-login stops the running experiment, 2.3 Full-screen rebuild on every frame, 2.4 Experiment number keeps resetting on `/control`, 2.5 Setpoint and stirrer controls do nothing, 2.6 Wake tap is delivered as a press, 2. High, fake_override_active() (+23 more)

### Community 80 - "screen_home.cpp"
Cohesion: 0.08
Nodes (23): 1. Latar belakang (0:00–0:45), 2. Tujuan dan fungsi (0:53–1:28), 3. Penjelasan singkat (1:28–2:13), 4. Implementasi sistem (2:13–3:43), 5a. Demonstrasi: display (3:43–6:39,5), 5b. Demonstrasi: dashboard desktop (6:39,5–8:41,5), 5c. Demonstrasi: dashboard di ponsel (8:41,5–9:01,9), Cara membaca (+15 more)

### Community 81 - "db-replay.ts"
Cohesion: 0.13
Nodes (15): bottles, call(), exp, { flags }, iso(), lat, latencyN, md (+7 more)

### Community 82 - "LVGL v8 to v9 migration report"
Cohesion: 0.11
Nodes (18): 1. Summary, 3.10 Debug UI in normal builds, 3.11 `LOGINREQ` routes away without explanation, 3.12 No connection status in the status bar, 3.2 Home progress uses the wrong duration, 3.3 Starting from `/home` skips the warnings, 3.5 Small touch targets, 3.6 Steppers have no repeat (+10 more)

### Community 83 - "runRepl"
Cohesion: 0.25
Nodes (7): configurePort(), createLineGate(), printReplHelp(), processChunk(), runRepl(), shutdown(), startWarmup()

### Community 84 - "Sensor calibration firmware"
Cohesion: 0.12
Nodes (19): 1. Common structure, 2. `co2-calibrate`, 3. `pressure-calibrate`, 4. `methane-calibrate`, 5. `temp-probe`, 7. Related documents, Correctness limits, Field correction (+11 more)

### Community 85 - "index.md"
Cohesion: 0.12
Nodes (4): 11. Key paths quick reference, Documentation destination, gen-compile-db.sh script, install-leaf.sh script

### Community 86 - "my_touchpad_read"
Cohesion: 0.05
Nodes (26): 2. Hardware / platform notes, Current state of the code, Experiments and results, How to monitor memory from here, /info Reboot: Heap-Walk Hang on `display-v9`, Next step (open), Symptom, 1. Select and pin an LVGL v9 package (+18 more)

### Community 87 - "Chart"
Cohesion: 0.10
Nodes (21): display-v9: DB fields from the `DB` line, Memory-safety hardening (`display-v9`, `network-master`), Verification, 1. Environment, 2.1 Display link (UART0), 2.2 Mega slave link (UART1), 2.3 Mega slave poll behaviour, 2. Wiring (+13 more)

### Community 88 - "authenticate"
Cohesion: 0.10
Nodes (19): 1. Current state, 2. The database forbids writes, 3. Nothing reads the sensors, 4. Why the device must not send `token_hash`, 5. Credential exposure on the WT32, 7. Correctness rules for the push (decided), 8. Build plan, 9. Related documents (+11 more)

### Community 89 - "network-master/main.cpp"
Cohesion: 0.08
Nodes (34): 11. The writer, Source references, arg_lookup(), BottleReading, copyFormArg(), dbApplyRunState(), DbExperiment, durationH (+26 more)

### Community 90 - "Network master ↔ database communication plan"
Cohesion: 0.12
Nodes (16): 1. Recommendation and evidence, 2. Confirmed gaps to address, 3.1 Authenticate, 3.2 Pull device and experiment information, 3.3 Upload one collected round, 3.4 Failure handling, 3. HTTP contract to implement, 4. Confirmed decisions (+8 more)

### Community 91 - "ESP32-8048S050 — LLM Generated Summary"
Cohesion: 0.14
Nodes (13): 17. Troubleshooting Matrix, 18. Recommended Development Flow, 19. Summary, 1. What the ESP32-8048S050 Is, 20. Sources and References, 2. Core Hardware Specification, 3. Memory Architecture, 7. GPIOs to Treat Carefully (+5 more)

### Community 92 - "DbFault"
Cohesion: 0.25
Nodes (8): DbFault, DB_FAULT_AUTH, DB_FAULT_CLOCK, DB_FAULT_IDENTITY, DB_FAULT_NET, DB_FAULT_NONE, DB_FAULT_PAYLOAD, DB_FAULT_SCHEMA

### Community 94 - "network-master-database-plan.md"
Cohesion: 0.15
Nodes (3): Display <-> WT32 link (`display-wt32-link`) — replaced, 3D Models, PCB

### Community 95 - "Legacy slave firmware (`legacy/slave/new-slave.cpp`)"
Cohesion: 0.22
Nodes (7): 1. Files, 2. Run it, 3. How it works, 4. Stable windows and their averages, 5. What the current log shows, 6. Limits, Pressure calibration plot

### Community 96 - "hyperframes-mobile/hyperframes.json"
Cohesion: 0.20
Nodes (9): authoringSkill, media, autoProxy, paths, assets, blocks, components, registry (+1 more)

### Community 97 - "fake-slave.ts"
Cohesion: 0.12
Nodes (16): Bottle, build(), expectedPath, { flags }, HEADER, MIXED, outDir, port (+8 more)

### Community 98 - "hyperframes/capture/package.json"
Cohesion: 0.25
Nodes (8): dependencies, playwright-core@1.65.1, playwright-core, name, private, scripts, capture, type

### Community 99 - "compile_commands.json and gen-compile-db.sh"
Cohesion: 0.29
Nodes (6): 1. What the file is, 2. Why one PlatformIO command does not produce it, 3. The generator script, 4. What the database fixes, and what it does not, 5. Git status, compile_commands.json and gen-compile-db.sh

### Community 100 - "Stack"
Cohesion: 0.18
Nodes (11): 1. Dashboard, 1. [Documentation and notes](docs/), 2. Database, 2. [MCU code](firmware/), 3. Firmware, 3. [Website](dashboard/), 4. Hardware, In-Vitro Rumen Simulation (+3 more)

### Community 101 - "CALIBRATION NOTES"
Cohesion: 0.20
Nodes (10): 1. Temperature sensor, 2. CO2 sensor - READ UPDATE, 3. Pressure sensor, 4. pH sensor, 5. CH4 sensor, CALIBRATION NOTES, UPDATE 08/09/2026, UPDATE 09/09/2026 (+2 more)

### Community 102 - "hyperframes-mobile/capture/package.json"
Cohesion: 0.25
Nodes (8): dependencies, playwright-core@1.65.1, playwright-core, name, private, scripts, capture, type

### Community 103 - "Raspberry Pi `water-control-system` mirror"
Cohesion: 0.29
Nodes (7): Checksums, Layout, Raspberry Pi `water-control-system` mirror, Refreshing the mirror, Related documents, Relationship to the deleted `main_ui.html`, What is not included

### Community 104 - "3.2.1 Redesign plan — `/home`"
Cohesion: 0.22
Nodes (9): 12. Copies & git state, Current state, Divergence between copies (historical), Firmware (water-level handling), Initial commit, Local documentation origin, UI, `web_control.py` (+1 more)

### Community 105 - "dashboard-load.ts"
Cohesion: 0.09
Nodes (25): table(), durationMs, exp, { flags }, get(), kinds, md, outDir (+17 more)

### Community 106 - "fidelity.ts"
Cohesion: 0.12
Nodes (10): Cmp, detail, Exp, expected, FIELDS, { flags }, md, outDir (+2 more)

### Community 107 - "status"
Cohesion: 0.29
Nodes (6): 1. Usage, 2. Controls (`POST /control`), 3. Server (`POST` + `GET`), Legacy Flask CLI (`legacy/pi/water-control-system/flask_cli.py`), 8. `POST /download/info`, status()

### Community 108 - "Legacy Master USB Tool (`scripts-hardware/legacy-master-usb.ts`)"
Cohesion: 0.29
Nodes (7): 1. Purpose, 2. Wire protocol, 3. How it opens the port, 4. REPL behaviour, 5. Usage, 6. Limits, Legacy Master USB Tool (`scripts-hardware/legacy-master-usb.ts`)

### Community 109 - "ui_modal_show_sev"
Cohesion: 0.17
Nodes (16): 1.2 Persistent shell, 1.3 Non-route states, 1. Inventory, 3.11 Overheat breaker trip, 45 °C, 3.9 Blocking modal primitive, 4. Low, on_modal_ack(), sev_color() (+8 more)

### Community 110 - "1. Hardware & OS"
Cohesion: 0.33
Nodes (6): 1. Hardware & OS, Board, Misc installed utilities, OS, Toolchain & versions, User account

### Community 111 - "Legacy slave JSON table wrapper (`scripts-hardware/read-legacy-slave.ts`)"
Cohesion: 0.11
Nodes (16): 1. Usage, 2. Startup settling, 3. Output, 4. How it reads the port, 5. Limits, 6. Related documents, Keep-alive, Legacy slave JSON table wrapper (`scripts-hardware/read-legacy-slave.ts`) (+8 more)

### Community 112 - "HoldBtnCtx"
Cohesion: 0.12
Nodes (18): hold_commit(), hold_tick(), HoldBtnCtx, btn, completed, halo, label, onCommit (+10 more)

### Community 113 - "sync_pi.sh"
Cohesion: 0.51
Nodes (10): deploy_local(), ensure_arduino_toolchain(), find_arduino_port(), flash_master(), flash_pm2_cleanup(), master_flash_hash(), say(), sync_pi.sh script (+2 more)

### Community 114 - "2. Boot & kiosk session model"
Cohesion: 0.33
Nodes (6): 2. Boot & kiosk session model, Boot sequence, Chromium kiosk, Notes / caveats, openbox autostart (`~/.config/openbox/autostart`), PM2 service (`/etc/systemd/system/pm2-invitro.service`)

### Community 115 - "`leaf` terminal reader on the Pi"
Cohesion: 0.33
Nodes (6): How the cross-compile works, `leaf` terminal reader on the Pi, Rebuilding and removing, Running it, Verification, Why it is not compiled on the Pi

### Community 116 - "10. ESP-IDF Recommendations"
Cohesion: 0.33
Nodes (6): 10. ESP-IDF Recommendations, ESP-IDF components you may use, Important menuconfig areas, Recommended minimum version, Target setup, Typical required features

### Community 117 - "6. Common Pin Map Reference"
Cohesion: 0.33
Nodes (6): 6.1 RGB display control pins, 6.2 RGB data pins, common capacitive variant, 6.3 GT911 capacitive touch pins, 6.4 Other common board pins, 6.5 Known documentation trap, 6. Common Pin Map Reference

### Community 118 - "co2-calibrate/main.cpp"
Cohesion: 0.18
Nodes (11): 1. What the program does, 2. Build environment, 3. Pin map, 4.2 Methane (TGS2611), 4.3 CO2 (MH-Z19C, PWM), 4.5 Temperature (DS18B20), 4. Per-sensor processing, 6. Responsiveness (+3 more)

### Community 119 - "Display LVGL 9.3.0 -> 9.6.0 port"
Cohesion: 0.40
Nodes (4): Code (9.6-clean, proven with `-DLV_DISABLE_API_MAPPING`), Config (`lv_conf.h` + `sim/lv_conf.h`), Deliberately not changed, Display LVGL 9.3.0 -> 9.6.0 port

### Community 120 - "BeatScene"
Cohesion: 0.13
Nodes (12): Beat, BEATS_EN, BeatScene, Gesture, Hold, None, Tap, Kind (+4 more)

### Community 121 - "hyperframes.json"
Cohesion: 0.20
Nodes (9): authoringSkill, media, autoProxy, paths, assets, blocks, components, registry (+1 more)

### Community 122 - "my_disp_flush"
Cohesion: 0.40
Nodes (3): display-v9: RAII ownership, my_disp_flush(), met_flush()

### Community 123 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, allowImportingTsExtensions, lib, module, moduleDetection, moduleResolution, noEmit, skipLibCheck (+6 more)

### Community 124 - "8. Auxiliary tools & scripts"
Cohesion: 0.50
Nodes (4): 8. Auxiliary tools & scripts, `bin/`, In home (`/home/invitro`), Misc

### Community 125 - "scripts"
Cohesion: 0.22
Nodes (8): name, private, scripts, check, dev, publish, render, type

### Community 126 - "11. LVGL Recommendations"
Cohesion: 0.50
Nodes (4): 11. LVGL Recommendations, Important LVGL settings, LVGL performance tips, Recommended LVGL version

### Community 127 - "12. Arduino / PlatformIO Notes"
Cohesion: 0.50
Nodes (4): 12. Arduino / PlatformIO Notes, Arduino IDE typical board settings, PlatformIO example concepts, Useful Arduino/PlatformIO libraries

### Community 128 - "14. Boot, Flashing, and Debugging"
Cohesion: 0.50
Nodes (4): 14. Boot, Flashing, and Debugging, Boot button, Native USB conflict, UART console

### Community 129 - "16. Performance and Stability Checklist"
Cohesion: 0.50
Nodes (4): 16. Performance and Stability Checklist, Display checklist, LVGL checklist, Touch checklist

### Community 130 - "13. ESPHome Notes"
Cohesion: 0.67
Nodes (3): 13. ESPHome Notes, ESPHome cautions, Relevant ESPHome components

### Community 131 - "15. Filesystem and Asset Storage"
Cohesion: 0.67
Nodes (3): 15. Filesystem and Asset Storage, Asset recommendations, Practical partition advice

### Community 132 - "4. Display Subsystem"
Cohesion: 0.67
Nodes (3): 4. Display Subsystem, Display interface, Typical timing parameters

### Community 133 - "5. Touch Variants"
Cohesion: 0.67
Nodes (3): 5. Touch Variants, Capacitive touch, GT911-class, Resistive touch, XPT2046-class

### Community 134 - "scripts"
Cohesion: 0.22
Nodes (8): name, private, scripts, check, dev, publish, render, type

### Community 135 - "Route"
Cohesion: 0.25
Nodes (8): Route, R_BOTTLE, R_CLUSTER, R_CONTROL, R_HOME, R_INFO, R_PICKER, R_SETUP

### Community 136 - "log_data_to_csv"
Cohesion: 0.17
Nodes (13): 7. Data & logging, CSV format (current schema), Existing logs, Older schema (2025-12-12.csv), Storage, USB export, 7. `POST /toggle_logging`, fmt_val() (+5 more)

### Community 137 - "flask_cli.py"
Cohesion: 0.06
Nodes (21): main(), run(), braced(), declarations(), MethaneCalibrationRegression, native_source(), get_json(), main() (+13 more)

### Community 138 - "Display `IS_DEBUG` flag"
Cohesion: 0.33
Nodes (5): Current effects, Definition, Disabling it, Display `IS_DEBUG` flag, Rules for new uses

### Community 139 - ".new"
Cohesion: 0.23
Nodes (8): camera_axis(), camera_for(), Cue, cues(), kf(), pan_for(), spot_for(), touch_times()

### Community 140 - "DbReply"
Cohesion: 0.15
Nodes (12): 9. Network & services, Enabled services (selected), Listening ports, Network Architecture (LAN Primary), Security note (see §10), 13. Flask REST API reference — `web_control.py`, Source-level notes, Stopping the Flask app does not stop the heater (+4 more)

### Community 141 - "Review: RuSim dashboard demo, mobile UI"
Cohesion: 0.22
Nodes (8): Creative calls, Facts to keep in mind, Measured, and only looked at, Recapture with the new UI (2026-11-28), Review: RuSim dashboard demo, mobile UI, Warnings kept on purpose, Weakest shots, and what I would change, What the person asked for (2026-11-26)

### Community 142 - "MetBoot"
Cohesion: 0.15
Nodes (13): MetBoot, MB_ACK_FIRST, MB_AUTH, MB_COUNT, MB_ENQ_FIRST, MB_ETH_LINK, MB_ETH_START, MB_GOT_IP (+5 more)

### Community 143 - "delay"
Cohesion: 0.16
Nodes (18): setup(), delay(), pinMode(), loop(), rampUp(), setup(), stopMotor(), setup() (+10 more)

### Community 144 - "Dashboard public-deploy security report"
Cohesion: 0.17
Nodes (11): 1. Blocker — legacy `public` schema is public-read (live, confirmed), 2. High — `authenticate()` has no brute-force protection, 3. High — Netlify bundle + env handling, 4. Medium — session hygiene and PII, 5. Low — functional / ops, Already fixed / verified good (keep these), Dashboard public-deploy security report, Findings (ordered by severity) (+3 more)

### Community 145 - "TouchPending"
Cohesion: 0.17
Nodes (12): TouchPending, armed, down, from, inv, invUs, renderSeen, renderStartUs (+4 more)

### Community 149 - "TouchResult"
Cohesion: 0.17
Nodes (12): TouchResult, down, from, invUs, latUs, nf, renderUs, stuck (+4 more)

### Community 151 - "metrics.ts"
Cohesion: 0.18
Nodes (15): 6. `ph-calibrate`, Correctness limits, Linear conversion (temporary), Sampling, Sampling and output, Wiring, analogRead(), loop() (+7 more)

### Community 152 - "Kiosk text scale"
Cohesion: 0.40
Nodes (5): 2026-10-20 change, Deploying a change to the kiosk, How it works, Kiosk text scale, Related documents

### Community 154 - "Review: RuSim dashboard demo"
Cohesion: 0.22
Nodes (8): Creative calls, Facts to keep in mind, Measured, and only looked at, Recapture with the new UI (2026-11-28), Review: RuSim dashboard demo, Second cut (2026-11-26), Warnings kept on purpose, Weakest shot, and what I would change

### Community 155 - "SensPending"
Cohesion: 0.29
Nodes (7): SensPending, applyArmed, applyUs, localSeq, rxArmed, rxUs, wseq

### Community 156 - "screen_home.cpp"
Cohesion: 0.08
Nodes (33): Display (`firmware/display-v9/`), 3.2.1.1 Symbols, 3.2.1.2 Layout (content coordinates, panel 800x436), 3.2.1.4 Functions to add / change, 3.2.1.5 Polling, 3.2.1.6 Integration with other screens, 3.2.1.7 Final text inventory (uses `LV_SYMBOL_*`, no fake labels), 3.2.1.8 Out of scope for this screen (stays on /control) (+25 more)

### Community 157 - "SensResult"
Cohesion: 0.33
Nodes (6): SensResult, applyUs, localSeq, noframe, renderUs, wseq

### Community 160 - "Documentation review — all of `docs/`"
Cohesion: 0.40
Nodes (4): 2. Checked and left alone, 3. Open items, 4. What a reader should take from this, Documentation review — all of `docs/`

### Community 161 - "5. Frontend UI — `templates/index.html`"
Cohesion: 0.40
Nodes (5): 5. Frontend UI — `templates/index.html`, Dormant Clean User Template (`templates/Clean User Version.html`), Expandable Water Level (`A9` · `D8`/`D9`) and Optional Pump Leak (`A8`) Drawer, Tabs, Temporary MOSFET Speed Control (`0–255` Debit Testing)

### Community 164 - "link_serial.cpp"
Cohesion: 0.14
Nodes (23): arg_lookup(), emit_experiment(), emit_hello(), handle_db(), handle_hello(), handle_line(), handle_log(), handle_login_req() (+15 more)

### Community 165 - "Easing"
Cohesion: 0.40
Nodes (4): EASE_IN, EASE_IN_OUT, EASE_OUT, LINEAR

### Community 166 - "Storylines: RuSim dashboard demo"
Cohesion: 0.40
Nodes (4): A. One chamber, start to finish (recommended), B. Four questions at the bench, C. The silent chamber (the bold one), Storylines: RuSim dashboard demo

### Community 167 - "delay"
Cohesion: 0.17
Nodes (7): advance_ms(), delay(), loop(), setup(), printAddress(), setup(), loop()

### Community 168 - "forceAllOff"
Cohesion: 0.10
Nodes (14): Dashboard Demo Videos (`video-demo/hyperframes/`, `video-demo/hyperframes-mobile/`), Files and Git, How the film is built, How the screens are recorded, Layout, Mobile version (`video-demo/hyperframes-mobile/`), Running it, What is on screen (+6 more)

### Community 172 - "BootMark"
Cohesion: 0.25
Nodes (8): 1. Where the data comes from today, 2. Decisions taken (2026-10-24), 3. Target wiring, 4. Protocol facts the ESP has to honour, 6. Deferred, with the hook each needs, 7. Verification, 8. Open risks, Migration plan: ESP pulls telemetry from the legacy Mega slave

### Community 175 - "SystemMode"
Cohesion: 0.40
Nodes (5): Stage, STAGE_LOGIN, STAGE_NEED_CREDS, STAGE_RUN, STAGE_WAIT_IP

### Community 176 - "10. Security & caveats"
Cohesion: 0.50
Nodes (4): 10. Security & caveats, Operational caveats, Recommendations, Security

### Community 178 - "11. Key paths quick reference"
Cohesion: 0.18
Nodes (11): 1. The request, 2. Status on 2026-11-30 (second session), 3. Decisions taken with the team, 4. Sources and facts, 5. Remaining steps, 6. Rules that apply, Facts the script relies on (verified in `docs/`), Handover: RuSim presentation video (`video-demo/hyperframes-presentasi/`) (+3 more)

### Community 179 - "gen-compile-db.sh"
Cohesion: 0.29
Nodes (9): heapBytes(), MetricRecord, metricsEnabled, newestAgeSeconds(), recordMetric(), sendToSink(), sinkUrl(), startFetchTimer() (+1 more)

### Community 181 - "MosfetChannel"
Cohesion: 0.25
Nodes (8): MosfetChannel, currentPwm, maxPwm, pin, rampOriginMs, rampOriginPwm, state, targetPwm

### Community 183 - "hyperframes-presentasi/hyperframes.json"
Cohesion: 0.20
Nodes (9): authoringSkill, media, autoProxy, paths, assets, blocks, components, registry (+1 more)

### Community 184 - "dash-id/hyperframes.json"
Cohesion: 0.20
Nodes (9): authoringSkill, media, autoProxy, paths, assets, blocks, components, registry (+1 more)

### Community 185 - "phone-id/hyperframes.json"
Cohesion: 0.20
Nodes (9): authoringSkill, media, autoProxy, paths, assets, blocks, components, registry (+1 more)

### Community 186 - "SPEC: RuSim presentation film"
Cohesion: 0.20
Nodes (9): BANNED, LOOK, MOTION, OBJECTS, QA, SHOTS, SPEC: RuSim presentation film, Structure (+1 more)

### Community 187 - "Pi sync script — `sync_pi.sh`"
Cohesion: 0.20
Nodes (10): Failure behaviour, First run, Limitations, Master firmware flashing, Pi sync script — `sync_pi.sh`, Prerequisites, Rollback, Usage (+2 more)

### Community 188 - "6. Master firmware — `legacy/master/master.cpp`"
Cohesion: 0.22
Nodes (9): 6. Master firmware — `legacy/master/master.cpp`, Boot defaults, Commands, Control parameters, Deployment, Libraries, Pins, Stirrer modes (+1 more)

### Community 189 - "scripts"
Cohesion: 0.22
Nodes (8): name, private, scripts, check, dev, publish, render, type

### Community 190 - "scripts"
Cohesion: 0.22
Nodes (8): name, private, scripts, check, dev, publish, render, type

### Community 191 - "scripts"
Cohesion: 0.22
Nodes (8): name, private, scripts, check, dev, publish, render, type

### Community 192 - "Captive portal login from Linux (bash)"
Cohesion: 0.25
Nodes (7): 1. Usage, 1a. Diagnostic output, 4. Differences from the firmware, 5. Testing, 6. Deployment on the legacy Pi, 7. Related documents, Captive portal login from Linux (bash)

### Community 193 - "3. Project overview — `water-control-system`"
Cohesion: 0.25
Nodes (8): 3. Project overview — `water-control-system`, Repository layout (live copy `~/water-control-system`), Runtime, Three copies exist, What it does, `telemetry_worker` (daemon thread), 5. `GET /sys_stats`, telemetry_worker()

### Community 202 - "4. Authentication, end to end"
Cohesion: 0.33
Nodes (6): 4.1 Sign-in, 4.2 Per-request scoping, 4.3 Grants, 4.4 Sign-out, 4.5 Client-side rate limiting, 4. Authentication, end to end

### Community 203 - "9. Development tooling: `bun run dev-db`"
Cohesion: 0.33
Nodes (6): 9.1 Token half, 9.2 Readings half, 9.3 Why a script and not a migration, 9.4 Safety guards, 9.5 Initial data, 9. Development tooling: `bun run dev-db`

### Community 207 - "Storylines"
Cohesion: 0.40
Nodes (4): A. Perjalanan satu bacaan (picked), B. Satu bagan yang tumbuh, C. Angka yang berbicara (the bold one), Storylines

### Community 214 - "DbMethod"
Cohesion: 0.67
Nodes (3): DbMethod, DB_GET, DB_POST

### Community 215 - "SystemMode"
Cohesion: 0.67
Nodes (3): SystemMode, MODE_AUTO, MODE_OFF

## Knowledge Gaps
- **170 isolated node(s):** `RFC-4180`, `stage`, `ms`, `armed`, `down` (+165 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1515 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `millis()` connect `millis` to `test_display_sensors.cpp`, `Display Link Serial Protocol`, `wt32-eth01_captive-recon/main.cpp`, `main_native.cpp`, `Display DB Fetch State Machine`, `delay`, `master.cpp`, `metrics.ts`, `render_current`, `screen_home.cpp`, `Migration plan: ESP pulls telemetry from the legacy Mega slave`, `link_serial.cpp`, `sim/Arduino.h`, `run_shots`, `Display UI — LLM Documentation (`display-v9`, WT32 sensor feed)`, `link_emit_db`, `3. States`, `metrics.cpp`, `slave.cpp`, `screen_control.cpp`, `Sensor calibration firmware`, `Chart`, `network-master/main.cpp`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `millis()` (e.g. with `loop()` and `readCo2Uart()`) actually correct?**
  _`millis()` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `RFC-4180`, `stage`, `ms` to the rest of the system?**
  _170 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_display_sensors.cpp` be split into smaller, more focused modules?**
  _Cohesion score 0.08942307692307692 - nodes in this community are weakly interconnected._
- **Why does `Dashboard — full walkthrough` connect `Dashboard — full walkthrough` to `Dashboard History Data`, `Legacy Master Firmware (`legacy/master/master.cpp`)`, `3. States`, `authenticate`, `4. Authentication, end to end`, `9. Development tooling: `bun run dev-db``, `network-master/main.cpp`, `network-master-database-plan.md`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `delay()` (e.g. with `loop()` and `setup()`) actually correct?**
  _`delay()` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `Display Link Serial Protocol` be split into smaller, more focused modules?**
  _Cohesion score 0.11333333333333333 - nodes in this community are weakly interconnected._
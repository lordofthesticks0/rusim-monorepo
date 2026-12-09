# Graph Report - rusim-monorepo  (2026-12-09)

## Corpus Check
- 245 files · ~351,927 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 21 file(s) not represented in the graph (top: (none) 11, .lock 3, .toml 3)

## Summary
- 3305 nodes · 5959 edges · 200 communities (181 shown, 19 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 901 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1a49faa1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_display_sensors.cpp
- link_serial.cpp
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
- loop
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
- ui_shell.cpp
- Captive Portal Login Script
- Factory Flash Tool
- Sensor Sketch Arduino Shims
- Documentation Index
- DbSyncManager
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
- co2-calibrate/main.cpp
- index.md
- my_touchpad_read
- Chart
- authenticate
- network-master/main.cpp
- Network master ↔ database communication plan
- ESP32-8048S050 — LLM Generated Summary
- db_sync.py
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
- SimESPClass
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
- sys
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
- screen_data.cpp
- TouchResult
- test_db_sync.py
- analogRead
- Kiosk text scale
- LVGL v8 to v9 migration report
- Review: RuSim dashboard demo
- SensPending
- screen_home.cpp
- SensResult
- flask_cli.py
- test_methane_calibration.py
- Documentation review — all of `docs/`
- 5. Frontend UI — `templates/index.html`
- check-teks.py
- Easing
- Storylines: RuSim dashboard demo
- temp-probe/main.cpp
- forceAllOff
- link_line_pull
- PureHelpersTest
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
- BootMark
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
- indev_timer_wrapper
- 4. Authentication, end to end
- Storylines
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
10. `DbSyncManager` - 22 edges

## Surprising Connections (you probably didn't know these)
- `2. The two sources` --references--> `serial_worker()`  [INFERRED]
  docs/legacy-pi-remote-monitor.md → legacy/pi/water-control-system/web_control.py
- `3.2.1.3 State and data model changes needed` --references--> `fake_init()`  [INFERRED]
  docs/plans-and-audits/lvgl-redesign.md → firmware/display-v9/fake_data.cpp
- `2.2 Display reboot reports "stopped"` --references--> `fake_init()`  [INFERRED]
  docs/plans-and-audits/lvgl-ui-ux-audit.md → firmware/display-v9/fake_data.cpp
- `3.1.1 `SENS` sensor values` --references--> `sens_apply_real()`  [INFERRED]
  docs/link-serial-protocol.md → firmware/display-v9/fake_data.cpp
- `3.3.1.2 Layout (content coordinates, panel 800x436)` --references--> `ui_mk_button()`  [INFERRED]
  docs/plans-and-audits/lvgl-redesign.md → firmware/display-v9/ui_shell.cpp

## Import Cycles
- None detected.

## Communities (200 total, 19 thin omitted)

### Community 0 - "test_display_sensors.cpp"
Cohesion: 0.09
Nodes (49): 6. Bell / NULL semantics, 2.4 Real vs fake labelling, 3.1 Bell and "invalid" counter are always red, clear_bottle(), fake_any_null(), fake_clamp(), fake_init(), fake_null_count() (+41 more)

### Community 1 - "link_serial.cpp"
Cohesion: 0.07
Nodes (51): fake_override_age_ms(), arg_lookup(), emit_experiment(), emit_hello(), handle_db(), handle_hello(), handle_line(), handle_log() (+43 more)

### Community 2 - "Flask Server Imports"
Cohesion: 0.12
Nodes (18): download_info(), export_data(), get_clock_payload(), get_drives(), get_interface_ip(), get_ip(), get_lan_ip(), get_timezones() (+10 more)

### Community 3 - "Dashboard Chart UI"
Cohesion: 0.07
Nodes (45): ArrowIcon(), BottleChart(), BrandHooks, BrandMark(), ChartInteraction, ChevronIcon(), CompareActivePoint, CompareIcon() (+37 more)

### Community 4 - "Hardware Reference Docs"
Cohesion: 0.05
Nodes (39): 1. Motor Driver Module, 2. WT32-ETH01, 3. ESP32-8048S050, 4.4 DS18B20 (temperature), 4. ATmega2560 Mega Mini, 5.1 HX710B (pressure), 5.2 TGS2611 (CH4), 5.3 MH-Z19C (CO2) (+31 more)

### Community 5 - "Legacy Pi Monitor CLI"
Cohesion: 0.07
Nodes (45): 1. Usage, 2. The two sources, 3. Output, 4. How `--raw` works, 5. Side effects, 6. Failure handling, 7. Limits, 8. Related documents (+37 more)

### Community 6 - "network-master-passthrough.py"
Cohesion: 0.10
Nodes (15): _after_upload(), _arm_tunnel(), _before_upload(), _cleanup_after_failed_upload(), _close_tunnel(), _configure_tty(), _configured_port(), _display_ports() (+7 more)

### Community 7 - "Display Link Stub"
Cohesion: 0.05
Nodes (4): link_serial_get_sens(), link_serial_init(), link_serial_poll(), link_serial_set_exp_state()

### Community 8 - "authenticate"
Cohesion: 0.12
Nodes (19): dependencies, react@19.1.1, react-dom@19.1.1, App(), BrandStage(), AuthState, readStoredSession(), StoredSession (+11 more)

### Community 9 - "db-check.ts"
Cohesion: 0.14
Nodes (7): Block, { flags }, outDir, REPO, sql, stamp, vars

### Community 10 - "lib.rs"
Cohesion: 0.04
Nodes (50): ACCENT_SOFT, BASE_SCALE, BEZEL, BOTTLE, CLOSE, CONTROL, CROSSFADE, DIM (+42 more)

### Community 11 - "wt32-eth01_captive-recon/main.cpp"
Cohesion: 0.08
Nodes (33): 1. Environment, 2. What it does, 3. Memory behaviour, 4. Capturing the output, 5. Serial credential entry, 6. Limits, 7. Related documents, WT32-ETH01 Captive Portal Recon (`firmware/wt32-eth01_captive-recon`) (+25 more)

### Community 12 - "loop"
Cohesion: 0.09
Nodes (30): 10. WT32 link (`rusim-line` v1, production), 15.4 Refresh and input, 3. File map, Widget lifetime rule, 3.14 Backlight sleep, 3.6.1.1 Removed content, 3.6.1.2 Layout (content coordinates, panel 800x436), 3.6.1.4 Constants (+22 more)

### Community 13 - "dev-db.ts"
Cohesion: 0.10
Nodes (26): DEFAULTS, DELETE_EXPERIMENT, ENV_PATH, FieldRule, FIELDS, FlagMap, INSERT_READINGS, kebabCase() (+18 more)

### Community 14 - "main_native.cpp"
Cohesion: 0.16
Nodes (6): DispBufDeleter, screen_info_hide(), open_setup(), screen_setup_hide(), settle(), shot()

### Community 15 - "Display DB Fetch State Machine"
Cohesion: 0.11
Nodes (41): Auth used, Build, DB experiment sync + NTP (change record), Display (`firmware/display-v9/`), Link (`rusim-line` v1), Master (`firmware/network-master/main.cpp`), 6.1 Database path (configuration, runs and uploads), 6.2 Metrics build (`network-master-metrics`) (+33 more)

### Community 16 - "Dashboard Package Manifest"
Cohesion: 0.05
Nodes (40): @supabase/supabase-js@2.57.4, devDependencies, netlify-cli@23.8.0, @types/bun@1.3.3, @types/react@19.1.13, @types/react-dom@19.1.9, typescript@5.9.2, vite@7.1.7 (+32 more)

### Community 17 - "Dashboard — full walkthrough"
Cohesion: 0.09
Nodes (23): summarizeParameter(), 10.1 Security headers, 10.2 The legacy `public` schema, 10.3 The lockdown migration, 10. Deployment and the legacy schema, 11. The writer, 12.1 The experiment list is bounded by the monitoring fetch's row cap (fixed), 12.2 The chart heading says "Across experiments" (fixed) (+15 more)

### Community 18 - "read-legacy-slave.ts"
Cohesion: 0.12
Nodes (21): ALIGN, Bottle, configurePort(), createLineGate(), Device, formatCell(), formatInt(), formatNumber() (+13 more)

### Community 19 - "PWM Pin Readout Sketch"
Cohesion: 0.16
Nodes (21): millis(), Channel, haveReading, haveRise, level, periodUs, pin, readHighUs (+13 more)

### Community 20 - "Captive Portal Login Flow"
Cohesion: 0.09
Nodes (36): The Backlog, 2. The steps, 3. Helper functions and their firmware counterparts, network-master: bounded buffers, 1. Environment, 3.1 Received from the display, 3.2 Sent to the display, 3.3 Credential handling (+28 more)

### Community 21 - "master.cpp"
Cohesion: 0.10
Nodes (40): 10. Known Gaps, 1. Overview, 2. Pin Assignment, 3. Boot Defaults, 4.1 Trip thresholds, 4.2 Asymmetric Fast-Trip / Leaky-Bucket Recovery Debouncing, 4.3 Dual Magnetic Float Switches (`D8` High / `D9` Low), 4.4 Optional Pump Leak Detection Probe (`A8`) (+32 more)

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
Cohesion: 0.12
Nodes (28): lvgl_tick_get(), millis(), handle_line(), link_emit_loginreq(), link_emit_net(), link_emit_result(), link_emit_sens(), link_emit_truth() (+20 more)

### Community 26 - "render_current"
Cohesion: 0.11
Nodes (33): 1.1 Router (`ui_shell.cpp`, `s_route`), 2.1 Styling, 3.4.1.1 Removed content, 3.4.1.2 Layout (content coordinates, panel 800x436), 3.4.1.3 Tile contents, 3.4.1.4 Behaviour kept, 3.4.1 Redesign plan — `/data/X` cluster, 3.4 Route `/data/X` — cluster (+25 more)

### Community 27 - "screen_data.cpp"
Cohesion: 0.40
Nodes (5): Page, P_BOTTLE, P_CLUSTER, P_NONE, P_PICKER

### Community 28 - "Migration plan: ESP pulls telemetry from the legacy Mega slave"
Cohesion: 0.25
Nodes (12): 3.10 Overheat warning, 41 °C, link_serial_passthrough_active(), link_serial_passthrough_set(), link_serial_passthrough_write(), handle_line(), parse_onoff(), print_help(), print_mem() (+4 more)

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
Cohesion: 0.21
Nodes (13): ParameterStats, ChamberSummary, getExperimentChambers(), getHistoryPointDetails(), groupReadingsByChamber(), HISTORY_PARAMETERS, HistoryPointDetails, parameterValue() (+5 more)

### Community 34 - "Host Serial Buffer"
Cohesion: 0.15
Nodes (3): HostSerial, rx_, tx_

### Community 35 - "Agent Rules Document"
Cohesion: 0.14
Nodes (13): Context Management, Dashboard, Description, Documentation, Documentation Format, Firmware, General, General Requirements (+5 more)

### Community 36 - "sim/Arduino.h"
Cohesion: 0.17
Nodes (3): What is shared vs stubbed, random(), randomSeed()

### Community 37 - "Comms rework plan: display <-> WT32 (Modbus RTU -> raw line commands)"
Cohesion: 0.09
Nodes (21): 10. Failure modes summary, 11. Follow-on: RS485 (later phase, separate firmware work), 12. Documentation updates to make when implementing, 1. Scope, 2. Current state (what is being replaced), 3. Target physical layer, 4.1 Line rules (normative), 4.2 Command set (+13 more)

### Community 38 - "DB Contract Envelope"
Cohesion: 0.21
Nodes (16): bottleInRange(), civilFromDays(), daysFromCivil(), findField(), formatPushEnvelope(), formatUtcTimestamp(), formatValue(), nextObject() (+8 more)

### Community 39 - "Dashboard Compare View"
Cohesion: 0.10
Nodes (30): displayChamberNumber(), FIRST_INTERNAL_CHAMBER_ID, internalChamberIds(), splitBottlesByPresence(), COLUMNS, formatCell(), headerRow(), toCsv() (+22 more)

### Community 40 - "3. States"
Cohesion: 0.09
Nodes (36): EXPERIMENT_WINDOW_MS, ExperimentRead, ExperimentSummary, fetchDevice(), fetchExperimentBounds(), edge(), fetchExperimentIds(), fetchExperimentList() (+28 more)

### Community 41 - "ui_shell.cpp"
Cohesion: 0.10
Nodes (44): 4. Screen tree / state machine (as built), Decoded backtrace, 1.2 Persistent shell, 1.3 Non-route states, 1. Inventory, 3.11 Overheat breaker trip, 45 °C, 3.3.1.3 Back button, 3.8.1.4 Functions in `ui_shell.cpp` / `ui_shell.h` (+36 more)

### Community 42 - "Captive Portal Login Script"
Cohesion: 0.24
Nodes (19): attempt_login(), curl_rc_meaning(), do_curl(), extract_window_location(), form_action(), log(), log_lines(), log_network() (+11 more)

### Community 43 - "Factory Flash Tool"
Cohesion: 0.14
Nodes (21): 1. What it flashes, 2. Running it, 3. Port selection, 4. Flashing and retry, 5. Requirements, 6. Local assets, 7. Known gaps, 8. Related documents (+13 more)

### Community 44 - "Sensor Sketch Arduino Shims"
Cohesion: 0.14
Nodes (4): advance_ms(), delay(), loop(), setup()

### Community 45 - "Documentation Index"
Cohesion: 0.17
Nodes (12): 1. Repository layout, 2. Firmware, 3. Dashboard, 3a. Legacy / Raspberry Pi, 3b. Raspberry Pi system documentation (`raspi-docs/`), 3c. Plans and audits, 4. Hardware references, 5. Human documents (+4 more)

### Community 47 - "Display UI — LLM Documentation (`display-v9`, WT32 sensor feed)"
Cohesion: 0.15
Nodes (13): 12. WT32 login page QR, 13. Light theme and the /setup QR, 14. Debug flag `IS_DEBUG`, 15.1 Render cost, 15.2 Grid, 15.3 Colour and text, 15. Layout, colour and refresh rules, 1. Overview (+5 more)

### Community 48 - "hyperframes-mobile/capture/capture.ts"
Cohesion: 0.08
Nodes (22): ch4, ch4Points, chartHeads, chartR, CLIPS, csvLines, csvName, DATA (+14 more)

### Community 49 - "link_emit_db"
Cohesion: 0.11
Nodes (22): 1. Symptom and Display Gate, 3.1 30-second cooldown on every startup failure, 3.2 Late, blocking NTP sync that resets SNTP on every retry, 3.3 Five all-or-nothing cold-TLS HTTPS calls before `ready=1`, 3.5 Potential socket-timeout stall on chunked responses, 3. Root Causes, 4. Verification on Hardware, 5. Recommended Fixes (+14 more)

### Community 50 - "Database schema catalog"
Cohesion: 0.10
Nodes (20): Access control, Chamber numbering, Database schema catalog, Development tooling, `device_data`: active application schema, `device_data.device_config`, `device_data.devices`, `device_data.experiments` (+12 more)

### Community 51 - "analyze.ts"
Cohesion: 0.11
Nodes (19): csv(), { flags, positional }, json, LIMIT, linkIn, md, met, metas (+11 more)

### Community 52 - "Temperature Probe Sketch"
Cohesion: 0.22
Nodes (19): CompareView(), updateRow(), addSelection(), canAddSelection(), COMPARE_SERIES_COLORS, CompareSelection, compareSeriesColor(), compareSeriesLabel() (+11 more)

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
Cohesion: 0.05
Nodes (53): 11. Setup route, 2.2 Navigation, 2.3 Data refresh, 2.5 Write commands, 2.6 LVGL configuration, 2.7 Shared hold-to-confirm round button, 2. Cross-cutting, 3.12 Bell and invalid-field list (+45 more)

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
Cohesion: 0.09
Nodes (37): Chart(), onKeyDown(), setFromPointer(), chartAreaPath(), chartGeometry(), chartPath(), CompareChart(), onKeyDown() (+29 more)

### Community 70 - "Display <-> WT32 link: `rusim-line` v1"
Cohesion: 0.11
Nodes (19): 10. Bench checks, 1. Physical layer, 2. Line rules (normative), 3.1.1 `SENS` sensor values, 3.1 Display <- WT32, 3.2.1 `DB` configuration fields, 3.2 WT32 <- display, 3.3 Gone from the Modbus design (+11 more)

### Community 71 - "metrics.cpp"
Cohesion: 0.14
Nodes (25): 16. Verification metrics build (`display-v9-metrics`), handle_sens(), setup(), finish_touch(), gap_track(), met_after_timer_handler(), met_attach(), met_boot() (+17 more)

### Community 72 - "Endpoint details"
Cohesion: 0.11
Nodes (19): 10. `GET|POST /m/<filename>`, 11. `POST /set_mode`, 12. `POST /command`, 13. `GET /files`, 14. `GET /read_log`, 15. `GET /get_drives`, 16. `POST /export`, 17. `GET /get_ip` (+11 more)

### Community 73 - "Display Demo Video (`video-demo/`)"
Cohesion: 0.22
Nodes (9): Build, Commands, Display Demo Video (`video-demo/`), How the video works, Layout, Limitations, Refreshing the snapshots, Sound (+1 more)

### Community 75 - "delay"
Cohesion: 0.13
Nodes (27): Box, boxOnto(), BrandPhase, camera(), CameraFrame, cameraShift(), centreOf(), css() (+19 more)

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
Cohesion: 0.20
Nodes (16): fake_override_active(), link_serial_set_exp_state(), on_debug_override(), on_dur(), on_exp(), on_int_test(), on_pump_commit(), on_run_commit() (+8 more)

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

### Community 84 - "co2-calibrate/main.cpp"
Cohesion: 0.27
Nodes (9): 2. `co2-calibrate`, Correctness limits, Field correction, How a reading is taken, Plotting a serial capture, loop(), readCo2Ppm(), readCo2Uart() (+1 more)

### Community 85 - "index.md"
Cohesion: 0.12
Nodes (4): 11. Key paths quick reference, Documentation destination, gen-compile-db.sh script, install-leaf.sh script

### Community 86 - "my_touchpad_read"
Cohesion: 0.13
Nodes (7): 2. Hardware / platform notes, my_touchpad_read(), touch(), touch_has_signal(), touch_init(), touch_released(), touch_touched()

### Community 87 - "Chart"
Cohesion: 0.14
Nodes (14): display-v9: DB fields from the `DB` line, display-v9: RAII ownership, Memory-safety hardening (`display-v9`, `network-master`), Verification, 2.1 Display link (UART0), 2.2 Mega slave link (UART1), 2.3 Mega slave poll behaviour, 2. Wiring (+6 more)

### Community 88 - "authenticate"
Cohesion: 0.10
Nodes (23): authenticate(), 1. Current state, 2. The database forbids writes, 3. Nothing reads the sensors, 4. Why the device must not send `token_hash`, 5. Credential exposure on the WT32, 6.1 Write grant: `SECURITY DEFINER` RPC, 6.2 Pull scope: full `experiments` plus one config row, scoped to same `device_id` (+15 more)

### Community 89 - "network-master/main.cpp"
Cohesion: 0.08
Nodes (29): arg_lookup(), BottleReading, copyFormArg(), dbApplyRunState(), DbExperiment, durationH, id, sampleIntervalS (+21 more)

### Community 90 - "Network master ↔ database communication plan"
Cohesion: 0.12
Nodes (16): 1. Recommendation and evidence, 2. Confirmed gaps to address, 3.1 Authenticate, 3.2 Pull device and experiment information, 3.3 Upload one collected round, 3.4 Failure handling, 3. HTTP contract to implement, 4. Confirmed decisions (+8 more)

### Community 91 - "ESP32-8048S050 — LLM Generated Summary"
Cohesion: 0.14
Nodes (13): 17. Troubleshooting Matrix, 18. Recommended Development Flow, 19. Summary, 1. What the ESP32-8048S050 Is, 20. Sources and References, 2. Core Hardware Specification, 3. Memory Architecture, 7. GPIOs to Treat Carefully (+5 more)

### Community 92 - "db_sync.py"
Cohesion: 0.09
Nodes (7): build_push_rows(), compute_next_experiment_id(), format_utc_timestamp(), parse_iso_utc(), parse_retry_after(), push_flush_budget(), sanitize_sensor_value()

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

### Community 109 - "SimESPClass"
Cohesion: 0.10
Nodes (8): Current state of the code, Experiments and results, How to monitor memory from here, /info Reboot: Heap-Walk Hang on `display-v9`, Next step (open), Symptom, SimESPClass, SimSerial

### Community 110 - "1. Hardware & OS"
Cohesion: 0.33
Nodes (6): 1. Hardware & OS, Board, Misc installed utilities, OS, Toolchain & versions, User account

### Community 111 - "Legacy slave JSON table wrapper (`scripts-hardware/read-legacy-slave.ts`)"
Cohesion: 0.11
Nodes (16): 1. Usage, 2. Startup settling, 3. Output, 4. How it reads the port, 5. Limits, 6. Related documents, Keep-alive, Legacy slave JSON table wrapper (`scripts-hardware/read-legacy-slave.ts`) (+8 more)

### Community 112 - "HoldBtnCtx"
Cohesion: 0.12
Nodes (19): met_hold(), hold_commit(), hold_tick(), HoldBtnCtx, btn, completed, halo, label (+11 more)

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

### Community 137 - "sys"
Cohesion: 0.14
Nodes (6): main(), run(), caption_inner(), main(), translate(), repl()

### Community 138 - "Display `IS_DEBUG` flag"
Cohesion: 0.33
Nodes (5): Current effects, Definition, Disabling it, Display `IS_DEBUG` flag, Rules for new uses

### Community 139 - ".new"
Cohesion: 0.23
Nodes (8): camera_axis(), camera_for(), Cue, cues(), kf(), pan_for(), spot_for(), touch_times()

### Community 140 - "DbReply"
Cohesion: 0.18
Nodes (10): 9. Network & services, Enabled services (selected), Listening ports, Network Architecture (LAN Primary), Security note (see §10), 13. Flask REST API reference — `web_control.py`, Source-level notes, Summary (+2 more)

### Community 141 - "Review: RuSim dashboard demo, mobile UI"
Cohesion: 0.22
Nodes (8): Creative calls, Facts to keep in mind, Measured, and only looked at, Recapture with the new UI (2026-11-28), Review: RuSim dashboard demo, mobile UI, Warnings kept on purpose, Weakest shots, and what I would change, What the person asked for (2026-11-26)

### Community 142 - "MetBoot"
Cohesion: 0.15
Nodes (13): MetBoot, MB_ACK_FIRST, MB_AUTH, MB_COUNT, MB_ENQ_FIRST, MB_ETH_LINK, MB_ETH_START, MB_GOT_IP (+5 more)

### Community 143 - "delay"
Cohesion: 0.20
Nodes (14): setup(), delay(), pinMode(), loop(), rampUp(), setup(), stopMotor(), convertCountToPh() (+6 more)

### Community 144 - "Dashboard public-deploy security report"
Cohesion: 0.17
Nodes (11): 1. Blocker — legacy `public` schema is public-read (live, confirmed), 2. High — `authenticate()` has no brute-force protection, 3. High — Netlify bundle + env handling, 4. Medium — session hygiene and PII, 5. Low — functional / ops, Already fixed / verified good (keep these), Dashboard public-deploy security report, Findings (ordered by severity) (+3 more)

### Community 145 - "TouchPending"
Cohesion: 0.17
Nodes (12): TouchPending, armed, down, from, inv, invUs, renderSeen, renderStartUs (+4 more)

### Community 148 - "screen_data.cpp"
Cohesion: 0.16
Nodes (17): 3.4 Back button on a node page goes to Home, fake_alarm_count(), fake_alarm_count_node(), fake_bottle_null_count(), bottle_refresh(), bottle_state(), chart_refresh(), cluster_refresh() (+9 more)

### Community 149 - "TouchResult"
Cohesion: 0.15
Nodes (13): push_result(), TouchResult, down, from, invUs, latUs, nf, renderUs (+5 more)

### Community 150 - "test_db_sync.py"
Cohesion: 0.13
Nodes (6): DbSyncIntegrationTest, _make_handler(), do_GET(), do_POST(), _send_json(), _MockSupabaseState

### Community 151 - "analogRead"
Cohesion: 0.10
Nodes (23): 1. Common structure, 3. `pressure-calibrate`, 4. `methane-calibrate`, 5. `temp-probe`, 6. `ph-calibrate`, 7. Related documents, Correctness limits, Linear conversion (temporary) (+15 more)

### Community 152 - "Kiosk text scale"
Cohesion: 0.40
Nodes (5): 2026-10-20 change, Deploying a change to the kiosk, How it works, Kiosk text scale, Related documents

### Community 153 - "LVGL v8 to v9 migration report"
Cohesion: 0.15
Nodes (12): 1. Select and pin an LVGL v9 package, 2. Replace the display registration and flush API, 3. Replace input-driver registration, 4. Update the active-screen call and check widget/config names, 5. Refresh the LVGL configuration, File-by-file summary, LVGL v8 to v9 migration report, Memory and runtime considerations (+4 more)

### Community 154 - "Review: RuSim dashboard demo"
Cohesion: 0.22
Nodes (8): Creative calls, Facts to keep in mind, Measured, and only looked at, Recapture with the new UI (2026-11-28), Review: RuSim dashboard demo, Second cut (2026-11-26), Warnings kept on purpose, Weakest shot, and what I would change

### Community 155 - "SensPending"
Cohesion: 0.29
Nodes (7): SensPending, applyArmed, applyUs, localSeq, rxArmed, rxUs, wseq

### Community 156 - "screen_home.cpp"
Cohesion: 0.11
Nodes (25): 3.2.1.1 Symbols, 3.2.1.2 Layout (content coordinates, panel 800x436), 3.2.1.3 State and data model changes needed, 3.2.1.4 Functions to add / change, 3.2.1.5 Polling, 3.2.1.6 Integration with other screens, 3.2.1.7 Final text inventory (uses `LV_SYMBOL_*`, no fake labels), 3.2.1.8 Out of scope for this screen (stays on /control) (+17 more)

### Community 157 - "SensResult"
Cohesion: 0.33
Nodes (6): SensResult, applyUs, localSeq, noframe, renderUs, wseq

### Community 158 - "flask_cli.py"
Cohesion: 0.24
Nodes (5): get_json(), main(), _open(), post_download(), post_json()

### Community 159 - "test_methane_calibration.py"
Cohesion: 0.29
Nodes (4): braced(), declarations(), MethaneCalibrationRegression, native_source()

### Community 160 - "Documentation review — all of `docs/`"
Cohesion: 0.40
Nodes (4): 2. Checked and left alone, 3. Open items, 4. What a reader should take from this, Documentation review — all of `docs/`

### Community 161 - "5. Frontend UI — `templates/index.html`"
Cohesion: 0.40
Nodes (5): 5. Frontend UI — `templates/index.html`, Dormant Clean User Template (`templates/Clean User Version.html`), Expandable Water Level (`A9` · `D8`/`D9`) and Optional Pump Leak (`A8`) Drawer, Tabs, Temporary MOSFET Speed Control (`0–255` Debit Testing)

### Community 164 - "check-teks.py"
Cohesion: 0.42
Nodes (6): grams(), main(), narration(), rows(), screen(), words()

### Community 165 - "Easing"
Cohesion: 0.40
Nodes (4): EASE_IN, EASE_IN_OUT, EASE_OUT, LINEAR

### Community 166 - "Storylines: RuSim dashboard demo"
Cohesion: 0.40
Nodes (4): A. One chamber, start to finish (recommended), B. Four questions at the bench, C. The silent chamber (the bold one), Storylines: RuSim dashboard demo

### Community 167 - "temp-probe/main.cpp"
Cohesion: 0.22
Nodes (9): checkIdleLine(), loop(), printAddress(), printBusDiagnostics(), readAndReport(), scanBus(), setup(), printAddress() (+1 more)

### Community 168 - "forceAllOff"
Cohesion: 0.10
Nodes (14): Dashboard Demo Videos (`video-demo/hyperframes/`, `video-demo/hyperframes-mobile/`), Files and Git, How the film is built, How the screens are recorded, Layout, Mobile version (`video-demo/hyperframes-mobile/`), Running it, What is on screen (+6 more)

### Community 169 - "link_line_pull"
Cohesion: 0.33
Nodes (7): 7.1 `Serial` becomes the link, 7.2 Link plumbing, 7.3 State machine (semantics kept, shape changed), 7.4 Porting pitfalls to check at review, 7. WT32 end (`firmware/network-master/main.cpp`), clearCreds(), link_line_pull()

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

### Community 182 - "BootMark"
Cohesion: 0.67
Nodes (3): BootMark, ms, stage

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
Cohesion: 0.15
Nodes (12): 4.1 Sign-in, 4.2 Per-request scoping, 4.3 Grants, 4.4 Sign-out, 4.5 Client-side rate limiting, 4. Authentication, end to end, 9.1 Token half, 9.2 Readings half (+4 more)

### Community 207 - "Storylines"
Cohesion: 0.40
Nodes (4): A. Perjalanan satu bacaan (picked), B. Satu bagan yang tumbuh, C. Angka yang berbicara (the bold one), Storylines

### Community 215 - "SystemMode"
Cohesion: 0.67
Nodes (3): SystemMode, MODE_AUTO, MODE_OFF

## Knowledge Gaps
- **170 isolated node(s):** `name`, `UI_SEV_ALARM`, `UI_SEV_INFO`, `UI_SEV_WARN`, `cloudflareChallenge` (+165 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1541 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `millis()` connect `millis` to `test_display_sensors.cpp`, `link_serial.cpp`, `wt32-eth01_captive-recon/main.cpp`, `loop`, `Display DB Fetch State Machine`, `delay`, `master.cpp`, `analogRead`, `render_current`, `screen_home.cpp`, `Migration plan: ESP pulls telemetry from the legacy Mega slave`, `sim/Arduino.h`, `temp-probe/main.cpp`, `ui_shell.cpp`, `link_line_pull`, `link_emit_db`, `3. States`, `metrics.cpp`, `slave.cpp`, `screen_control.cpp`, `co2-calibrate/main.cpp`, `Chart`, `network-master/main.cpp`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `millis()` (e.g. with `loop()` and `readCo2Uart()`) actually correct?**
  _`millis()` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `name`, `UI_SEV_ALARM`, `UI_SEV_INFO` to the rest of the system?**
  _170 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_display_sensors.cpp` be split into smaller, more focused modules?**
  _Cohesion score 0.09421402969790067 - nodes in this community are weakly interconnected._
- **Why does `ESP32-8048S050 — LLM Generated Summary` connect `ESP32-8048S050 — LLM Generated Summary` to `14. Boot, Flashing, and Debugging`, `16. Performance and Stability Checklist`, `13. ESPHome Notes`, `15. Filesystem and Asset Storage`, `4. Display Subsystem`, `5. Touch Variants`, `10. ESP-IDF Recommendations`, `6. Common Pin Map Reference`, `11. LVGL Recommendations`, `12. Arduino / PlatformIO Notes`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `delay()` (e.g. with `loop()` and `setup()`) actually correct?**
  _`delay()` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `link_serial.cpp` be split into smaller, more focused modules?**
  _Cohesion score 0.07207792207792207 - nodes in this community are weakly interconnected._
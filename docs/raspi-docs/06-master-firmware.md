# 6. Master firmware — `legacy/master/master.cpp`

Firmware for the **master controller**: ATmega2560 (Mega 2560 or Mega Mini),
reached from the Pi as a CH340 serial adapter on `/dev/ttyUSB0` at 115200 baud.
`legacy/master/master.cpp` is the source of truth. The historical
`water_control_arduino/water_control_arduino.ino` has been replaced on the Pi by
a copy of this file.

## Pins

| Pin | Function |
|---|---|
| D2 | DS18B20 bath temperature (OneWire) |
| D3 | Circulation Pump 1 MOSFET gate (active-HIGH PWM: `0`–`255`, Timer 3 `OC3C`) |
| D4 | Stirrer MOSFET gate (active-HIGH PWM: `0`–`255`, Timer 0 `OC0B`) |
| D5 | Heater SSR (active HIGH trigger; `HIGH` = ON) |
| D6 | System switch (input pull-up; `LOW` = OFF) |
| D7 | Circulation Pump 2 MOSFET gate (active-HIGH PWM: `0`–`255`, Timer 4 `OC4B`) |
| D50 | Long magnetic float switch (`INPUT_PULLUP`, wired to `GND`; `LOW` = `EMPTY`, 50 ms debounce) |
| D51 | Short magnetic float switch (`INPUT_PULLUP`, wired to `GND`; `HIGH` = `FULL`, 50 ms debounce) |
| A9 | 3-pin resistive water-level analog sensor (25 ms / 40 Hz ring-buffer sampling, 200 ms middle-4 trimmed mean, 100 ms asymmetric debounce) |
| A8 | Optional pump leak analog sensor (`LEAK_THRESHOLD = 200`, disabled by default via `ENABLE_LEAK_SENSOR = 0`) |
| Serial (USB) | 115200 to Raspberry Pi |
| Serial1 | 9600 to slave "Mega Pro" |

## Control parameters

- Target bottle core temperature: **39.0 °C**
- Hysteresis: **0.3 °C** (heat on below 38.7, off at or above 39.0)
- Hard bath ceiling: **50.0 °C**
- Slave timeout: **12 s** (failsafe)
- DS18B20 cadence: **750 ms**, non-blocking
- Slave poll cadence: **3500 ms**
- Stirrer & pump ramp: **3000 ms** soft-start and soft-stop, full duty **255** (AUTO pump cap **200**, dry Pump 2 throttle **100**)
- Water-level sensing (`A9`): sampled every **25 ms** (40 Hz) into an 8-sample (**200 ms**) rolling ring buffer where the middle 4 sorted samples are averaged (`waterRaw`), and evaluated every **100 ms** (10 Hz) with **5** checks (**0.5 s**) to trip and **15** checks (**1.5 s**) with leaky-bucket (`+2` penalty on fault glitch) to clear. The thresholds are trip-only, with no recovery deadband, because the level can move fast:
  - `waterCriticalLow` (Heater & Pump 2 hard cutoff): trips `<= 385`, clears above `385`
  - `waterDepleted` (Pump 2 throttle to `100` PWM): trips `<= 445`, clears above `445`
  - `inletWaterFull` (Pump 1 hard cutoff): trips `>= 535`, clears below `535`
  The three thresholds are RAM-only and set by the Pi with `THRESH:...`; they revert to these defaults on reboot.
- Dual magnetic float switches (`D51` High / `D50` Low, `ENABLE_FLOAT_SENSORS = 1`, `FLOAT_DEBOUNCE_MS = 50`): `D50 HIGH + D51 LOW` = `NORMAL`, `D50 HIGH + D51 HIGH` = `FULL` (stops Pump 1), `D50 LOW + D51 LOW` = `EMPTY` (stops Heater & Pump 2), `D50 LOW + D51 HIGH` = `ANOMALY` (stops Heater, Pump 1, and Pump 2). Combined with `A9` via OR-cutoff dual-guard logic.

## Stirrer modes

| Value | Mode | Behaviour |
|---|---|---|
| 0 | OFF | 3 s ramp down to PWM 0 |
| 1 | CONSTANT ON | 3 s ramp to 255, then hold |
| 2 | PULSE | 3 s ramp up, hold, 3 s ramp down inside each pulse window |
| 3 | TIMED RUN | Ramp up, hold, ramp down, then switch to OFF at the duration |

## Main loop

1. Feed the 4-second AVR hardware watchdog (`wdt_reset()`) and drain `Serial1` via `pollSlaveSerial(now)`.
2. Non-blocking DS18B20 read every 750 ms (calling `pollSlaveSerial(now)` immediately afterward so `Serial1`'s 64-byte ring buffer cannot overflow during the 1-Wire scratchpad read).
3. Poll slave #1 every 3500 ms with `#1:PING*` on `Serial1`.
4. In `pollSlaveSerial(now)`, extract the `{...}` substring, validate `deserializeJson(doc, cleanJson)` and every bottle object (`isValidBottleObject`: `id` in `1..4`, no duplicates, required keys `temp`, `ph`, `methane`, `co2`, `press`), forward the validated JSON to the Pi over `Serial`, and compute the average bottle temperature.
5. Read D6. `LOW` forces `MODE_OFF`.
6. Water-level sampling & check: debounces `D50` and `D51` (`50 ms`) every loop via `updateFloatPin()`/`evaluateFloatState()`, samples `A9` every `25 ms` into the 8-sample rolling ring buffer (`sampleWaterSensor()`), and every `100 ms` updates the debounced `A9` flags (`waterCriticalLow`, `waterDepleted`, `inletWaterFull`) with opposite-extreme mutual exclusion.
7. Actuator control:
   - If `currentMode == MODE_OFF` or `pumpLeakDetected`: `forceAllOff()` cuts heater, both pumps, and stirrer immediately.
   - If `inletWaterFull || floatHighTripped`: Pump 1 ramps down (`slewMosfet(..., false)` in `AUTO`).
   - If `waterCriticalLow || floatLowTripped`: Heater cuts off immediately (`driveHeater(false)`) and Pump 2 ramps down (`slewMosfet(..., false)` in `AUTO`). On float `ANOMALY` (`D50 LOW && D51 HIGH`), both high and low trips are active simultaneously.
   - Otherwise in `MODE_AUTO`:
     - pump: auto when bath and slave are healthy, or forced by override;
     - heater: hysteresis around the target, hard-off at the bath ceiling, or
       forced by override;
     - stirrer: state machine above.
8. Accumulate USB serial characters non-blockingly into `usbRxBuffer` and dispatch newline-terminated commands via `handleUsbCommand()`, draining `Serial1` between status replies.

## Boot defaults

`heaterOverride`, `pump1Override` and `pump2Override` start at `2`
(`FORCE OFF`), `stirMode` starts at `0` (`OFF`), and `currentMode` starts at
`MODE_AUTO`. Every actuator is therefore off after reset until the Pi or the web
UI sets a mode. `setup()` calls `forceAllOff()`, drives `D3`, `D7`, `D4` and
`D5` `LOW`, and samples `A9` once to initialize `waterRaw` and `waterDepleted`
immediately at boot.

## Commands

`STATUS`, `MODE_AUTO`, `MODE_OFF`, `HEATER_AUTO|ON|OFF`,
`PUMP_AUTO|ON|OFF` (both pumps), `PUMP1_AUTO|ON|OFF`, `PUMP2_AUTO|ON|OFF`,
`PWM:<pump1|pump2|stir>:<0-255>`, `STIR:<mode>:<mins>:<secs>`,
`TEMP:<target>:<hysteresis>`, and
`THRESH:<outPumpStop>:<waterDry>:<inPumpStop>:<leak>` for runtime water
thresholds.

## Telemetry

A `STATUS` command returns one JSON line with `type: master_status`,
`water_temp`, `bottle_temp_avg`, `heater`, `pump`, `stirrer`, override modes,
stirrer mode and timing, `stir_rem_sec`, `target_temp`, `hysteresis`,
`water_low`, `water_crit`, `water_full`, `water_adc`, `water_thr`, `out_stop_thr`, `in_stop_thr`, `float_enabled`, `float_high`, `float_low`, `float_anomaly`, `float_state`, and `system_mode`.

## Libraries

OneWire 2.3.8, DallasTemperature 4.0.x, ArduinoJson 6.x. ArduinoJson 7 is not
compatible because the source uses `StaticJsonDocument` and `serialized()`.

## Deployment

PlatformIO environment `[env:legacy-master]` builds it. The live Pi uses
[`sync_pi.sh`](../../sync_pi.sh): when `master.cpp` changes, the script
compiles it on the Pi with Arduino CLI (`arduino:avr:mega`), stops PM2 app
`water-ui` to free `/dev/ttyUSB0`, uploads with verify, and restarts PM2. The
last successful hash is stored in
`~/.cache/water-control-system/master-flash.sha256`. See
[pi-sync-script.md](../pi-sync-script.md#master-firmware-flashing) and
[legacy-master.md](../legacy-master.md).

---
Updated at 2026-12-09-14:52.

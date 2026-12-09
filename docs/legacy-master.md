# Legacy Master Firmware (`legacy/master/master.cpp`)

## 1. Overview

[`legacy/master/master.cpp`](../legacy/master/master.cpp) is the ATmega2560 Mega Mini firmware for the water-bath master controller (PlatformIO environment `[env:legacy-master]` in [`platformio.ini`](../platformio.ini)). It manages:

- Non-blocking water-bath temperature acquisition via a DS18B20 sensor (`D2`).
- Polling the 4-bottle sensor slave (`#1:PING*` over `Serial1` at 9600 baud), draining `Serial1` frequently via `pollSlaveSerial(now)` to prevent 64-byte AVR UART RX ring-buffer overflows, and validating each returned JSON packet and bottle schema (`id` in `1..4`, no duplicates, required `temp`, `ph`, `methane`, `co2`, `press` fields) via `isValidBottleObject()` before forwarding to the Raspberry Pi or updating average bottle temperature.
- Hardware watchdog protection (`wdt_enable(WDTO_4S)` in `setup()`, `wdt_reset()` every `loop()` iteration) and non-blocking USB serial command reception (`usbRxBuffer` + `handleUsbCommand()`).
- Continuous time-spread analog water-level sampling on `A9` (`25 ms` / 40 Hz cadence into an 8-sample / `200 ms` rolling ring buffer, middle 4 samples averaged, `0`–`1023`). With `#define ANALOG_WATER_VISUAL_ONLY 1` (current default), `A9` is **purely visual telemetry** and does not trigger any pump or heater cutoffs or throttling; setting `ANALOG_WATER_VISUAL_ONLY 0` re-enables the 4-zone `100 ms` debounced analog thresholds (`535` / `445` / `385`, RAM-only via `THRESH:...`). Optional pump leak detection sensing on `A8` (wet fault at or above `leakThreshold`, boot default `200`) is guarded by `#define ENABLE_LEAK_SENSOR 0`.
- Dual magnetic float switch interlocks on `D51` (short, High limit) and `D50` (long, Low limit, guarded by `#define ENABLE_FLOAT_SENSORS 1`): Pump 1 (`D3`, IN) stops on high water (`D51 == HIGH`), Heater (`D5`) and Pump 2 (`D7`, OUT) stop on low water (`D50 == LOW`), and a float anomaly (`D50 LOW && D51 HIGH`) stops Heater, Pump 1, and Pump 2. See sections 4 and 5. Pump `FORCE ON` (§5) is debug-only and ignores these interlocks.
- Hysteresis control of the 300 W heater SSR (`D5`), with per-actuator manual overrides (`AUTO`, `FORCE ON`, `OFF`).
- Unified non-blocking 3-second MOSFET PWM ramping (`slewMosfet`) across all 3 MOSFET channels (`Pin D3` Pump 1, `Pin D7` Pump 2, and `Pin D4` Stirrer), with individually adjustable target PWM ceilings (`0`–`255`) for water debit (flow rate) testing.
- Bidirectional USB serial (`Serial` at 115200 baud) command and status telemetry with the Raspberry Pi Flask backend ([`web_control.py`](../legacy/pi/water-control-system/web_control.py)).

## 2. Pin Assignment

| Constant | Arduino Pin | ATmega2560 Port | Direction / Type | Function |
|---|---|---|---|---|
| `TEMP_SENSOR_PIN` | `D2` | `PE4` | 1-Wire Digital | DS18B20 water bath temperature sensor |
| `PUMP1_PIN` (`PUMP_PIN`) | `D3` | `PE5` (`OC3C`) | 8-bit PWM Output | Pump 1 MOSFET gate driver, pumps **into** the reservoir (Active-HIGH PWM, `0`–`255`, Timer 3 `OC3C`) |
| `STIRRER_PIN` | `D4` | `PG5` (`OC0B`) | 8-bit PWM Output | Stirrer MOSFET gate driver (Active-HIGH PWM, `0`–`255`, Timer 0 `OC0B`) |
| `HEATER_PIN` | `D5` | `PE3` | Digital Output | 300 W Heater SSR trigger (Active-HIGH) |
| `SYSTEM_SWITCH_PIN` | `D6` | `PH3` | `INPUT_PULLUP` | Physical `AUTO` / `OFF` switch (`LOW` forces `MODE_OFF`) |
| `PUMP2_PIN` | `D7` | `PH4` (`OC4B`) | 16-bit PWM Output | Pump 2 MOSFET gate driver, pumps **out of** the reservoir (Active-HIGH PWM, `0`–`255`, Timer 4 `OC4B`) |
| `FLOAT_HIGH_PIN` | `D51` | `PB2` (`MOSI`) | `INPUT_PULLUP` | Short magnetic float switch (High limit, wired to `GND`; `HIGH` = `FULL`, fail-safe on open/unplugged) |
| `FLOAT_LOW_PIN` | `D50` | `PB3` (`MISO`) | `INPUT_PULLUP` | Long magnetic float switch (Low limit, wired to `GND`; `LOW` = `EMPTY`) |
| `WATER_SENSOR_PIN` | `A9` | `PK1` (`ADC9`) | Analog Input | Water bath level probe (`0`–`1023`). Purely visual telemetry when `ANALOG_WATER_VISUAL_ONLY == 1` (default); when `0`, drives `385`/`445`/`535` analog thresholds |
| `LEAK_SENSOR_PIN` | `A8` | `PK0` (`ADC8`) | Analog Input (Disabled by default) | Optional pump leak detection probe (wet fault at or above `leakThreshold`, default `200`; guarded by `ENABLE_LEAK_SENSOR = 0`) |
| `Serial` | `D0`/`D1` | `PE0`/`PE1` | UART0 (115200) | USB serial link to Raspberry Pi |
| `Serial1` | `D19`/`D18` | `PD2`/`PD3` | UART1 (9600) | Direct UART link to Slave Mega (`#1`) |

## 3. Boot Defaults

The firmware boots with all actuators OFF and all MOSFET target PWM ceilings set to `255`:

| Variable | Boot value | Meaning |
|---|---|---|
| `currentMode` | `MODE_AUTO` | System mode; the physical `D6` switch can pull it to `MODE_OFF`. |
| `heaterOverride` | `2` | `FORCE OFF`. Heater remains off until `HEATER_AUTO` or `HEATER_ON`. |
| `pump1Override` | `2` | `FORCE OFF`. Pump 1 (`Pin D3`) remains off until `PUMP1_AUTO`, `PUMP1_ON`, `PUMP_AUTO`, or `PUMP_ON`. |
| `pump2Override` | `2` | `FORCE OFF`. Pump 2 (`Pin D7`) remains off until `PUMP2_AUTO`, `PUMP2_ON`, `PUMP_AUTO`, or `PUMP_ON`. |
| `stirMode` | `0` | `OFF`. |
| `pump1Mosfet.maxPwm` | `255` | Target PWM ceiling (`0`–`255`) for `Pin D3`. |
| `pump2Mosfet.maxPwm` | `255` | Target PWM ceiling (`0`–`255`) for `Pin D7`. |
| `stirMosfet.maxPwm` | `255` | Target PWM ceiling (`0`–`255`) for `Pin D4`. |
| `outPumpStopAdc` etc. (§4.1) | `385`/`445`/`535`/`200` | RAM-only thresholds; forgotten on reboot until the Pi re-sends `THRESH:...`. |

`setup()` calls `forceAllOff()` and drives `D3`, `D7`, `D4`, and `D5` `LOW` before the first loop iteration. `web_control.py` also sends `HEATER_OFF`, `PUMP1_OFF`, `PUMP2_OFF`, and `STIR:0:10:30` on its first serial connection (`BOOT_DEFAULT_COMMANDS`), then its `THRESH:...` constants so the master adopts the Pi values.

Two consequences of these defaults:

- `MODE_AUTO` alone does not start the pumps. It sets `currentMode` but leaves the three override variables at `2`, so the pumps stay in `FORCE OFF` until `PUMP_AUTO`, `PUMP1_AUTO`, `PUMP2_AUTO`, or the `*_ON` variants arrive.
- The `D6` switch is one-way. Only `digitalRead(SYSTEM_SWITCH_PIN) == LOW` is acted on (`currentMode = MODE_OFF`); releasing the switch does not restore `MODE_AUTO`. Returning to `AUTO` requires a serial `MODE_AUTO`.

## 4. Water-Level (`A9` + `D50`/`D51` Floats) and Optional Pump Leak (`A8`) Sensing

Analog water sensing samples `A9` every `WATER_SAMPLE_MS = 25UL` (40 Hz) via `sampleWaterSensor()`. Each tick calls `readAdcSample(WATER_SENSOR_PIN)` (discards one initial mux-settle `analogRead()`, then averages `WATER_BURST_SAMPLES = 4` fast reads in ~0.55 ms) and inserts the result into an 8-element rolling ring buffer (`waterRing[WATER_RING_SIZE]`, spanning `200 ms`). `computeWaterRingAverage()` sorts the 8 time-spread readings and averages the middle 4, rejecting up to 2 low spikes and 2 high spikes while cancelling 50 Hz and 60 Hz AC ripple across quadrature phases. Safety state evaluation runs every `WATER_CHECK_MS = 100UL` (10 Hz).

### 4.1 Trip thresholds

Thresholds are RAM-only variables (`outPumpStopAdc`,
`waterDryThreshold`, `inPumpStopAdc`, `leakThreshold`) so the Pi can change
them at runtime via `THRESH:...` (see §9). Trip-only: no recover deadbands
(the water fills too fast for a deadband). They are not stored in EEPROM:
on reboot the master forgets them and returns to the boot defaults below.
The Pi re-sends its constants on every serial connect and whenever the
master's reported values drift (see `04-backend-web-control.md`).

| Variable | Boot default | Meaning |
|---|---|---|
| `outPumpStopAdc` | `385` | Trips `waterCriticalLow` (`<= 385`): hard-stops Pump 2 (`D7`) and cuts Heater (`D5`) |
| `waterDryThreshold` | `445` | Trips `waterDepleted` (`<= 445`): throttles Pump 2 to `DRY_OUT_PUMP_PWM` (`100`) |
| `inPumpStopAdc` | `535` | Trips `inletWaterFull` (`>= 535`): hard-stops Pump 1 (`D3`) to prevent overflow |
| `leakThreshold` | `200` | Wet-fault level for the optional `A8` leak probe |

### 4.2 Asymmetric Fast-Trip / Leaky-Bucket Recovery Debouncing

All three water-level safety flags (`waterCriticalLow`, `waterDepleted`, `inletWaterFull`) are updated every `100 ms` via `updateLowTripFlag()` and `updateHighTripFlag()` with a single trip threshold per flag:

- **Fast Trip (`WATER_TRIP_LIMIT = 5`, `0.5 s`)**: 5 checks at `100 ms` beyond the trip threshold set the flag `true` and preload its counter to `WATER_RECOVER_LIMIT` (`15`). While untripped, a non-fault reading decrements the counter by 1 rather than zeroing it immediately so noisy fault signals still trip reliably.
- **Leaky-Bucket Recovery (`WATER_RECOVER_LIMIT = 15`, `1.5 s`)**: While tripped, each safe check past the threshold decrements the counter by 1 (`1.5 s` continuous safe readings clear the flag). If a noisy sample touches the fault side during recovery, the counter steps back by `+2` (capped at `15`) instead of resetting all the way to `15`, preventing a single boundary glitch from leaving the state permanently stuck while still blocking brief false glitches during genuine dry/full conditions.
- **Boot**: `setup()` prefills all 8 slots of `waterRing[]` with an initial `readAdcSample(WATER_SENSOR_PIN)` reading and initializes `waterCriticalLow`, `waterDepleted`, and `inletWaterFull` immediately, preloading any tripped flag's recovery counter to `WATER_RECOVER_LIMIT`.
- **Opposite-Extreme Mutual Exclusion**: To prevent both circulation pumps from locking each other out simultaneously when the water level swings between `inPumpStopAdc` (`>= 535`) and `waterDryThreshold` (`<= 445`) or `outPumpStopAdc` (`<= 385`) faster than the recovery window, an active `waterCriticalLow` or `waterDepleted` flag immediately clears `inletWaterFull` (`inletFullCounter = 0`) when `inPumpStopAdc > waterDryThreshold`, and an active `inletWaterFull` flag immediately clears `waterCriticalLow` (`waterCritCounter = 0`) and `waterDepleted` (`waterFaultCounter = 0`).

### 4.3 Dual Magnetic Float Switches (`D51` High / `D50` Low)

Controlled at compile time by `#define ENABLE_FLOAT_SENSORS 1` (set to `0` to fall back to `A9` analog only). Both 2-wire passive reed float switches are wired between their pin and `GND` with internal `INPUT_PULLUP` and debounced over `FLOAT_DEBOUNCE_MS = 50UL` via `updateFloatPin()` / `evaluateFloatState()`:

| `D50` (Long / Low) | `D51` (Short / High) | `float_state` | `floatHighTripped` | `floatLowTripped` | `floatAnomaly` | Effect |
|---|---|---|---|---|---|---|
| `HIGH` | `LOW` | `NORMAL` | `0` | `0` | `0` | Normal (analog `A9` thresholds active) |
| `HIGH` | `HIGH` | `FULL` | `1` | `0` | `0` | Stops Pump 1 (`D3`, IN) |
| `LOW` | `LOW` | `EMPTY` | `0` | `1` | `0` | Stops Heater (`D5`) and Pump 2 (`D7`, OUT) |
| `LOW` | `HIGH` | `ANOMALY` | `1` | `1` | `1` | Stops Heater (`D5`), Pump 1 (`D3`), and Pump 2 (`D7`) |

- **`D51` (High limit)** is fail-safe: an open or unplugged wire is pulled `HIGH`, tripping `FULL` and stopping Pump 1.
- **`D50` (Low limit)** trips `EMPTY` on `LOW`. Note that with `ANALOG_WATER_VISUAL_ONLY == 1`, `A9` no longer acts as a backup dry-run cutoff if `D50` is physically unplugged (`HIGH`).
- Because opposite-extreme mutual exclusion (§4.2) acts only on the `A9` analog flags, a float `ANOMALY` (`D50 LOW && D51 HIGH`) is never cleared and keeps Heater, Pump 1, and Pump 2 stopped until resolved.

### 4.4 Optional Pump Leak Detection Probe (`A8`)

- Controlled at compile time by `#define ENABLE_LEAK_SENSOR 0`.
- When `ENABLE_LEAK_SENSOR == 0` (default when only the single `A9` water presence sensor is connected), `A8` is not sampled (`leakRaw = -1`, `pumpLeakDetected = false`, `leakFaultCounter = 0`). Sampling an unconnected `A8` pin immediately after `A9` would otherwise retain sample-and-hold charge and report a false leak.
- When `ENABLE_LEAK_SENSOR == 1`, `WATER_FAULT_LIMIT = 10` consecutive `100 ms` checks (`1.0 s`) at or above `leakThreshold` (`200`) set `pumpLeakDetected = true`, and 10 consecutive checks below `leakThreshold` clear it.

## 5. Automatic Pump Interlocks

When `ANALOG_WATER_VISUAL_ONLY == 1` (default), `loop()` drives the interlocks solely from the debounced `D50`/`D51` float switches while `A9` remains purely visual telemetry (setting `ANALOG_WATER_VISUAL_ONLY 0` restores 3-sensor OR-cutoff arbitration with `A9`):

```cpp
#if ANALOG_WATER_VISUAL_ONLY
bool effectiveWaterCrit = floatLowTripped;   // D50 == LOW (EMPTY / ANOMALY)
bool effectiveWaterLow  = floatLowTripped;   // No A9 low-water PWM throttle
bool effectiveWaterFull = floatHighTripped;  // D51 == HIGH (FULL / ANOMALY)
#else
bool effectiveWaterCrit = waterCriticalLow || floatLowTripped;
bool effectiveWaterLow  = waterDepleted || effectiveWaterCrit;
bool effectiveWaterFull = inletWaterFull || floatHighTripped;
#endif

bool inletLevelOk   = !effectiveWaterFull;
bool outletLevelOk  = !effectiveWaterCrit;
bool heaterWaterLow = effectiveWaterCrit;
```

When `!inletLevelOk`, Pump 1 (`D3`) ramps down via `slewMosfet(..., false)` (3-second soft stop). Likewise, when `!outletLevelOk`, Pump 2 (`D7`) ramps down. Pump `FORCE OFF` instead cuts immediately via `resetMosfetOff()`. `MODE_OFF`/leak still call `forceAllOff()` (immediate).

AUTO behaviour with `currentMode == MODE_AUTO` and no leak (boot defaults shown; thresholds are Pi-settable, see §4.1; each flag uses one trip threshold):

| Debounced State | ADC Trip | Pump 1 (`D3`, IN) | Pump 2 (`D7`, OUT) | Heater (`D5`) |
|---|---|---|---|---|
| `inletWaterFull` | Trips `>= 535` | **ramped off (`0` PWM over 3 s)** | on, `200` PWM | allowed |
| Normal band | Between thresholds | on, `200` PWM | on, `200` PWM | allowed |
| `waterDepleted` | Trips `<= 445` | on, `200` PWM | throttled, `100` PWM (`DRY_OUT_PUMP_PWM`) | allowed |
| `waterCriticalLow` | Trips `<= 385` | on, `200` PWM | **ramped off (`0` PWM over 3 s)** | **hard off** |

Override interaction:

| Override | Pump 1 (`D3`) | Pump 2 (`D7`) |
|---|---|---|
| `0` AUTO | `inletLevelOk`, PWM `<= 200`; interlock stop ramps down | `outletLevelOk`, PWM `200` or `100`; interlock stop ramps down |
| `1` FORCE ON | naive on, PWM `<= 255` (`maxPwm`), ignores water levels | naive on, PWM `<= 255` (`maxPwm`), ignores water levels |
| `2` FORCE OFF | immediate `0` (`resetMosfetOff`) | immediate `0` (`resetMosfetOff`) |

`FORCE ON` is debug-only: naively on/off, it ignores `inletWaterFull`,
`waterCriticalLow` and the `waterDepleted` throttle so the pump can be
tested regardless of the water level. It still bypasses the `200` PWM
cap (runs to `maxPwm`). It does not bypass the master kills in §6
(`MODE_OFF` or a detected leak still call `forceAllOff()`). For
production use `AUTO` or `OFF`; do not rely on `FORCE ON` for safety.

## 6. Mode and Safety Cutoffs

`loop()` evaluates one gate before any actuator work:

```cpp
if (currentMode == MODE_OFF || pumpLeakDetected) {
  forceAllOff();   // heater, both pumps, stirrer forced to 0
}
```

Heater logic inside `MODE_AUTO`:

1. `overTempCeiling` (`waterTemp >= MAX_WATER_BATH_TEMP`, `50.0 °C`), `heaterWaterLow` (`waterCriticalLow == true`, tripped at `<= outPumpStopAdc` in `0.5 s` and cleared after `1.5 s` past the threshold), or `heaterOverride == 2` → heater off. These three win over every other case, including `HEATER_ON`.
2. `heaterOverride == 1` → heater on, subject to the block above.
3. `heaterOverride == 0` (AUTO) → off while `bathSensorOk` or `slaveActive` is false; otherwise hysteresis on the average bottle temperature: on below `targetBottleTemp - bottleHysteresis`, off at or above `targetBottleTemp`.

`targetBottleTemp` (`20.0`–`50.0` °C) and `bottleHysteresis` (`0.1`–`5.0` °C) are set by the `TEMP:` command. The heater is driven from the *bottle* average reported by the slave; the bath sensor supplies only the `50 °C` ceiling and the health gate. The heater is the only actuator that reads `bathSensorOk` or `slaveActive`.

## 7. Unified 3-Channel MOSFET PWM Ramping and `0–255` Debit Control

All 3 MOSFET channels (`pump1Mosfet` on `D3`, `pump2Mosfet` on `D7`, and `stirMosfet` on `D4`) use the `MosfetChannel` struct and:

```cpp
void slewMosfet(MosfetChannel &ch, bool wantOn, unsigned long now,
                uint8_t pwmLimit = 255U, uint8_t onPwm = 255U);
```

- Target selection: `desiredPwm = ch.maxPwm`, then clamped by `pwmLimit`, then by `onPwm`; the target is `desiredPwm` when `wantOn`, else `0`.
- `STIR_RAMP_MS = 3000UL`: 3-second soft-start and soft-stop linear ramp between the current PWM and the target.
- Whenever the target changes, `slewMosfet` records `ch.rampOriginPwm = ch.currentPwm` and `ch.rampOriginMs = now`, then interpolates toward the target over `3000 ms`. Once `elapsed >= STIR_RAMP_MS`, `slewMosfet` clamps directly to `ch.targetPwm` and returns early so `elapsed * refSpan` never overflows 32-bit `unsigned long` during multi-hour steady holds. A target change mid-ramp restarts the ramp from the instantaneous PWM.
- For the stirrer (`D4`), `slewMosfet` is used across all operating modes:
  - `stirMode == 0` (`OFF`): 3-second ramp down to `0`.
  - `stirMode == 1` (`CONSTANT ON`): 3-second ramp up to `stirMosfet.maxPwm`.
  - `stirMode == 2` (`PULSE INTERVAL`): 3-second ramp up at the start of each pulse window and 3-second ramp down before the pulse window ends.
  - `stirMode == 3` (`TIMED RUN`): 3-second ramp up, continuous hold at `stirMosfet.maxPwm`, and 3-second ramp down at the end of the timed duration, after which `stirMode` returns to `0`.
- For Pump 1 (`D3`) and Pump 2 (`D7`), `slewMosfet` ramps each pump over 3 seconds to the target described in section 5 and ramps down to `0` over 3 seconds when an interlock switches it off. `FORCE OFF` instead cuts immediately via `resetMosfetOff()`.

## 8. Slave UART Polling, Validation, and Watchdog (`Serial1`)

A 4-bottle slave JSON line is ~340 bytes at 9600 baud (~350 ms on the wire), while the AVR `HardwareSerial` RX ring buffer is 64 bytes (~66 ms at 9600 baud). To prevent `Serial1` buffer overflows during DS18B20 1-Wire conversions, 16-sample ADC bursts, or USB status serializations:

- **Frequent `Serial1` Draining (`pollSlaveSerial(now)`)**: `loop()` calls `pollSlaveSerial(now)` at the start of the loop, immediately after `bathSensor.getTempCByIndex(0)`, after the `100 ms` water-check block, and both before and after `sendTelemetryStatus()` serialization so `Serial1` never overflows at 2 Hz `STATUS` polling. `slaveRxBuffer.reserve(512)` is pre-allocated in `setup()` to prevent AVR heap fragmentation.
- **Pre-Forwarding JSON & Schema Validation (`isValidBottleObject`)**: When a newline arrives on `Serial1`, `pollSlaveSerial` extracts the `{...}` substring and runs `deserializeJson(doc, cleanJson)` **before** forwarding anything to the Raspberry Pi. If `doc["bottles"]` is present, every element must pass `isValidBottleObject()` (`id` integer in `1..4`, no duplicate IDs in the array, and non-null `temp`, `ph`, `methane`, `co2`, and `press` fields). Truncated or corrupted packets (such as UART byte-drop splices producing invalid IDs or missing fields) are discarded instead of forwarded to the Pi.
- **Non-Blocking USB Command Reception (`usbRxBuffer`)**: `Serial` is drained character-by-character into `usbRxBuffer` (reserved to 128 bytes, capped at `USB_RX_MAX_LEN = 96`) and dispatched via `handleUsbCommand(usbRxBuffer, now)` on `\n`, avoiding `Serial.readStringUntil('\n')` blocking stalls.
- **Hardware Watchdog (`WDTO_4S`)**: `setup()` disables any residual watchdog early (`wdt_disable()`) and enables a 4-second hardware watchdog (`wdt_enable(WDTO_4S)`) at the end of initialization. `loop()` feeds the watchdog (`wdt_reset()`) on every iteration so any EMI/brownout lockup when switching inductive loads automatically resets the MCU into safe boot defaults (`forceAllOff()`).

## 9. Raspberry Pi USB Serial Protocol

Commands are newline-terminated ASCII strings received on `Serial` (115200 baud):

- `STATUS`: Emits a `{"type":"master_status", ...}` JSON line containing:
  - `water_temp`, `bottle_temp_avg`, `target_temp`, `hysteresis`, `system_mode`
  - `heater`, `pump` (combined `pump1 || pump2`), `pump1`, `pump2`, `stirrer`
  - `heater_mode`, `pump_mode`, `pump1_mode`, `pump2_mode`, `stir_mode`, `stir_int_min`, `stir_pulse_sec`, `stir_timed_min`, `stir_rem_sec`
  - `pwm_d3`, `pwm_d7`, `pwm_d4` (configured `0`–`255` target PWM ceilings for `D3`, `D7`, `D4`)
  - `out_d3`, `out_d7`, `out_d4` (instantaneous `0`–`255` PWM output values for `D3`, `D7`, `D4`)
  - `water_low`, `water_crit`, `water_full`, `water_adc`, `water_thr`, `out_stop_thr`, `in_stop_thr`, `analog_visual_only` (effective interlock flags driven solely by `D50`/`D51` when `analog_visual_only == 1`, plus live visual-only `A9` `0`–`1023` ADC)
  - `float_enabled`, `float_high`, `float_low`, `float_anomaly`, `float_state` (`"NORMAL"`, `"FULL"`, `"EMPTY"`, or `"ANOMALY"` from `D50`/`D51`)
  - `leak_enabled`, `pump_leak`, `leak_adc`, `leak_thr` (optional pump leak sensor on `A8`; `leak_enabled = 0`, `pump_leak = 0`, `leak_adc = -1` when disabled)
- `MODE_AUTO` / `MODE_OFF`: Switches master system mode. `MODE_AUTO` does not change any override, so the pumps and heater stay in `FORCE OFF` until the matching `*_AUTO` command arrives. `MODE_OFF` calls `forceAllOff()`.
- `HEATER_AUTO` / `HEATER_ON` / `HEATER_OFF`: Sets heater override mode (`0`, `1`, `2`). `HEATER_OFF` also drives the heater low immediately.
- `PUMP1_AUTO` / `PUMP1_ON` / `PUMP1_OFF`: Sets Pump 1 (`Pin D3`) override mode (`0`, `1`, `2`).
- `PUMP2_AUTO` / `PUMP2_ON` / `PUMP2_OFF`: Sets Pump 2 (`Pin D7`) override mode (`0`, `1`, `2`).
- `PUMP_AUTO` / `PUMP_ON` / `PUMP_OFF`: Sets both Pump 1 and Pump 2 override modes simultaneously.
- `PWM:<D3|D7|D4>:<0-255>`: Sets the target PWM ceiling (`0`–`255`) for `Pin D3` (Pump 1), `Pin D7` (Pump 2), or `Pin D4` (Stirrer).
- `STIR:<mode>:<mins>:<secs>`: Configures stirrer mode (`0`–`3`), interval/timed minutes, and pulse duration seconds. Also resets `stirCycleStart`.
- `TEMP:<target>:<hysteresis>`: Updates `targetBottleTemp` (`20.0`–`50.0` °C) and `bottleHysteresis` (`0.1`–`5.0` °C).
- `THRESH:<out_stop>:<dry>:<in_stop>:<leak>` (example `THRESH:385:445:535:200`): Updates the four RAM-only water/leak thresholds (§4.1). All four values must be `0`–`1023`; otherwise the whole line is ignored. Applied atomically and effective on the next `100 ms` safety evaluation. Never written to EEPROM — the master forgets them on reboot. The Pi sends this on every serial connect from its module constants (or live `thresholds` dict) in `web_control.py`.

## 10. Known Gaps

- **A silent bottle slave stops AUTO heating.** `slaveActive` is false when no packet with a bottle temperature between 15 and 60 °C has arrived in the last 12 s, which leaves `bottle_temp_avg` at `-999` and the heater off in AUTO. Circulation is unaffected.
- **The `D6` switch cannot restore `AUTO`.** See section 3.
- **`pump_mode` mirrors Pump 1 only.** Use `pump1_mode` and `pump2_mode`; `pump_mode` duplicates `pump1_mode`.

---
Updated at 2026-12-09-14:58.

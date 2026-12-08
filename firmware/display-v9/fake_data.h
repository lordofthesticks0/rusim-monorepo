#pragma once

// Display model fed by real WT32 SENS frames. Legacy file/type names are kept
// for callers; no sensor readings or history are generated locally.

#include <Arduino.h>

#include "ui_config.h"

enum SensorId : uint8_t {
  S_CO2 = 0,  // ppm
  S_CH4,      // ppm
  S_PRESS,    // kPa
  S_PH,       // pH
  S_TEMP,     // degC
  S_COUNT = UI_SENSORS_PER_BOTTLE,
};

extern const char *const SENSOR_NAMES[S_COUNT];
extern const char *const SENSOR_UNITS[S_COUNT];

struct BottleFake {
  bool present;  // reported in the latest live sensor frame
  float sensor[S_COUNT];
  bool sensorNull[S_COUNT];  // true = WT32 failed to fetch this field this cycle
  // Measured history per sensor, oldest first; NAN = no sample (chart gap).
  // 5 x 24 floats per bottle, so all 24 capacity slots cost about 11.5 KB.
  float trend[S_COUNT][UI_TREND_PTS];
};

struct ClusterFake {
  bool online;
  BottleFake bottle[UI_BOTTLES_PER_CLUSTER];
};

struct AppState {
  bool loggedIn;  // portal auth succeeded; gates /control etc. before any run
  bool experimentRunning;
  uint32_t experimentStartMs;  // 0 when not running (used by home progress arc)
  int expNum;
  int durationH;
  float tempSetpointC;
  bool stirrerOn;  // display-only until the stirrer transport exists (backlog)
  bool pumpOn;     // display-only until the water pump transport exists (backlog)
  // True once the operator picked the experiment number (stepper or USB EXP).
  // The DB "next free id" suggestion never overrides it; cleared on run start.
  bool expNumUserSet;
  // True when the run was adopted from the WT32 after a display reboot, so the
  // start time (and therefore elapsed time) is not known on this display.
  bool runStartUnknown;
  bool postEnabled;
  float chamberTempC;  // NAN until a separate chamber measurement is available
  ClusterFake cluster[UI_CLUSTERS];
  char ipAddr[24];
  char lastHttp[72];
  char storageNote[72];
};

extern AppState g;

void fake_init();  // initializes controls; all measured values start unavailable
// Applies new SENS frames to node 0. Missing/invalid values and frames older
// than 90 s are unavailable, never replaced with synthetic values.
// Returns true when labels should refresh.
bool sens_apply_real();
// True while the applied WT32 sensor feed is live.
bool sens_real_active();
#if IS_DEBUG
// Debug-only override: populates node 0 (4 bottles + trends) and chamber temp
// with live-drifting synthetic values and bypasses the WT32 DB-ready gate.
// Off on boot; toggled from /control.
bool fake_override_active();
void fake_override_set(bool on);
uint32_t fake_override_age_ms();
#else
inline bool fake_override_active() { return false; }
inline void fake_override_set(bool on) { (void)on; }
inline uint32_t fake_override_age_ms() { return 0; }
#endif
// Every NULL field in every capacity slot (120 at boot). Diagnostics only.
int fake_null_count();
// NULL fields that count as alerts: only bottles on nodes that are online.
// Slots on offline nodes are "not connected", not faults. Drives the bell.
int fake_alarm_count();
int fake_alarm_count_node(int c);  // same rule, one node
int fake_bottle_null_count(int c, int b);
bool fake_any_null();
const char *fake_sensor_text(int c, int b, int s, char *out, size_t n);
// The reading alone, unit omitted ("38.2", "1.04", "--"). Used by the big
// number on the chamber detail tiles, where the unit sits in the caption.
const char *fake_sensor_value_text(int c, int b, int s, char *out, size_t n);

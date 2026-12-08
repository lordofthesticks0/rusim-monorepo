#include "fake_data.h"

#include <math.h>

#include "link_serial.h"
#include "metrics.h"

AppState g;

const char *const SENSOR_NAMES[S_COUNT] = {"CO2", "CH4", "Press", "pH", "Temp"};
const char *const SENSOR_UNITS[S_COUNT] = {"ppm", "ppm", "kPa", "", "C"};

static void clear_bottle(BottleFake &b) {
  b.present = false;
  for (int s = 0; s < S_COUNT; s++) {
    b.sensor[s] = NAN;
    b.sensorNull[s] = true;
    for (int i = 0; i < UI_TREND_PTS; i++) b.trend[s][i] = NAN;
  }
}

// The legacy Mega rig reports four bottles on node 0. All other slots stay
// unavailable; the configured database bottle count is not sensor presence.
static bool s_realSeen = false;
static bool s_staleShown = true;
static uint32_t s_lastSeq = 0;
static uint32_t s_trendMs = 0;      // millis() of the last trend shift
static bool s_trendSeen = false;    // false until the first trend point

#if IS_DEBUG
static bool s_fakeOverride = false;
static uint32_t s_fakeLastTickMs = 0;
static uint32_t s_fakeTrendMs = 0;
static uint32_t s_fakeRng = 0x5A17C3D1u;

// Per-bottle baselines for Node 1 (realistic rumen fermentation ranges).
static const float kFakeCo2Base[UI_BOTTLES_PER_CLUSTER] = {980.0f, 1060.0f, 1120.0f, 1020.0f};
static const float kFakeCh4Base[UI_BOTTLES_PER_CLUSTER] = {1920.0f, 2140.0f, 2280.0f, 2050.0f};
static const float kFakePressBase[UI_BOTTLES_PER_CLUSTER] = {1.06f, 1.12f, 1.09f, 1.15f};
static const float kFakePhBase[UI_BOTTLES_PER_CLUSTER] = {6.78f, 6.84f, 6.72f, 6.89f};
static const float kFakeTempOff[UI_BOTTLES_PER_CLUSTER] = {-0.15f, 0.10f, -0.05f, 0.20f};

static float fake_unit_rand() {
  uint32_t x = s_fakeRng;
  x ^= x << 13;
  x ^= x >> 17;
  x ^= x << 5;
  s_fakeRng = x;
  // Map to [-1.0, +1.0].
  return ((float)(x & 0xFFFFu) / 32767.5f) - 1.0f;
}

static float fake_clamp(float v, float lo, float hi) {
  if (v < lo) return lo;
  if (v > hi) return hi;
  return v;
}

static float fake_step_val(float cur, float target, float jitter, float lo, float hi) {
  // Mean-reverting random walk so values drift naturally without wandering off.
  const float pull = (target - cur) * 0.12f;
  return fake_clamp(cur + pull + fake_unit_rand() * jitter, lo, hi);
}

static void fake_override_seed() {
  s_fakeRng = 0x5A17C3D1u ^ (uint32_t)millis();
  if (s_fakeRng == 0) s_fakeRng = 0x5A17C3D1u;

  ClusterFake &cl = g.cluster[UI_REAL_CLUSTER];
  cl.online = true;
  for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) {
    BottleFake &bt = cl.bottle[b];
    bt.present = true;
    const float base[S_COUNT] = {
        kFakeCo2Base[b],
        kFakeCh4Base[b],
        kFakePressBase[b],
        kFakePhBase[b],
        g.tempSetpointC + kFakeTempOff[b],
    };
    const float amp[S_COUNT] = {35.0f, 65.0f, 0.04f, 0.05f, 0.22f};
    const float jit[S_COUNT] = {8.0f, 15.0f, 0.01f, 0.01f, 0.04f};
    for (int s = 0; s < S_COUNT; s++) {
      bt.sensorNull[s] = false;
      for (int i = 0; i < UI_TREND_PTS; i++) {
        const float phase = (float)i * 0.35f + (float)b * 1.1f + (float)s * 0.7f;
        bt.trend[s][i] = base[s] + sinf(phase) * amp[s] + fake_unit_rand() * jit[s];
      }
      bt.sensor[s] = bt.trend[s][UI_TREND_PTS - 1];
    }
  }
  g.chamberTempC = fake_clamp(g.tempSetpointC + 0.1f, 34.0f, 40.5f);
  const uint32_t now = millis();
  s_fakeLastTickMs = now;
  s_fakeTrendMs = now;
}

static void fake_override_step() {
  const uint32_t now = millis();
  const bool trendStep = (now - s_fakeTrendMs) >= UI_TREND_STEP_MS;
  ClusterFake &cl = g.cluster[UI_REAL_CLUSTER];
  cl.online = true;
  for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) {
    BottleFake &bt = cl.bottle[b];
    bt.present = true;
    bt.sensor[S_CO2] = fake_step_val(bt.sensor[S_CO2], kFakeCo2Base[b], 8.0f, 700.0f, 1500.0f);
    bt.sensor[S_CH4] = fake_step_val(bt.sensor[S_CH4], kFakeCh4Base[b], 15.0f, 1000.0f, 3500.0f);
    bt.sensor[S_PRESS] = fake_step_val(bt.sensor[S_PRESS], kFakePressBase[b], 0.01f, 0.80f, 1.50f);
    bt.sensor[S_PH] = fake_step_val(bt.sensor[S_PH], kFakePhBase[b], 0.01f, 6.20f, 7.40f);
    bt.sensor[S_TEMP] =
        fake_step_val(bt.sensor[S_TEMP], g.tempSetpointC + kFakeTempOff[b], 0.04f, 34.0f, 40.5f);
    for (int s = 0; s < S_COUNT; s++) {
      bt.sensorNull[s] = false;
      if (trendStep) {
        for (int i = 0; i < UI_TREND_PTS - 1; i++) bt.trend[s][i] = bt.trend[s][i + 1];
      }
      bt.trend[s][UI_TREND_PTS - 1] = bt.sensor[s];
    }
  }
  g.chamberTempC = fake_step_val(g.chamberTempC, g.tempSetpointC + 0.1f, 0.03f, 34.0f, 40.5f);
  s_fakeLastTickMs = now;
  if (trendStep) s_fakeTrendMs = now;
}

bool fake_override_active() { return s_fakeOverride; }

uint32_t fake_override_age_ms() {
  if (!s_fakeOverride) return 0;
  return millis() - s_fakeLastTickMs;
}

void fake_override_set(bool on) {
  if (s_fakeOverride == on) return;
  s_fakeOverride = on;
  if (on) {
    fake_override_seed();
    Serial.println("[DEBUG] data override ON");
  } else {
    ClusterFake &cl = g.cluster[UI_REAL_CLUSTER];
    cl.online = false;
    for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) clear_bottle(cl.bottle[b]);
    g.chamberTempC = NAN;
    s_realSeen = false;
    s_staleShown = true;
    s_lastSeq = 0;
    s_trendSeen = false;
    Serial.println("[DEBUG] data override OFF");
    sens_apply_real();
  }
}
#endif

bool sens_apply_real() {
#if IS_DEBUG
  if (s_fakeOverride) {
    fake_override_step();
    return true;
  }
#endif
  LinkSensFrame f;
  int32_t ageMs = link_serial_get_sens(&f);
  ClusterFake &cl = g.cluster[UI_REAL_CLUSTER];

  if (ageMs < 0 || (uint32_t)ageMs > UI_SENS_STALE_MS) {
    if (s_staleShown) return false;
    s_staleShown = true;
    s_trendSeen = false;
    cl.online = false;
    for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) clear_bottle(cl.bottle[b]);
    Serial.println("[SENS] unavailable: node 0 values cleared");
    return true;
  }

  if (!s_staleShown && s_realSeen && s_lastSeq == f.seq) return false;
  s_staleShown = false;
  s_lastSeq = f.seq;
  met_sens_applied(f.seq);

  // Frames arrive every ~5 s but the trend advances every UI_TREND_STEP_MS.
  // Between steps the newest slot is overwritten, so the chart's right edge
  // always shows the live value without compressing the time window.
  const bool trendStep = !s_trendSeen || (millis() - s_trendMs) >= UI_TREND_STEP_MS;
  bool anyPresent = false;
  for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) {
    BottleFake &bt = cl.bottle[b];
    if (b >= LINK_SENS_BOTTLES) {  // slot the link can never report
      clear_bottle(bt);
      continue;
    }
    // A bottle missing from one frame is stored as NULL for that frame only.
    // Its trend history is kept, and the gap shows as a missing chart point,
    // exactly like a single "nan" sensor value.
    const bool have = f.present[b];
    bt.present = have;
    if (have) anyPresent = true;
    for (int s = 0; s < S_COUNT; s++) {
      float v = have ? f.value[b][s] : NAN;
      bt.sensorNull[s] = !isfinite(v);
      bt.sensor[s] = bt.sensorNull[s] ? NAN : v;
      // Every sensor keeps its own trend, so the detail screen can chart any of
      // them. A NULL field moves in as a gap, never as an interpolated value.
      if (trendStep) {
        for (int i = 0; i < UI_TREND_PTS - 1; i++) bt.trend[s][i] = bt.trend[s][i + 1];
      }
      bt.trend[s][UI_TREND_PTS - 1] = bt.sensor[s];
    }
  }
  if (trendStep) {
    s_trendSeen = true;
    s_trendMs = millis();
  }
  cl.online = anyPresent;
  if (!s_realSeen) Serial.println("[SENS] real WT32 feed active");
  s_realSeen = true;
  return true;
}

void fake_init() {
  s_realSeen = false;
  s_staleShown = true;
  s_lastSeq = 0;
  s_trendSeen = false;
#if IS_DEBUG
  s_fakeOverride = false;
  s_fakeLastTickMs = 0;
  s_fakeTrendMs = 0;
#endif
  g.loggedIn = false;
  g.experimentRunning = false;
  g.experimentStartMs = 0;
  g.expNum = 0;
  g.durationH = UI_DURATION_DEFAULT_H;
  g.tempSetpointC = UI_TEMP_DEFAULT_C;
  g.stirrerOn = false;
  g.pumpOn = false;
  g.expNumUserSet = false;
  g.runStartUnknown = false;
  g.postEnabled = true;
  // SENS contains bottle temperatures, not a separate chamber measurement.
  g.chamberTempC = NAN;
  snprintf(g.ipAddr, sizeof(g.ipAddr), "--");
  snprintf(g.lastHttp, sizeof(g.lastHttp), "No upload acknowledged");
  snprintf(g.storageNote, sizeof(g.storageNote), "No local log; dashboard only");

  for (int c = 0; c < UI_CLUSTERS; c++) {
    ClusterFake &cl = g.cluster[c];
    cl.online = false;
    for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) clear_bottle(cl.bottle[b]);
  }
}

bool sens_real_active() { return s_realSeen && !s_staleShown; }

int fake_null_count() {
  int n = 0;
  for (int c = 0; c < UI_CLUSTERS; c++)
    for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++)
      for (int s = 0; s < S_COUNT; s++)
        if (g.cluster[c].bottle[b].sensorNull[s]) n++;
  return n;
}

bool fake_any_null() { return fake_null_count() > 0; }

int fake_bottle_null_count(int c, int b) {
  int n = 0;
  for (int s = 0; s < S_COUNT; s++)
    if (g.cluster[c].bottle[b].sensorNull[s]) n++;
  return n;
}

int fake_alarm_count_node(int c) {
  if (!g.cluster[c].online) return 0;
  int n = 0;
  for (int b = 0; b < UI_BOTTLES_PER_CLUSTER; b++) n += fake_bottle_null_count(c, b);
  return n;
}

int fake_alarm_count() {
  int n = 0;
  for (int c = 0; c < UI_CLUSTERS; c++) n += fake_alarm_count_node(c);
  return n;
}

const char *fake_sensor_value_text(int c, int b, int s, char *out, size_t n) {
  const BottleFake &bt = g.cluster[c].bottle[b];
  if (bt.sensorNull[s] || !isfinite(bt.sensor[s])) {
    snprintf(out, n, "--");
    return out;
  }
  const float v = bt.sensor[s];
  switch (s) {
    case S_CO2:
    case S_CH4:
      snprintf(out, n, "%.0f", v);
      break;
    case S_PRESS:
      snprintf(out, n, "%.2f", v);
      break;
    case S_PH:
      snprintf(out, n, "%.2f", v);
      break;
    default:
      snprintf(out, n, "%.1f", v);
      break;
  }
  return out;
}

const char *fake_sensor_text(int c, int b, int s, char *out, size_t n) {
  if (g.cluster[c].bottle[b].sensorNull[s]) {
    snprintf(out, n, "-- NULL");
    return out;
  }
  char v[16];
  fake_sensor_value_text(c, b, s, v, sizeof(v));
  // pH carries no unit, so no trailing space is appended for it.
  if (SENSOR_UNITS[s][0] == '\0') {
    snprintf(out, n, "%s", v);
  } else {
    snprintf(out, n, "%s %s", v, SENSOR_UNITS[s]);
  }
  return out;
}

# SPEC: RuSim presentation film

```text
GOAL:    An examiner who has never seen the rig can name the five sensors, follow one reading
         from the bottle to a phone, and has watched every part of the system work.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, MP4. Indonesian on every line the film adds; the
         apps' own UI stays English. Sound effects only; the team records the voice-over
         from NASKAH.md (120 wpm). No music.
TIME:    575.5 s x 30 = 17 265 frames.
WORDS:   the narration lives only in NASKAH.md and every on-screen text only in
         TEKS-LAYAR.md, with its time. Nothing else is written on screen. No on-screen
         phrase is spoken word for word; `python3 tools/check-teks.py` must report
         0 problems after any edit to either file.
```

## Structure

| # | Scene (file) | Root time | Frames | Content |
|---|---|---|---|---|
| 1 | `compositions/latar.html` | 0–45 | 0–1350 | Latar belakang |
| 2 | `compositions/judul.html` | 45–53 | 1350–1590 | Title card |
| 3 | `compositions/tujuan.html` | 53–88 | 1590–2640 | Tujuan dan fungsi |
| 4 | `compositions/alur.html` | 88–133 | 2640–3990 | Penjelasan singkat: the route |
| 5 | `compositions/implementasi.html` | 133–223 | 3990–6690 | Implementasi sistem |
| 6 | `<video>` `assets/demo/display-id.mp4` | 223–399.5 | 6690–11985 | Display demo, whole (176.5 s) |
| 7 | `<video>` `assets/demo/dash-id.mp4` | 399.5–521.5 | 11985–15645 | Desktop dashboard, 0–122 s |
| 8 | `<video>` `assets/demo/phone-id.mp4` | 521.5–541.9 | 15645–16257 | Phone, 16.0–36.4 s |
| 9 | `<video>` `assets/demo/phone-id.mp4` | 541.9–561.5 | 16257–16845 | Phone, 122.0–141.6 s (last caption, zoom through the mark, Indonesian QR end card) |
| 10 | `compositions/kredit.html` | 561.5–575.5 | 16845–17265 | Credits |

### Where the demo videos come from

- `display-id.mp4`: the fframes project (`video-demo/src/lib.rs`) with a language switch;
  English stays the default, so `out.mp4` and its render command are unchanged.
- `dash-id.mp4`, `phone-id.mp4`: Indonesian copies of the two dashboard films. Each English
  project is copied whole into `sources/dash-id/` and `sources/phone-id/` (index, compositions,
  assets; not `capture/`, `renders/` or caches), its captions and end-card variables are
  translated there, and it is rendered by directory. The English projects are not touched.
  Rendered at CRF 10 so the second encode loses nothing visible.
- Every demo `<video>` keeps its own effects (`data-has-audio="true"`).

## LOOK

The dashboard's own system, so the hand-built scenes and the demos read as one film.

- **Ground** `#f7f7f5` flat, no texture, no grain, no vignette. **Surface** `#ffffff` with a
  1 px `#e3e3de` border and 6 px radius (the dashboard card). **Ink** `#000000`. **Muted**
  `#666662`. **Rule** `#e3e3de`.
- **Accent** `#2563eb`, only on: the travelling pH tag and the route line it is on (scene 4),
  the active sensor ring (scene 3), and the QR line (end card, from the source). Never on
  titles.
- **Type:** Chivo variable (the dashboard font, `assets/fonts/`). Section title 72 px, weight
  600, tracking -0.02 em. Body line 40 px, weight 500. Labels 32 px, weight 500. Part numbers
  in Chivo Mono 28 px, normal case. Nothing under 28 px.
- **Medium:** the team's photographs and the real UI. Photos are full-bleed (1600 px sources)
  or framed (the 615–720 px proposal photos at no more than 1.5x: 1000 px wide, 10 px radius,
  1 px border). One line drawing style for diagrams: 3 px ink strokes, white cards, arrows
  with 12 px heads.
- **Labels on photos:** a white card with the 1 px border, a 2 px ink leader line ending in an
  8 px dot on the part it names.
- **Depth:** none. No drop shadows, no blur behind cards.

## OBJECTS

- **Bottle**: the team's photos, never an icon. In scene 3 a line drawing traced from the
  team's sensor diagram: a 250 mL bottle, liquid fill `#f2c98a` at 60%, two probes (pH blue
  `#1e88c8`, temperature black) entering through the lid, a gas chamber box above with three
  sensor chips.
- **Rumen**: the cow digestive-system figure (`rumen.jpg`, proposal Gambar 1.1, 447 x 324),
  framed at 1.5x; its English labels covered by patches in the figure's own colours (ground
  `#f7f7f5` inside the organs, cream `#fdfef0` on the body); the rumen outlined in
  the accent, 3 px.
- **Commercial tools**: `rusitec.jpg` (401 x 300) and `ankom.jpg` (279 x 320), framed side by
  side on the ground, each 420 px tall. Names only, no prices.
- **Node, WT32, Display, Database, Dashboard**: white cards (route boxes 300 x 150 px) with
  the name at 32 px and the part at 28 px mono. The display card holds the real
  `ui-02-home.png`; the dashboard card holds a real dashboard screenshot.
- **pH tag**: accent pill-free rectangle, 4 px radius, white text 30 px "pH 6,30".

## MOTION

- Enter: `power3.out`, 15 frames. Move: `power2.inOut`, 30–54 frames. Exit: `power2.in`,
  10 frames. Camera on photos: `sine.inOut` scale creep 1.00 → 1.06 across the hold, with
  pans as `power2.inOut` 45 frames.
- Section title: wiped in left to right with `clip-path` (14 frames), held 66 frames,
  wiped out (10 frames). Bottom-left at x 96, y 860–932, over a white band 1 px bordered.
- Labels: the leader line draws (12 frames, `stroke-dashoffset`), then the card wipes in
  (9 frames). Lines are revealed when the voice names them (NASKAH.md times).
- Route (scene 4): each link draws in 18 frames; the pH tag hops along it in 30 frames.
- Counts (scene 3): 1 → 4 → 24 are shown by the bottles themselves (one bottle, then three more
  one at a time, then five more nodes), not by numerals: TEKS-LAYAR.md lists no number text.
- One hero move per shot; secondary moves start 4–6 frames later and travel 50–70% as far.

## SHOTS

| Time | Shot | Hero move | Reads | Sound | Hand-off |
|---|---|---|---|---|---|
| 0–8 | Node in bath (`bath.jpg`) full-bleed | push 1.00 → 1.12 toward the left pH probe | "Latar belakang" 1.5–4.0 | – | whoosh, cut |
| 8–20 | `rumen.jpg`, framed | rumen outline draws at 10.5; formulas rise out of the rumen | VFA 13.5, CH₄ 16.0, CO₂ 17.0 | tap per label | photo swaps |
| 20–30 | `invitro.jpg` (proposal Gambar 1.3), framed 1000 px | creep | "anaerob" 25.0 on a bottle | tap | whoosh |
| 30–38 | `rusitec.jpg` and `ankom.jpg`, side by side | the second slides in beside the first at 33.0 | RUSITEC 32.0, ANKOM RF 33.5 | tap x2 | cut |
| 38–45 | `prototipe.jpg` (Gambar 1.4), framed | creep | "Raspberry Pi 3B · Linux · Chromium" 40.0 | whoosh in | whoosh |
| 45–53 | Title card | RuSim mark carried in, title lines wipe | title, team, prodi, Unpad emblem | swell, peak at 45.6 (no whoosh at 45: the swell covers the cut) | the mark leaves, bottle drawing starts |
| 53–59 | Bottle line drawing builds | strokes draw | "Tujuan dan fungsi" | – | |
| 59–70 | Bottle, sensors | five rings land on the five parts (liquid and gas zones shown by drawing, not words) | pH · E201C, Suhu · DS18B20, CO₂ · MH-Z19C, CH₄ · TGS2611, Tekanan · MPS20N0040D | tap x5 | bottle shrinks |
| 70–79 | 1 → 4 bottles (one node) → 6 nodes | grid of six node boxes, four bottles each | "Node 1" … "Node 6" | tap x3 | grid collapses to a line |
| 79–88 | Line splits | to the display UI still (left) and a dashboard screenshot (right) | none | tap x2 | the bottle becomes the route start |
| 88–133 | Route, left to right | pH tag hops: bottle → node → WT32 → display / Supabase → dashboard | pH 6,30; ATmega2560; WT32-ETH01; UART 9600; ESP32-S3; rusim-line; HTTPS; Supabase; Dashboard (times in TEKS-LAYAR.md) | tap per box, whoosh on the HTTPS hop | camera pulls back to the whole route |
| 133–148 | `bath.jpg` full-bleed | push from the box down to the bottles | "Implementasi sistem" | whoosh in | cut |
| 148–158 | `probes.jpg` full-bleed | creep | E201C, DS18B20 | taps | |
| 158–168 | `sensor-diagram.jpg` (team's figure), cropped to its drawing (964 x 667) and framed at 1.2x (1157 x 800; 1500 px wide would not fit the height) | highlight boxes move gas sensor to gas sensor | its own labels | taps | |
| 168–180 | WT32 card with an RJ45 jack, the display's QR screen (`ui-01-setup.png`), a phone | QR → phone link draws | WT32-ETH01, RJ45, "halaman login WT32" (placeholder on the phone) | taps | |
| 180–188 | Queue | rows stack while the link is cut (red dash), then fly out when it heals | RAM | tap, whoosh | |
| 188–200 | Cloud | the route's right half returns with the stack labels | Supabase · PostgreSQL, React + TypeScript · Vite, Netlify | taps | |
| 200–223 | `bench.jpg` full-bleed | creep, then 1.0 → 4.3 push into the display screen from 218.0 (4.3 is what makes the 456 px screen fill the 1920 px frame) | "Sunton ESP32-8048S050C · 800 × 480", "LVGL 9.6"; "Demonstrasi sistem" 219.5–222.8 | whoosh at 221.8 | the screen fills the frame; cut to the display demo |
| 223–399.5 | Display demo | – | its own Indonesian captions | its own effects | cut |
| 399.5–521.5 | Desktop dashboard 0–122 | – | its own captions | its own | whoosh, cut to the phone |
| 521.5–541.9 | Phone 16.0–36.4 | – | – | its own | whoosh, cut |
| 541.9–561.5 | Phone 122.0–141.6 | – | last caption, zoom through the mark, QR card | its own | cut |
| 561.5–575.5 | Credits | lines wipe in one block at a time | team, supervisors, prodi (no "Terima kasih": the voice says it) | taps | hold to the end |

## BANNED

The defaults in the skill's list, plus for this film:

- bullet slides, three cards in a row, KPI grids;
- numbered "01 / 02" chapter labels, small monospace caps labels (mono only for part numbers);
- icons standing in for the rig, the bottle or the display: the photos and the real UI exist;
- any text that repeats the narration word for word, and any text not listed in TEKS-LAYAR.md;
- glow, drop shadows, gradients;
- every element fading and sliding up: labels wipe, lines draw, counts tick;
- the logo docked in a corner;
- prices, a conclusion, or anything from the proposal's design that was not built.

## QA

| Frame (s) | Must show |
|---|---|
| 0 | The bath photo, not black, no title yet |
| 3.0 | "Latar belakang" fully in, readable over the photo |
| 17.5 | Rumen outlined, VFA, CH₄ and CO₂ in, no English label visible |
| 34.0 | Both commercial photos with their names |
| 49.0 | Full title card: title, both names with NPM, prodi line, emblem |
| 68.0 | All five sensor labels on the bottle, none overlapping |
| 78.0 | Six node boxes, four bottles each |
| 131.0 | The whole route, every box and link label, pH tag on the dashboard |
| 165.0 | Highlight on a gas sensor in the team's diagram |
| 185.0 | Queue rows visible, link cut |
| 222.5 | The display screen filling the frame, "Demonstrasi sistem" readable |
| 230.0 | Display demo with an Indonesian caption |
| 430.0 | Desktop dashboard with an Indonesian caption |
| 530.0 | Phone layout |
| 558.0 | QR card, Indonesian label, QR fully drawn |
| 570.0 | Credits complete |

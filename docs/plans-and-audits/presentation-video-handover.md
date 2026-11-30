# Handover: RuSim presentation video (`video-demo/hyperframes-presentasi/`)

Scope: a working plan for the next agent session. It records what the team asked for, every
decision taken with them, the facts already found, what is done, and the build steps that
remain. Read this first, then only the files it names.

## 1. The request

The team (Fachri Ahmad Baryza and Indra Budi Pangestu) asked for a presentation video of
their capstone project, rendered with HyperFrames, in Indonesian. They record the voice-over
themselves at about 120 words per minute; the film carries sound effects only. The
requirements list had six sections; the team dropped the sixth (kesimpulan) because their
separate slide presentation covers it. Existing demo videos must be reused, not remade.

## 2. Status on 2026-11-30 (second session)

| Item | State |
|---|---|
| Interview with the team (all decisions in §3) | Done |
| `NASKAH.md`, `TEKS-LAYAR.md` | **Approved by the team.** `tools/check-teks.py` reports 0 problems |
| Display demo, Indonesian | Done. `VIDEO_LANG=id` switch in `video-demo/src/lib.rs` (`TEXT_ID` table); rendered to `video-demo/out-id.mp4` and copied to `assets/demo/display-id.mp4` (176.5 s) |
| Dashboard demos, Indonesian | Projects ready in `sources/dash-id/` and `sources/phone-id/` (made by `tools/buat-demo-dashboard.py`; `check` ok, captions fit). **Not rendered**: `assets/demo/dash-id.mp4` and `phone-id.mp4` are missing |
| Assets | Done (`assets/photos`, `fonts`, `sfx`, `ui`, `unpad-mono.svg`) |
| Scenes 1–5, credits, root `index.html` | Written. Static `lint`: only error is the two missing dashboard renders. **Not yet looked at** (no snapshots taken) |
| Check, review, preview, final render | Not started. **The user does not want renders on this machine**; ask where to render |
| Subsystem documentation | Not started |

SPEC.md records four build deviations (counts shown by bottles, diagram crop at 1.2x, bench
push to 4.3x, no whoosh under the title swell).

Also done in the same session: the stale "Netlify site frozen on 2026-10-01" lines were fixed
in `docs/dashboard-demo-video.md` and `docs/verification-toolkit.md` (the site gets manual
production deploys; the latest was 2026-11-27 04:50 UTC). The root `.gitignore` ignores
`video-demo/hyperframes-presentasi/assets/` and `.../sources/*/assets/`.

## 3. Decisions taken with the team

| Topic | Decision |
|---|---|
| Length | 575.5 s (9:35.5); the hard limit is 15 min |
| Sections | Latar belakang, Tujuan dan fungsi, Penjelasan singkat, Implementasi sistem, Demonstrasi sistem. No kesimpulan, no prices (both are in the team's slides). Commercial tools are shown by photo and name only (RUSITEC, ANKOM RF) |
| Story | Storyline A, "Perjalanan satu bacaan": one pH reading followed from the bottle to a phone; object-to-object chain |
| Language | Indonesian for everything the film adds. The apps' own UI (display, dashboard) stays English |
| Voice | None in the file. The team records it from `NASKAH.md`. No burned-in subtitles |
| Words on screen | Narration and on-screen text are separate files (`NASKAH.md`, `TEKS-LAYAR.md`). If a caption would be spoken word for word, it is not shown. Section titles, labels that name things (part numbers, formulas, technology names) and the title and credit cards stay. The demo videos keep their Indonesian captions; the narration is worded around them. `tools/check-teks.py` flags any on-screen text of 2+ words spoken verbatim and any shared 3-word run |
| Music | None. Sound effects only |
| Architecture | Show the system as built. Never mention the proposal or its unbuilt design (no RS-485/Modbus, no 6-cluster master). 24 bottles (6 nodes x 4) is the design capacity |
| Credit | Treat the whole system, sensor node included, as built by the team. No partner credit |
| Demo footage | Display video in full (176.5 s); desktop dashboard 0–122 s; phone 16.0–36.4 s; phone 122.0–141.6 s (last caption, zoom through the mark, QR end card) |
| Indonesian demos | Re-render with Indonesian captions as variants. Keep the English originals and their render commands unchanged |
| Ending | Phone tail into the Indonesian QR end card, then a credits card (~14 s) |
| Old prototype | Show the previous Raspberry Pi prototype in latar belakang (proposal Gambar 1.4) |
| Names | Fachri Ahmad Baryza 140910230006; Indra Budi Pangestu 140910230007 (the user once typed `1401910230006`; the proposal's number is correct). Supervisors: Ir. Agus Trisanto, M.T., Ph.D.; Ir. Muhammad Rasyid Ramdhani, M.T.; Ir. Yulianri Rizki Yanza, S.Pt., M.Si., Ph.D., IPM. Line: Tugas Akhir Capstone Design · Teknik Elektro FMIPA · Universitas Padjadjaran · 2026 |
| Title | "Rancang Bangun Sistem Mikrokontroler Terdistribusi untuk Fermentasi Rumen In Vitro dengan Antarmuka LVGL", short name RuSim |
| Website | `unpadrumensim.netlify.app` is current, so the QR end card stays |

## 4. Sources and facts

### Team material (`personal/`, git-ignored; never commit it)

| File | Content | Copy to `assets/photos/` as |
|---|---|---|
| `personal/images/WhatsApp Image 2026-11-29 at 18.49.56.jpeg` (1600 x 900) | Node in the stainless water bath, two 250 mL Duran bottles, pH probes | `bath.jpg` |
| `personal/images/WhatsApp Image 2026-11-29 at 22.39.42.jpeg` (1084 x 899) | Close-up: blue pH probe and black DS18B20 in the liquid | `probes.jpg` |
| `personal/images/WhatsApp Image 2026-11-29 at 18.49.56(1).jpeg` (1600 x 900) | The team's sensor diagram (MH-Z19C CO₂, TGS2611 CH₄, MPS20N0040D tekanan, pH E201C, DS18B20), Indonesian labels | `sensor-diagram.jpg` |
| `personal/images/WhatsApp Image 2026-11-28 at 11.39.20.jpeg` (1600 x 1200) | Bench: display in its white casing (Home screen on) and a node with bottles | `bench.jpg` |
| `personal/Proposal-TA-140910230006-V6.pdf` page 9 | Gambar 1.3, in vitro bottles with syringes (720 x 500) | `invitro.jpg` |
| same PDF, page 10 | Gambar 1.4, the previous Raspberry Pi prototype (615 x 628) | `prototipe.jpg` |

Extract the two figures with `pdfimages -f 9 -l 10 -j personal/Proposal-TA-140910230006-V6.pdf <dir>/p`
(`p-000.jpg` is Gambar 1.3, `p-001.jpg` is Gambar 1.4). Three more come from pages 6–7:
`pdfimages -f 6 -l 7 -j … <dir>/c` gives `c-002.jpg` (Gambar 1.1, cow digestive system with
English labels, 447 x 324) → `rumen.jpg`, `c-003.jpg` (RUSITEC, 401 x 300) → `rusitec.jpg` and
`c-004.jpg` (ANKOM RF module, 279 x 320) → `ankom.jpg` (`c-000`/`c-001` are tiny inline images). The proposal's §1.1 holds the
background (ruminants, in vitro at about 39 °C, commercial systems too expensive and complex
for undergraduate practicals, the Raspberry Pi prototype as more computer than needed).

### Other assets

- Fonts: `video-demo/hyperframes/assets/fonts/` (Chivo, Chivo Mono, variable woff2).
- Sound effects: `video-demo/hyperframes/assets/sfx/` (`sfx-tap.wav`, `tap-b.wav`, `tap-c.wav`,
  `sfx-whoosh.wav`, `sfx-swell.wav`, …) and `video-demo/media/sfx-*.wav`. Both folders are
  git-ignored but present on this machine.
- Unpad emblem: `dashboard/public/unpad-mono.svg`. RuSim mark: the inline SVG in
  `video-demo/hyperframes/compositions/endcard.html`.
- Real UI stills: `video-demo/media/ui-*.png` (display, 800 x 480) and
  `video-demo/hyperframes/assets/screens/*.png` (dashboard, 3840 px wide).

### The demo videos

| Film | Source | Length | Notes |
|---|---|---|---|
| Display | `video-demo/src/lib.rs` (fframes), English output `video-demo/out.mp4` | 176.5 s | 21 beats in `BEATS`; each has `chapter`, `caption`, `detail`. Render: `cargo run --release -- render --renderer skia-cpu -o out.mp4` in `video-demo/` ([video-demo.md](../video-demo.md)) |
| Dashboard desktop | `video-demo/hyperframes/` | 141.6 s | `walk` 0–130.6, `endcard` 130.6–141.6; 14 captions `#walk-cap-1..14` in `compositions/walk.html`, words wrapped in `<span class="w">`; 20 `<audio>` in `index.html` |
| Dashboard phone | `video-demo/hyperframes-mobile/` | 141.6 s | Same times and captions except caps 1 and 9; 24 `<audio>` |

Both dashboard projects have **uncommitted edits by the team**. Read from them, never write to
them. How they are built: [dashboard-demo-video.md](../dashboard-demo-video.md).

All Indonesian caption texts (display chapters, captions, details; dashboard captions; end-card
variables) are listed in `TEKS-LAYAR.md`. The display's QR screen for the WT32 shot is
`video-demo/media/ui-01-setup.png`.

### Facts the script relies on (verified in `docs/`)

- Node: ATmega2560 Mega reads 4 bottles x 5 sensors. The WT32-ETH01 polls it over UART every
  5 s (`network-master.md` §2.3) and forwards each round to the ESP32-S3 display as a `SENS`
  line. Rows go to Supabase over HTTPS every `sample_interval_s` of the run (30 s default).
- Upload failures keep the batch in the WT32's RAM queue and retry (`network-master.md` §6.1).
- The display shows a QR; the campus portal login happens on a phone against a page served by
  the WT32; the display never sees credentials (`display-docs.md` §1).
- The display footage is from the LVGL PC simulator; the dashboard footage uses development
  data (Preview experiment 999, Experiment 4). The script says both; the team may cut them.

## 5. Remaining steps

Load the `hyperframes` skill first (and `hyperframes-cli` when needed). Run the CLI as
`node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <command>` from the project folder.

1. **Confirm the words.** Ask whether `NASKAH.md` and `TEKS-LAYAR.md` are approved; apply
   changes there and in SPEC.md before any build, then run `python3 tools/check-teks.py`
   (0 problems required).
2. **Display, Indonesian.** Add a language switch to `video-demo/src/lib.rs` (for example a
   parallel Indonesian text table selected by an environment variable such as
   `VIDEO_LANG=id`), English by default. Render to `video-demo/out-id.mp4`, then copy to
   `video-demo/hyperframes-presentasi/assets/demo/display-id.mp4`. Check that the longer
   Indonesian lines fit with `cargo run --release -- strip <Scene> -n 12` and `frame`. Update
   `docs/video-demo.md` with the switch.
3. **Dashboard, Indonesian.** Copy each English project whole into
   `video-demo/hyperframes-presentasi/sources/dash-id/` and `.../sources/phone-id/` (skip
   `capture/`, `renders/`, `.hyperframes/`, `.transcode-cache/`, `.thumbnails/`). Replace the
   14 captions (keep the `<span class="w">` wrapping, which the entrances animate per word)
   and the end card's `product` and `qrLabel` defaults. Run `check`, snapshot a few captions,
   then render by directory with `--crf 10` into `assets/demo/dash-id.mp4` and
   `assets/demo/phone-id.mp4`. If the parent project's `check` trips over `sources/`, move the
   copies to a sibling folder and update SPEC.md.
4. **Assets.** Copy the photos (§4), fonts and effects into `assets/`.
5. **Scenes.** Build `compositions/latar.html`, `judul.html`, `tujuan.html`, `alur.html`,
   `implementasi.html`, `kredit.html` and the root `index.html` exactly as SPEC.md's table
   and SHOTS say: five scene hosts, four demo `<video>` clips with `data-media-start` trims and
   `data-has-audio="true"`, effects on one lane. Write only the texts in TEKS-LAYAR.md, each at
   its time; nothing else appears on screen.
6. **Check and review.** `check --json` until clean; `snapshot --review` at the SPEC.md QA
   frames; write `REVIEW.md` per the skill's `references/review.md`.
7. **Preview, then render.** Open the Studio preview for the team and wait for approval
   before the final render (`render --quality delivery`).
8. **Document.** Write `docs/presentation-video.md` (what the film is, layout, how each demo
   variant is made and re-rendered, sound, files and Git) with the footer, index it in
   `docs/index.md`, and turn this handover into a short pointer or delete it.

## 6. Rules that apply

- Do not commit unless the user says so; run `graphify update .` before any commit.
- Do not touch the English demo projects, `out.mp4`, or `personal/`.
- Ask the user before any decision not settled in §3.
- Explain what you did and why; the users are undergraduate students.

---
Updated at 2026-11-30-14:33.

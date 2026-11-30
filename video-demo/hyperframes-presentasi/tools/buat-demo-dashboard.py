#!/usr/bin/env python3
"""Make the Indonesian copies of the two dashboard demo films.

Copies `video-demo/hyperframes/` to `sources/dash-id/` and `video-demo/hyperframes-mobile/`
to `sources/phone-id/` (everything except capture scripts, renders and caches), then
replaces the 14 walk captions and the end card's `product` and `qrLabel` defaults with the
Indonesian texts from TEKS-LAYAR.md. The English projects are only read.

Run from `video-demo/hyperframes-presentasi/`:  python3 tools/buat-demo-dashboard.py
Then render each copy (see docs/presentation-video.md).
"""
import html
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
VIDEO_DEMO = HERE.parent

# Caption texts, in order walk-cap-1 .. walk-cap-14. The phone film differs in 1 and 9.
DESKTOP = [
    "Setiap chamber, dari browser mana pun",
    "Masuk dengan token perangkat",
    "Eksperimen yang berjalan, sekilas",
    "24 chamber. Yang diam menjadi jingga",
    "Pilih satu untuk membaca lima sensornya",
    "Lihat kembali eksperimen sebelumnya",
    "Buka satu run, lalu pilih chamber",
    "Setiap sensor, setiap bacaan dalam run",
    "Arahkan kursor ke titik mana pun untuk nilai dan waktunya",
    "Rata-rata, minimum, dan maksimum tiap chamber",
    "Ekspor baris yang Anda lihat sebagai CSV",
    "Tumpuk chamber dari eksperimen mana pun",
    "Chamber 3 dari dua run, dalam satu grafik",
    "Pantau langsung. Lihat kembali. Bandingkan.",
]
PHONE = list(DESKTOP)
PHONE[0] = "Setiap chamber, dari ponsel Anda"
PHONE[8] = "Ketuk titik mana pun untuk nilai dan waktunya"

# The word that keeps the amber highlight of the English "amber" in caption 4.
AMBER_WORD = "jingga"

END_CARD = {
    "product": "Dashboard Fermentasi Rumen In Vitro",
    "qrLabel": "Pindai untuk membuka dashboard",
}
END_CARD_EN = {
    "product": "In Vitro Rumen Fermentation Dashboard",
    "qrLabel": "Scan to open the dashboard",
}

EXCLUDE = ["capture", "renders", ".hyperframes", ".transcode-cache", ".thumbnails",
           ".waveform-cache", "REVIEW.md", "STORYLINES.md"]

CAP_RE = re.compile(r'(<div id="walk-cap-(\d+)"[^>]*>)<span class="line">(.*?)</span></div>')


def caption_inner(text: str, english_inner: str) -> str:
    """Rebuild the caption body the way the English one is built.

    Captions animated word by word (`capWords`, `capInk`) wrap every word in
    `<span class="w">`; captions animated as one line (`capLine`) are plain text.
    """
    if 'class="w' not in english_inner:
        return html.escape(text, quote=False)
    words = []
    for word in text.split(" "):
        cls = "w amber" if word.strip(".,") == AMBER_WORD else "w"
        words.append(f'<span class="{cls}">{html.escape(word, quote=False)}</span>')
    return " ".join(words)


def translate(project: Path, captions: list[str]) -> None:
    walk = project / "compositions" / "walk.html"
    src = walk.read_text()
    seen = set()

    def repl(m: re.Match) -> str:
        n = int(m.group(2))
        seen.add(n)
        return f'{m.group(1)}<span class="line">{caption_inner(captions[n - 1], m.group(3))}</span></div>'

    src = CAP_RE.sub(repl, src)
    if seen != set(range(1, 15)):
        sys.exit(f"{walk}: expected captions 1-14, found {sorted(seen)}")
    walk.write_text(src)

    end = project / "compositions" / "endcard.html"
    src = end.read_text()
    for key, text in END_CARD.items():
        en = END_CARD_EN[key]
        if src.count(en) != 2:
            sys.exit(f"{end}: expected '{en}' twice (variable default and element)")
        src = src.replace(en, text)
    end.write_text(src)

    index = project / "index.html"
    index.write_text(index.read_text().replace('<html lang="en">', '<html lang="id">', 1))


def main() -> None:
    for name, target, captions in [("hyperframes", "dash-id", DESKTOP),
                                   ("hyperframes-mobile", "phone-id", PHONE)]:
        dest = HERE / "sources" / target
        dest.mkdir(parents=True, exist_ok=True)
        cmd = ["rsync", "-a", "--delete"]
        for x in EXCLUDE:
            cmd += ["--exclude", x]
        subprocess.run(cmd + [f"{VIDEO_DEMO / name}/", f"{dest}/"], check=True)
        translate(dest, captions)
        print(f"{name} -> sources/{target}: 14 captions and the end card translated")


if __name__ == "__main__":
    main()

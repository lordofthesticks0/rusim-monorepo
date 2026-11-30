"""Check that the on-screen text and the voice-over do not repeat each other.

Reads NASKAH.md (the "Narasi" column) and TEKS-LAYAR.md (every table cell except the time
and the kind columns) and reports:
- on-screen text of two or more words that the narration says word for word;
- any run of three words shared by an on-screen text and the narration.

Usage, from video-demo/hyperframes-presentasi/:  python3 tools/check-teks.py
Exit code 1 when something is found.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KINDS = {"judul bagian", "label", "kartu"}


def words(s):
    return re.findall(r"[0-9a-zà-ÿ₀-₉]+(?:[-'][0-9a-z₀-₉]+)*", s.lower())


def rows(md):
    """Yield the cells of every table body row in a Markdown file."""
    for line in md.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        yield [c.strip() for c in line.strip("|").split("|")]


def narration():
    out = []
    for cells in rows((ROOT / "NASKAH.md").read_text()):
        if len(cells) == 4 and cells[0] != "Waktu" and not cells[2].startswith("*"):
            out.append(cells[2])
    return out


def screen():
    out = []
    for cells in rows((ROOT / "TEKS-LAYAR.md").read_text()):
        if cells[0].startswith("Waktu"):
            continue
        out += [c for c in cells[1:] if c and c not in KINDS]
    return out


def grams(s, n):
    w = words(s)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def main():
    narr = narration()
    scr = screen()
    spoken = " " + " ".join(" ".join(words(n)) for n in narr) + " "
    shared3 = set().union(*(grams(n, 3) for n in narr))
    found = 0
    for s in scr:
        ns = " ".join(words(s))
        if len(ns.split()) >= 2 and f" {ns} " in spoken:
            print(f"spoken word for word: {s}")
            found += 1
        hit = grams(s, 3) & shared3
        if hit:
            print(f"shares a 3-word run with the narration: {s} -> {sorted(hit)}")
            found += 1
    total = sum(len(words(n)) for n in narr)
    print(f"{len(narr)} narration lines, {total} words; {len(scr)} on-screen texts; "
          f"{found} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

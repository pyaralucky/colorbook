"""Render illustrations to PNG for visual inspection.

usage: python render_preview.py MODULE [INDEX ...] [--out DIR] [--dpi N]
"""
import argparse, importlib, os, sys, re
import cairosvg

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book  # noqa: E402,F401  (puts the selected book's art folder on sys.path)


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("module")
    ap.add_argument("idx", nargs="*", type=int)
    ap.add_argument("--out", default="/tmp/claude-0/s/786667836069/scratchpad/preview")
    ap.add_argument("--width", type=int, default=700)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    m = importlib.import_module(a.module)
    for i, entry in enumerate(m.ITEMS):
        title, fn = entry[0], entry[1]
        if a.idx and i not in a.idx:
            continue
        svg = fn()
        p = os.path.join(a.out, f"{a.module}-{i:02d}-{slug(title)}.png")
        cairosvg.svg2png(bytestring=svg.encode(), write_to=p, output_width=a.width)
        print(p)


if __name__ == "__main__":
    main()

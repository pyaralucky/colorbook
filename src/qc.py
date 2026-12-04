"""Automated quality control for the interior and cover PDFs.

usage: python qc.py   (after build.py) -> writes ../output/QC_REPORT.md
"""
import io
import os
import re
import subprocess
import sys

import fitz  # PyMuPDF
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as K
import build
from book import P as PR

OUT = build.OUT
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f" - {detail}" if detail else ""))


def dhash(img, size=16):
    im = img.convert("L").resize((size + 1, size), Image.LANCZOS)
    px = list(im.getdata())
    bits = 0
    for r in range(size):
        for c in range(size):
            bits = (bits << 1) | (px[r * (size + 1) + c] > px[r * (size + 1) + c + 1])
    return bits


def main():
    interior = os.path.join(OUT, "interior.pdf")
    cover_pdf = os.path.join(OUT, "cover.pdf")
    doc = fitz.open(interior)
    n = doc.page_count
    kinds = [l.split()[1] for l in open(os.path.join(OUT, "page_map.txt")).read().splitlines()[1:]]

    # ---- page count / ordering
    check("Page count within KDP limits (24-828) and even", 24 <= n <= 828 and n % 2 == 0, f"{n} pages")
    check("Page map matches PDF", len(kinds) == n)
    arts = [i for i, k in enumerate(kinds) if k == "art"]
    check("Exactly 50 colouring pages", len(arts) == 50, f"{len(arts)}")
    check("Every colouring page is on a right-hand (odd) page", all((i + 1) % 2 == 1 for i in arts))
    check("Every colouring page is followed by a blank reverse side",
          all(kinds[i + 1] == "blank" for i in arts))
    order_ok = kinds[:6] == ["title", "copyright", "belongs", "blank", "welcome", "test"] and \
        kinds[-2:] == ["certificate", "thanks"]
    check("Front/back matter order (title, copyright, belongs-to, welcome ... certificate, thank-you)", order_ok)

    # ---- page size
    sizes = {(round(p.rect.width, 2), round(p.rect.height, 2)) for p in doc}
    check("All interior pages are 8.5 x 11 in (612 x 792 pt), no bleed", sizes == {(612.0, 792.0)}, str(sizes))

    # ---- colour: only pure black/white in vector paths & text
    bad = []
    for i, p in enumerate(doc):
        for d in p.get_drawings():
            for key in ("color", "fill"):
                c = d.get(key)
                if c is None:
                    continue
                if any(abs(v - round(v)) > 1e-3 for v in c) or len(set(round(v) for v in c)) > 1:
                    bad.append((i + 1, key, c))
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["color"] not in (0, 0xFFFFFF):
                        bad.append((i + 1, "text", hex(s["color"])))
        if p.get_images():
            bad.append((i + 1, "raster image", len(p.get_images())))
    check("Interior uses only pure black & white vectors (no grey, no colour, no rasters)", not bad,
          f"{len(bad)} issues {bad[:5]}")

    # ---- raster checks at 150 dpi: blanks empty, margins, grey shading
    min_margin = 99
    blank_bad = []
    grey_bad = []
    hashes = []
    for i, p in enumerate(doc):
        pix = p.get_pixmap(dpi=150, colorspace=fitz.csGRAY)
        im = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        bb = ImageOps.invert(im).point(lambda v: 255 if v > 20 else 0).getbbox()
        if kinds[i] == "blank":
            if bb:
                blank_bad.append(i + 1)
            continue
        if bb:
            x0, y0, x1, y1 = bb
            m = min(x0, y0, pix.width - x1, pix.height - y1) / 150
            min_margin = min(min_margin, m)
        if kinds[i] == "art":
            # proportion of mid-grey pixels that are NOT edge anti-aliasing:
            # erode test - a grey fill area would show as large flat grey runs
            hist = im.histogram()
            mid = sum(hist[60:200])
            if mid / (pix.width * pix.height) > 0.03:
                grey_bad.append(i + 1)
            hashes.append((i + 1, dhash(im)))
    check("Reverse-side pages are completely blank", not blank_bad, str(blank_bad))
    check(f"Ink stays inside safe margins (>= {K.GUTTER_MIN} in gutter / {K.OUTSIDE_MIN} in outside)",
          min_margin >= K.GUTTER_MIN, f"closest ink to any edge: {min_margin:.2f} in")
    check("No grey shading areas on colouring pages", not grey_bad, str(grey_bad))

    # ---- uniqueness
    mind = 999
    pair = None
    for a in range(len(hashes)):
        for b in range(a + 1, len(hashes)):
            d = bin(hashes[a][1] ^ hashes[b][1]).count("1")
            if d < mind:
                mind, pair = d, (hashes[a][0], hashes[b][0])
    check("All 50 illustrations are visually distinct (perceptual hash)", mind >= 20,
          f"closest pair pages {pair}: distance {mind}/256")
    items = build.all_items()
    titles = [t for _, t, _ in items]
    check("All 50 titles unique", len(set(titles)) == 50)
    pref = "|".join(PR.STRIP_PREFIXES)
    species = [re.sub(rf"^({pref}) ", "", t).split()[0].strip("'s").lower() for t in titles]
    dup = sorted({s for s in species if species.count(s) > 1})
    check(f"No repeated {getattr(PR, 'NOUN', 'subjects')}", not dup, str(dup))

    # ---- no text/watermarks inside illustrations
    svgdir = os.path.join(OUT, "illustrations", "svg")
    txt = [f for f in os.listdir(svgdir) if "<text" in open(os.path.join(svgdir, f)).read()]
    check("No text, signatures or watermarks inside illustrations", not txt, str(txt))
    cols = set()
    for f in os.listdir(svgdir):
        cols |= set(re.findall(r'(?:fill|stroke)="([^"]+)"', open(os.path.join(svgdir, f)).read()))
    check("Illustration SVGs only use #000 / #fff / none", cols <= {"#000", "#fff", "none", "#ffffff"}, str(cols))
    pngdir = os.path.join(OUT, "illustrations", "png")
    pngs = sorted(os.listdir(pngdir))
    szs = {Image.open(os.path.join(pngdir, f)).size for f in pngs}
    check("50 PNG exports at 300 dpi of printed size", len(pngs) == 50 and
          szs == {(int(K.ART_W * 300), int(K.ART_W * 1.15 * 300))}, f"{len(pngs)} files {szs}")

    # ---- fonts embedded
    fonts = subprocess.run(["pdffonts", interior], capture_output=True, text=True).stdout.splitlines()[2:]
    check("Interior fonts all embedded", fonts and all(" yes " in l for l in fonts), f"{len(fonts)} fonts")
    cfonts = subprocess.run(["pdffonts", cover_pdf], capture_output=True, text=True).stdout.splitlines()[2:]
    check("Cover fonts all embedded", cfonts and all(" yes " in l for l in cfonts), f"{len(cfonts)} fonts")

    # ---- cover
    spine = n * K.SPINE_PER_PAGE_WHITE
    cw = 2 * K.COVER_BLEED + 2 * K.TRIM_W + spine
    ch = 2 * K.COVER_BLEED + K.TRIM_H
    cd = fitz.open(cover_pdf)
    r = cd[0].rect
    check("Cover is a single page", cd.page_count == 1)
    check("Cover size = bleed + back + spine + front + bleed", abs(r.width / 72 - cw) < 0.005 and abs(r.height / 72 - ch) < 0.005,
          f"{r.width/72:.4f} x {r.height/72:.4f} in (expected {cw:.4f} x {ch:.4f}; spine {spine:.4f} in for {n} pages)")
    check("Spine text allowed (page count >= 79)", n >= K.SPINE_TEXT_MIN_PAGES)
    pix = cd[0].get_pixmap(dpi=100)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    bx0 = int((K.COVER_BLEED + K.TRIM_W - K.BARCODE_MARGIN - K.BARCODE_W) * 100) + 2
    by0 = int((K.COVER_BLEED + K.TRIM_H - K.BARCODE_MARGIN - K.BARCODE_H) * 100) + 2
    region = im.crop((bx0, by0, bx0 + int(K.BARCODE_W * 100) - 4, by0 + int(K.BARCODE_H * 100) - 4))
    ex = region.getextrema()
    check("Barcode area (2 x 1.2 in, lower right of back cover) is clear", all(lo > 245 for lo, hi in ex), str(ex))
    # text inside safe zone: check text spans
    spans_out = []
    s = K.COVER_BLEED * 72
    safe = 0.125 * 72
    for b in cd[0].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for sp in l["spans"]:
                x0, y0, x1, y1 = sp["bbox"]
                if not sp["text"].strip():
                    continue
                if x0 < s + safe or y0 < s + safe or x1 > r.width - s - safe or y1 > r.height - s - safe:
                    spans_out.append(sp["text"])
    check("All cover text at least 0.125 in inside trim", not spans_out, str(spans_out[:5]))
    sz = os.path.getsize(interior) / 1e6
    check("Interior PDF under 650 MB", sz < 650, f"{sz:.1f} MB")
    check("Cover PDF under 650 MB", os.path.getsize(cover_pdf) / 1e6 < 650, f"{os.path.getsize(cover_pdf)/1e6:.1f} MB")

    with open(os.path.join(OUT, "QC_REPORT.md"), "w") as f:
        f.write("# Automated Quality-Control Report\n\n")
        f.write(f"Interior: {n} pages - Cover: {cw:.4f} x {ch:.4f} in (spine {spine:.4f} in)\n\n")
        f.write("| Check | Result | Detail |\n|---|---|---|\n")
        for name, ok, detail in results:
            f.write(f"| {name} | {'PASS' if ok else 'FAIL'} | {detail.replace('|', '/')} |\n")
    fails = [r_ for r_ in results if not r_[1]]
    print(f"\n{len(results) - len(fails)}/{len(results)} checks passed")
    return not fails


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

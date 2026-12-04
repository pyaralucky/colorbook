"""Build every deliverable: illustrations, interior PDF, cover PDF.

usage: python build.py            (from the src/ directory)
Outputs go to ../output/
"""
import io
import os
import re
import sys

import cairosvg
from pypdf import PdfReader, PdfWriter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as K
import cover
import cover_art as A
from lib import G, R, C, E, P, Ln, star, heart, flower, SW, SWD

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "output")
MODULES = ["art_farm", "art_wild", "art_jungle", "art_birds", "art_sea", "art_baby"]
CATEGORY = {"art_farm": "Farm Animals", "art_wild": "Wild Animals", "art_jungle": "Jungle Animals",
            "art_birds": "Birds", "art_sea": "Sea Animals", "art_baby": "Cute Baby Animals"}

U = 100                      # page units per inch
PW, PH = int(K.TRIM_W * U), int(K.TRIM_H * U)
INK = "#000"


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&#8217;")


def all_items():
    import importlib
    items = []
    for m in MODULES:
        mod = importlib.import_module(m)
        for title, fn in mod.ITEMS:
            items.append((m, title, fn))
    return items


# ------------------------------------------------------------------ helpers

def bw(svg_fragment):
    """Turn a colour cover character into black-and-white line art."""
    s = re.sub(r'fill="#(?!000"|fff"|ffffff")[0-9A-Fa-f]{3,6}"', 'fill="#fff"', svg_fragment)
    s = re.sub(r'stroke-width="0"', f'stroke-width="{SWD}"', s)
    return s


def t(x, y, s, size, family="Fredoka", weight=700, anchor="middle", fill=INK):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}">{esc(s)}</text>')


def hollow(x, y, s, size, sw=5, family="Fredoka", weight=700):
    """Outlined (colour-in) lettering."""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="middle" fill="#fff" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round">{esc(s)}</text>')


def page_svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{K.TRIM_W}in" height="{K.TRIM_H}in" '
            f'viewBox="0 0 {PW} {PH}"><rect width="{PW}" height="{PH}" fill="#fff"/>{body}</svg>')


def nest(svg, x, y, w, h):
    return cover.embed_svg(svg, x, y, w, h)


# ------------------------------------------------------------- page bodies

def p_title():
    b = [hollow(PW/2, 190, "My First Big", 70, sw=4),
         hollow(PW/2, 330, "ANIMAL", 150, sw=6),
         hollow(PW/2, 440, "Colouring Book", 84, sw=4),
         t(PW/2, 520, K.SUBTITLE, 30, family="Nunito", weight=700),
         G(bw(A.lion()), PW/2, 760, 0.62),
         G(bw(A.elephant()), PW/2 + 255, 820, 0.42),
         G(bw(A.bunny()), PW/2 - 245, 840, 0.42),
         t(PW/2, 1010, K.AUTHOR, 26, family="Nunito", weight=700)]
    return page_svg("".join(b))


def p_copyright():
    lines = [
        (K.TITLE, 22, 900),
        (K.SUBTITLE, 18, 700),
        ("", 14, 400),
        (f"Copyright © {K.YEAR} {K.AUTHOR}. All rights reserved.", 15, 400),
        ("", 10, 400),
        ("No part of this book may be reproduced, stored or transmitted in any", 13, 400),
        ("form or by any means without written permission from the publisher,", 13, 400),
        ("except that the purchaser may photocopy pages for personal,", 13, 400),
        ("non-commercial colouring use at home or in a single classroom.", 13, 400),
        ("", 10, 400),
        ("All illustrations are original artwork created for this book.", 13, 400),
        ("", 10, 400),
        ("Colouring tip: crayons and coloured pencils work best. If using markers,", 13, 400),
        ("place a sheet of card behind the page you are colouring.", 13, 400),
        ("", 10, 400),
        ("First edition", 13, 400),
    ]
    y = 640
    b = []
    for s, size, w in lines:
        if s:
            b.append(t(PW/2, y, s, size, family="Nunito", weight=w))
        y += size * 1.7
    return page_svg("".join(b))


def p_belongs():
    b = [R(70, 70, PW - 140, PH - 140, rx=40, fill="none", sw=SW),
         R(95, 95, PW - 190, PH - 190, rx=28, fill="none", sw=4),
         hollow(PW/2, 230, "This Book", 92, sw=5),
         hollow(PW/2, 340, "Belongs To", 92, sw=5),
         R(150, 470, PW - 300, 130, rx=30, sw=SW),
         G(bw(A.giraffe()), PW/2 + 10, 790, 0.5),
         f'<rect x="100" y="900" width="{PW - 200}" height="120" fill="#fff"/>',
         Ln(f"M110,900 Q{PW/2},870 {PW-110},900", sw=SW),
         G(bw(A.panda()), 250, 830, 0.55),
         G(bw(A.bunny()), PW - 250, 850, 0.5),
         star(150, 400, 30), star(PW - 150, 400, 30), heart(PW/2, 650, 1.2),
         t(PW/2, 980, "Write your name in the box!", 22, family="Nunito", weight=700)]
    # the giraffe's neck is long, crop the bottom with a white band above the text
    return page_svg("".join(b))


def p_welcome():
    hello = [
        "Hello, little artist!",
    ]
    kid = [
        "Inside this book you will find 50 friendly animals",
        "waiting for you to give them beautiful colours.",
        "Visit the farm, the forest, the jungle, the sky",
        "and the deep blue sea. Have fun and be creative!",
        "There is no right or wrong way to colour.",
    ]
    grown = [
        "•  Pictures are printed on one side only - colour with confidence.",
        "•  Thick, simple lines suit little hands, ages 3 to 8.",
        "•  Read each animal's name together to build early reading.",
        "•  Talk about the animal: where does it live? What sound does it make?",
        "•  Crayons and coloured pencils work best; slip card behind for markers.",
    ]
    b = [hollow(PW/2, 170, hello[0], 72, sw=4)]
    y = 270
    for s in kid:
        b.append(t(PW/2, y, s, 25, family="Nunito", weight=700)); y += 42
    b.append(G(bw(A.toucan()), 170, 560, 0.75))
    b.append(G(bw(A.turtle()), PW - 205, 610, 0.55))
    b.append(G(bw(A.sun_face(70)), PW/2 - 50, 560, 0.72))
    b.append(R(90, 720, PW - 180, 300, rx=28, fill="none", sw=6))
    b.append(t(PW/2, 775, "Tips for Grown-Ups", 30))
    y = 830
    for s in grown:
        b.append(t(125, y, s, 17, family="Nunito", weight=700, anchor="start")); y += 38
    return page_svg("".join(b))


def p_test():
    b = [hollow(PW/2, 150, "Test Your Colours", 70, sw=4),
         t(PW/2, 215, "Try your crayons, pencils or markers here first!", 22, family="Nunito", weight=700)]
    shapes = []
    xs = [175, 340, 510, 675]
    ys = [380, 580, 780]
    k = 0
    for y in ys:
        for x in xs:
            kind = k % 4
            if kind == 0:
                shapes.append(C(x, y, 70))
            elif kind == 1:
                shapes.append(heart(x, y + 5, 2.4, sw=SW))
            elif kind == 2:
                shapes.append(star(x, y, 85, sw=SW))
            else:
                shapes.append(R(x - 65, y - 65, 130, 130, rx=26))
            k += 1
    b += shapes
    b.append(G(flower(0, 0, 1.6, stem=0), 180, 975))
    b.append(G(flower(0, 0, 1.6, stem=0), PW - 180, 975))
    b.append(G(bw(A.crayon("#fff")), PW/2 - 60, 990, 0.55, rot=90))
    return page_svg("".join(b))


ART_X = (K.TRIM_W - K.ART_W) / 2 * U
ART_Y = K.ART_TOP * U
ART_WU = K.ART_W * U
ART_HU = ART_WU * 1150 / 1000


def p_art(svg, title):
    cap_y = ART_Y + ART_HU + 70
    return page_svg(nest(svg, ART_X, ART_Y, ART_WU, ART_HU) +
                    t(PW/2, cap_y, title, 34, family="Fredoka", weight=600))


def p_blank():
    return page_svg("")


def p_certificate():
    b = [R(60, 60, PW - 120, PH - 120, rx=30, fill="none", sw=SW),
         R(85, 85, PW - 170, PH - 170, rx=20, fill="none", sw=4),
         hollow(PW/2, 230, "Great Job!", 110, sw=5),
         t(PW/2, 310, "Certificate of Colouring", 36),
         t(PW/2, 380, "This certificate is proudly awarded to", 24, family="Nunito", weight=700),
         Ln(f"M180,500 L{PW-180},500", sw=5),
         t(PW/2, 560, "for colouring all 50 animals in", 24, family="Nunito", weight=700),
         t(PW/2, 600, K.TITLE, 26, family="Nunito", weight=900),
         G(bw(A.lion()), PW/2, 790, 0.5),
         star(220, 780, 55, sw=SW), star(PW - 220, 780, 55, sw=SW),
         star(150, 650, 30), star(PW - 150, 650, 30),
         Ln(f"M150,935 L380,935 M{PW-380},935 L{PW-150},935", sw=4),
         t(265, 972, "Date", 20, family="Nunito", weight=700),
         t(PW - 265, 972, "Signed", 20, family="Nunito", weight=700)]
    return page_svg("".join(b))


def p_thanks():
    b = [hollow(PW/2, 330, "Thank You!", 100, sw=5),
         t(PW/2, 430, "We hope you had lots of fun colouring", 26, family="Nunito", weight=700),
         t(PW/2, 472, "these animal friends.", 26, family="Nunito", weight=700),
         t(PW/2, 560, "If you enjoyed this book, a short review on Amazon", 20, family="Nunito", weight=400),
         t(PW/2, 592, "helps other families find it. Thank you!", 20, family="Nunito", weight=400),
         G(bw(A.panda()), PW/2 - 150, 790, 0.5),
         G(bw(A.elephant()), PW/2 + 160, 790, 0.45),
         heart(PW/2, 680, 1.4, sw=SW)]
    return page_svg("".join(b))


# ------------------------------------------------------------------- build

def svg_to_pdf_page(svg):
    return PdfReader(io.BytesIO(cairosvg.svg2pdf(bytestring=svg.encode()))).pages[0]


def main():
    os.makedirs(OUT, exist_ok=True)
    ill_dir = os.path.join(OUT, "illustrations")
    for sub in ("png", "svg"):
        os.makedirs(os.path.join(ill_dir, sub), exist_ok=True)
    items = all_items()
    assert len(items) == 50, f"expected 50 illustrations, got {len(items)}"

    pages = []        # (kind, svg)
    pages.append(("title", p_title()))
    pages.append(("copyright", p_copyright()))
    pages.append(("belongs", p_belongs()))
    pages.append(("blank", p_blank()))
    pages.append(("welcome", p_welcome()))
    pages.append(("test", p_test()))
    art_svgs = []
    manifest = []
    for n, (mod, title, fn) in enumerate(items, 1):
        svg = fn()
        art_svgs.append(svg)
        base = f"{n:02d}-{slug(title)}"
        with open(os.path.join(ill_dir, "svg", base + ".svg"), "w") as f:
            f.write(svg)
        # 300 dpi at printed size (7.3 in wide)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(ill_dir, "png", base + ".png"),
                         output_width=int(K.ART_W * 300), output_height=int(K.ART_W * 1.15 * 300))
        pages.append(("art", p_art(svg, title)))
        pages.append(("blank", p_blank()))
        manifest.append((n, CATEGORY[mod], title, len(pages) - 1))
    pages.append(("certificate", p_certificate()))
    pages.append(("thanks", p_thanks()))

    w = PdfWriter()
    for kind, svg in pages:
        w.add_page(svg_to_pdf_page(svg))
    w.add_metadata({"/Title": f"{K.TITLE}: {K.SUBTITLE}", "/Author": K.AUTHOR})
    interior = os.path.join(OUT, "interior.pdf")
    with open(interior, "wb") as f:
        w.write(f)
    n_pages = len(pages)
    print(f"interior: {n_pages} pages -> {interior}")

    with open(os.path.join(OUT, "page_map.txt"), "w") as f:
        f.write("Page map (1-based page numbers)\n")
        for i, (kind, _) in enumerate(pages, 1):
            f.write(f"{i:3d}  {kind}\n")
    with open(os.path.join(OUT, "illustration_list.csv"), "w") as f:
        f.write("number,category,title,interior_page\n")
        for n, cat, title, pg in manifest:
            f.write(f'{n},{cat},"{title}",{pg}\n')

    # cover thumbnails: a jungle, a sea and a baby animal page
    thumbs = [art_svgs[20], art_svgs[37], art_svgs[45]]
    info = cover.build(n_pages, thumbs, os.path.join(OUT, "cover.pdf"), os.path.join(OUT, "cover_preview.png"),
                       os.path.join(OUT, "cover_guides_preview.png"))
    print("cover:", info)
    # front cover alone (for marketing / thumbnail checks)
    from PIL import Image
    im = Image.open(os.path.join(OUT, "cover_preview.png"))
    W_, H_ = im.size
    ppi = W_ / info["width_in"]
    x0 = int((K.COVER_BLEED + K.TRIM_W + info["spine_in"]) * ppi)
    y0 = int(K.COVER_BLEED * ppi)
    im.crop((x0, y0, x0 + int(K.TRIM_W * ppi), y0 + int(K.TRIM_H * ppi))).save(os.path.join(OUT, "front_cover.png"))
    return n_pages, info


if __name__ == "__main__":
    main()

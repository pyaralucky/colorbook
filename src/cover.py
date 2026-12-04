"""Full wraparound KDP paperback cover (back + spine + front), built as SVG.

Units: 1 user unit = 0.01 inch. Output: vector PDF at exact KDP size + PNG preview.
"""
import math
import re
import cairosvg

import config as K
import cover_art as A
from lib import C, E, R, P, Ln, G, SW, SWD, cloud

NAVY = "#1D3557"
U = 100  # units per inch


def dims(page_count):
    spine = page_count * K.SPINE_PER_PAGE_WHITE
    w = 2 * K.COVER_BLEED + 2 * K.TRIM_W + spine
    h = 2 * K.COVER_BLEED + K.TRIM_H
    return spine, w, h


def text(x, y, s, size, family="Fredoka", weight=700, fill=NAVY, anchor="middle",
         stroke=None, sw=0, rot=0, spacing=0):
    tf = f'transform="rotate({rot} {x} {y})"' if rot else ""
    st = f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    ls = f'letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-weight="{weight}" '
            f'font-size="{size:.1f}" text-anchor="{anchor}" fill="{fill}" {st} {ls} {tf}>{s}</text>')


def outlined(x, y, s, size, fill, outline=NAVY, ow=None, **kw):
    """Chunky cartoon title text: thick outline layer + fill layer."""
    ow = ow or size * 0.16
    return (text(x, y, s, size, fill=outline, stroke=outline, sw=ow, **kw) +
            text(x, y, s, size, fill=fill, **kw))


def rainbow_word(cx, y, word, size, colors, adv=0.66):
    """Each letter a different colour, chunky outline; centred on cx."""
    widths = {"I": 0.36, "M": 0.86, "W": 0.9, "A": 0.70, "N": 0.70, "L": 0.56}
    ws = [widths.get(ch, adv) * size for ch in word]
    total = sum(ws)
    x = cx - total / 2
    back, front = [], []
    for i, ch in enumerate(word):
        lx = x + ws[i] / 2
        rot = (-4, 3, -2, 4, -3, 2)[i % 6]
        back.append(text(lx, y, ch, size, fill=NAVY, stroke=NAVY, sw=size * 0.17, rot=rot))
        front.append(text(lx, y, ch, size, fill=colors[i % len(colors)], rot=rot))
        x += ws[i]
    return "".join(back) + "".join(front)


def burst(cx, cy, r, n=16, fill=A.RED):
    pts = []
    for i in range(2 * n):
        a = math.pi * i / n
        rr = r if i % 2 == 0 else r * 0.84
        pts.append(f"{cx + math.cos(a)*rr:.1f},{cy + math.sin(a)*rr:.1f}")
    return P("M" + " L".join(pts) + " Z", fill=fill, sw=7)


def ribbon(cx, cy, w, h, fill=A.RED):
    tail = h * 0.9
    return (P(f"M{cx - w/2 - tail},{cy - h*0.2} L{cx - w/2 + 10},{cy - h*0.2} L{cx - w/2 + 10},{cy + h*0.8} "
              f"L{cx - w/2 - tail},{cy + h*0.8} L{cx - w/2 - tail*0.6},{cy + h*0.3} Z", fill="#C9184A", sw=7) +
            P(f"M{cx + w/2 + tail},{cy - h*0.2} L{cx + w/2 - 10},{cy - h*0.2} L{cx + w/2 - 10},{cy + h*0.8} "
              f"L{cx + w/2 + tail},{cy + h*0.8} L{cx + w/2 + tail*0.6},{cy + h*0.3} Z", fill="#C9184A", sw=7) +
            P(f"M{cx - w/2},{cy - h/2} Q{cx},{cy - h/2 - 26} {cx + w/2},{cy - h/2} "
              f"L{cx + w/2},{cy + h/2} Q{cx},{cy + h/2 - 26} {cx - w/2},{cy + h/2} Z", fill=fill, sw=7))


def hills(x0, x1, ybase, H):
    w = x1 - x0
    return (P(f"M{x0},{ybase} Q{x0 + w*0.25},{ybase - 160} {x0 + w*0.55},{ybase - 60} "
              f"Q{x0 + w*0.8},{ybase - 10} {x1},{ybase - 120} L{x1},{H} L{x0},{H} Z", fill=A.GREEN, sw=0) +
            P(f"M{x0},{ybase + 90} Q{x0 + w*0.3},{ybase - 10} {x0 + w*0.6},{ybase + 70} "
              f"Q{x0 + w*0.85},{ybase + 120} {x1},{ybase + 40} L{x1},{H} L{x0},{H} Z", fill=A.DKGREEN, sw=0))


def embed_svg(svg, x, y, w, h):
    """Place another SVG document as a nested <svg> element."""
    inner = re.sub(r"^<svg[^>]*>", "", svg).rsplit("</svg>", 1)[0]
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{vb}">{inner}</svg>'


def front_cover(fx, Wf, Hc):
    """fx: left x of the front panel trim; Wf: trim width; Hc: full height incl. bleed."""
    b = K.COVER_BLEED * U
    cx = fx + Wf / 2
    out = []
    # sky
    out.append(f'<rect x="{fx}" y="0" width="{Wf + b}" height="{Hc}" fill="url(#sky)"/>')
    out.append(G(A.sun_face(70), fx + Wf - 70, b + 70, 0.8))
    out.append(G(cloud(0, 0, 1.0), fx + 95, b + 55, 0.6))
    out.append(G(cloud(0, 0, 1.0), fx + 560, b + 600, 0.5))
    # title block
    out.append(outlined(cx, b + 135, "My First Big", 88, A.WHITE, ow=17))
    out.append(rainbow_word(cx, b + 300, "ANIMAL", 190,
                            [A.RED, A.ORANGE, A.YELLOW, A.GREEN, A.BLUE, A.PURPLE]))
    out.append(outlined(cx, b + 410, "Colouring Book", 104, A.YELLOW, ow=19))
    out.append(ribbon(cx, b + 478, 660, 70))
    out.append(text(cx, b + 492, "50 Cute and Easy Animals to Colour", 35, family="Nunito",
                    weight=900, fill=A.WHITE))
    # hills + characters
    out.append(hills(fx, fx + Wf + b, b + 830, Hc))
    out.append(G(A.giraffe(), fx + 160, b + 720, 0.62))
    out.append(G(A.elephant(), fx + Wf - 175, b + 820, 0.6))
    out.append(G(A.toucan(), fx + Wf - 200, b + 672, 0.45, flip=True))
    out.append(G(A.lion(), cx + 5, b + 840, 0.7))
    out.append(G(A.panda(), fx + 160, b + 965, 0.5))
    out.append(G(A.bunny(), fx + Wf - 150, b + 985, 0.45))
    out.append(G(A.butterfly_c(-20), fx + 330, b + 610, 0.9))
    out.append(G(A.butterfly_c(15), fx + Wf - 380, b + 640, 0.75))
    for x, y, c in [(fx + 300, b + 1000, A.PINK), (fx + Wf - 290, b + 1010, A.PURPLE),
                    (fx + 50, b + 1060, A.YELLOW), (fx + Wf - 45, b + 880, A.PINK)]:
        out.append(G(A.flower_c(c), x, y, 0.9))
    # age badge
    out.append(G(burst(0, 0, 78, fill=A.ORANGE) + text(0, -6, "AGES", 30, family="Nunito", weight=900, fill=A.WHITE) +
                 text(0, 36, "3-8", 50, weight=700, fill=A.WHITE), fx + Wf - 120, b + 590, 0.95, rot=12))
    return "".join(out)


def back_cover(Wb, Hc, thumbs):
    """Back panel: x from 0 (left bleed edge) to bleed + Wb."""
    b = K.COVER_BLEED * U
    x0, x1 = b, b + Wb
    cx = (x0 + x1) / 2
    out = [f'<rect x="0" y="0" width="{Wb + b}" height="{Hc}" fill="url(#sky)"/>']
    out.append(hills(0, x1, b + 900, Hc))
    out.append(outlined(cx, b + 140, "Hours of Colouring Fun!", 70, A.YELLOW, ow=14))
    lines = [
        "Meet 50 adorable animals from the farm, the forest,",
        "the jungle, the sky and the deep blue sea!",
    ]
    for i, l in enumerate(lines):
        out.append(text(cx, b + 215 + i * 40, l, 30, family="Nunito", weight=700, fill=NAVY))
    # thumbnails
    tw, th = 220, 253
    pos = [(cx - 250, b + 420, -6), (cx, b + 400, 3), (cx + 250, b + 425, -3)]
    for (tx, ty, rot), svg in zip(pos, thumbs):
        card = (R(-tw/2 - 12, -th/2 - 12, tw + 24, th + 24, rx=14, fill=A.WHITE, sw=6) +
                embed_svg(svg, -tw/2, -th/2, tw, th))
        out.append(G(card, tx, ty, 1.0, rot=rot))
    bullets = [
        "50 cute and easy pictures with big, bold lines",
        "Perfect for little hands - ages 3 to 8",
        "Single-sided pages - no bleed-through",
        "Builds pencil control, focus and creativity",
        "Learn animal names on every page",
    ]
    by = b + 620
    for i, t in enumerate(bullets):
        y = by + i * 46
        out.append(G(A.flower_c(A.PINK if i % 2 else A.ORANGE), x0 + 120, y - 10, 0.45))
        out.append(text(x0 + 150, y, t, 30, family="Nunito", weight=900, fill=NAVY, anchor="start"))
    # little characters at the bottom-left (away from barcode)
    out.append(G(A.bunny(), x0 + 120, b + 1010, 0.35))
    out.append(G(A.turtle(), x0 + 320, b + 1035, 0.32))
    out.append(G(A.panda(), x0 + 510, b + 1000, 0.33))
    # barcode reserve (lower right of back cover, next to spine)
    bw, bh = K.BARCODE_W * U, K.BARCODE_H * U
    bx = x1 - K.BARCODE_MARGIN * U - bw
    by_ = b + K.TRIM_H * U - K.BARCODE_MARGIN * U - bh
    out.append(f'<rect x="{bx:.1f}" y="{by_:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#ffffff"/>')
    return "".join(out), (bx, by_, bw, bh)


def spine(sx, sw_, Hc, page_count):
    out = [f'<rect x="{sx:.2f}" y="0" width="{sw_:.2f}" height="{Hc}" fill="url(#sky)"/>']
    if page_count >= K.SPINE_TEXT_MIN_PAGES:
        avail = sw_ - 2 * K.SPINE_CLEARANCE * U
        size = min(avail * 0.95, 14)
        cx = sx + sw_ / 2
        cy = Hc / 2
        # text runs top-to-bottom (rotate 90) as is standard for US books
        s = f"{K.TITLE.upper()}  •  {K.AUTHOR}"
        out.append(f'<text x="{cx:.2f}" y="{cy:.2f}" font-family="Fredoka" font-weight="700" '
                   f'font-size="{size:.2f}" text-anchor="middle" dominant-baseline="central" fill="{NAVY}" '
                   f'transform="rotate(90 {cx:.2f} {cy:.2f})">{s}</text>')
    return "".join(out)


def build(page_count, thumbs, out_pdf, out_png, guides_png=None):
    spine_w, w_in, h_in = dims(page_count)
    Wc, Hc = w_in * U, h_in * U
    b = K.COVER_BLEED * U
    Wt = K.TRIM_W * U
    sw_ = spine_w * U
    sx = b + Wt
    fx = sx + sw_
    defs = (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#7FD3F7"/><stop offset="0.75" stop-color="#D4F3FF"/>'
            f'</linearGradient></defs>')
    back, barcode = back_cover(Wt, Hc, thumbs)
    body = back + front_cover(fx, Wt, Hc) + spine(sx, sw_, Hc, page_count)
    ax, ay = fx + Wt / 2, b + K.TRIM_H * U - 55
    author = (R(ax - 170, ay - 32, 340, 48, rx=24, fill=NAVY, sw=0) +
              text(ax, ay + 2, K.AUTHOR, 26, family="Nunito", weight=900, fill=A.WHITE))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_in:.4f}in" height="{h_in:.4f}in" '
           f'viewBox="0 0 {Wc:.2f} {Hc:.2f}">{defs}{body}{author}</svg>')
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=out_pdf)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=out_png, output_width=int(w_in * 150))
    if guides_png:
        # preview with trim, safe-zone, spine and barcode guides (NOT for upload)
        g = []
        g.append(f'<rect x="{b}" y="{b}" width="{Wc - 2*b:.2f}" height="{Hc - 2*b:.2f}" fill="none" stroke="red" stroke-width="2"/>')
        s = K.SAFE * U
        for px in (b, fx):
            g.append(f'<rect x="{px + s:.2f}" y="{b + s:.2f}" width="{Wt - 2*s:.2f}" height="{K.TRIM_H*U - 2*s:.2f}" '
                     f'fill="none" stroke="magenta" stroke-width="2" stroke-dasharray="8 6"/>')
        g.append(f'<rect x="{sx:.2f}" y="0" width="{sw_:.2f}" height="{Hc}" fill="none" stroke="blue" stroke-width="2"/>')
        bx, by_, bw, bh = barcode
        g.append(f'<rect x="{bx:.2f}" y="{by_:.2f}" width="{bw:.2f}" height="{bh:.2f}" fill="none" stroke="orange" stroke-width="3"/>')
        svg_g = svg[:svg.rfind("</svg>")] + "".join(g) + "</svg>"
        cairosvg.svg2png(bytestring=svg_g.encode(), write_to=guides_png, output_width=int(w_in * 100))
    return dict(spine_in=spine_w, width_in=w_in, height_in=h_in)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, ".")
    import art_farm
    th = [art_farm.ITEMS[0][1]()] * 3
    print(build(108, th, "/tmp/claude-0/s/786667836069/scratchpad/cover_test.pdf",
                "/tmp/claude-0/s/786667836069/scratchpad/cover_test.png",
                "/tmp/claude-0/s/786667836069/scratchpad/cover_guides.png"))

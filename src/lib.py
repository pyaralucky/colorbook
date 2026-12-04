"""Shared vector drawing toolkit for the colouring book.

Every illustration is built from simple SVG primitives with:
  * pure black (#000) strokes, pure white (#fff) fills - never grey
  * thick rounded outlines so lines are easy to colour inside
  * painter's-algorithm layering (later shapes cover earlier ones)

Canvas: 1000 x 1150 user units (portrait). It is placed on the page
at 7.0 in wide, so 10 units ~= 0.07 in (about 5 pt).
"""
import math

W, H = 1000, 1150
SW = 10       # main outline width
SWD = 7       # inner detail line width
INK = "#000"
PAPER = "#fff"

# --------------------------------------------------------------- primitives

def _attrs(fill=PAPER, sw=SW, extra=""):
    return (f'fill="{fill}" stroke="{INK}" stroke-width="{sw}" '
            f'stroke-linejoin="round" stroke-linecap="round" {extra}')


def C(cx, cy, r, fill=PAPER, sw=SW):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {_attrs(fill, sw)}/>'


def E(cx, cy, rx, ry, rot=0, fill=PAPER, sw=SW):
    t = f'transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'{_attrs(fill, sw, t)}/>')


def R(x, y, w, h, rx=0, fill=PAPER, sw=SW, rot=0):
    t = f'transform="rotate({rot} {x + w/2} {y + h/2})"' if rot else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{rx}" {_attrs(fill, sw, t)}/>')


def P(d, fill=PAPER, sw=SW):
    """Closed/filled path (white by default)."""
    return f'<path d="{d}" {_attrs(fill, sw)}/>'


def Ln(d, sw=SWD):
    """Open line (no fill) - for details such as smiles or fur marks."""
    return f'<path d="{d}" {_attrs("none", sw)}/>'


def Dot(cx, cy, r):
    """Small solid black dot (eyes, nostrils). Kept small on purpose."""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{INK}" stroke="none"/>'


def G(items, x=0, y=0, s=1.0, rot=0, flip=False):
    """Group items with a translate/scale/rotate (flip = mirror horizontally)."""
    if isinstance(items, str):
        items = [items]
    sx = -s if flip else s
    tf = f'translate({x:.1f} {y:.1f}) rotate({rot}) scale({sx:.3f} {s:.3f})'
    return f'<g transform="{tf}">' + "".join(items) + "</g>"


# ------------------------------------------------------------ face features

def eye(x, y, s=1.0):
    """Cute eye: black oval with a white sparkle."""
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{13*s:.1f}" ry="{17*s:.1f}" fill="{INK}"/>'
            f'<circle cx="{x + 4*s:.1f}" cy="{y - 6*s:.1f}" r="{5*s:.1f}" fill="{PAPER}"/>')


def closed_eye(x, y, s=1.0):
    """Happy closed eye (upside-down U)."""
    return Ln(f"M{x-16*s},{y+4*s} Q{x},{y-14*s} {x+16*s},{y+4*s}", sw=SWD + 1)


def sleepy_eye(x, y, s=1.0):
    """Sleeping eye (U shape)."""
    return Ln(f"M{x-16*s},{y-4*s} Q{x},{y+12*s} {x+16*s},{y-4*s}", sw=SWD + 1)


def smile(x, y, w=30, depth=None, sw=SWD):
    d = depth if depth is not None else w * 0.55
    return Ln(f"M{x - w},{y} Q{x},{y + d} {x + w},{y}", sw=sw)


def w_mouth(x, y, w=18, sw=SWD):
    """Little 'w' shaped mouth used for cats, bunnies, etc."""
    return Ln(f"M{x - 2*w},{y} Q{x - w},{y + w*1.1} {x},{y} Q{x + w},{y + w*1.1} {x + 2*w},{y}", sw=sw)


def open_mouth(x, y, w=26, h=24):
    """Happy open mouth (D shape) with a tongue outline."""
    return (P(f"M{x-w},{y} Q{x},{y + h*2.0} {x+w},{y} Z", sw=SWD) +
            Ln(f"M{x - w*0.5},{y + h*0.85} Q{x},{y + h*0.35} {x + w*0.5},{y + h*0.85}", sw=SWD - 2))


def cheek(x, y, s=1.0):
    """Blush shown as a small outlined oval (no grey fill)."""
    return E(x, y, 16*s, 10*s, fill="none", sw=SWD - 3)


# ---------------------------------------------------------- scene elements

def ground(y, x0=40, x1=960, wav=14):
    """Gentle hill line across the bottom."""
    d = f"M{x0},{y}"
    n = 6
    step = (x1 - x0) / n
    for i in range(n):
        xa = x0 + step * (i + 0.5)
        xb = x0 + step * (i + 1)
        d += f" Q{xa},{y - wav if i % 2 == 0 else y + wav} {xb},{y}"
    return Ln(d, sw=SW)


def grass(x, y, s=1.0):
    return Ln(f"M{x - 18*s},{y} L{x - 10*s},{y - 26*s} L{x - 2*s},{y} "
              f"L{x + 6*s},{y - 34*s} L{x + 14*s},{y} L{x + 22*s},{y - 22*s} L{x + 28*s},{y}",
              sw=SWD)


def sun(x, y, r=60, rays=10):
    out = []
    for i in range(rays):
        a = 2 * math.pi * i / rays
        x1, y1 = x + math.cos(a) * (r + 18), y + math.sin(a) * (r + 18)
        x2, y2 = x + math.cos(a) * (r + 46), y + math.sin(a) * (r + 46)
        out.append(Ln(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", sw=SW))
    out.append(C(x, y, r))
    return "".join(out)


def cloud(x, y, s=1.0):
    d = (f"M{x - 90*s},{y + 30*s} "
         f"Q{x - 120*s},{y + 30*s} {x - 112*s},{y} "
         f"Q{x - 104*s},{y - 34*s} {x - 62*s},{y - 26*s} "
         f"Q{x - 46*s},{y - 72*s} {x},{y - 60*s} "
         f"Q{x + 40*s},{y - 78*s} {x + 62*s},{y - 34*s} "
         f"Q{x + 112*s},{y - 40*s} {x + 114*s},{y} "
         f"Q{x + 118*s},{y + 30*s} {x + 86*s},{y + 30*s} Z")
    return P(d)


def flower(x, y, s=1.0, petals=5, stem=70):
    out = []
    if stem:
        out.append(Ln(f"M{x},{y} Q{x - 6*s},{y + stem*s*0.5} {x},{y + stem*s}", sw=SWD))
        out.append(P(f"M{x - 2*s},{y + stem*s*0.65} Q{x - 34*s},{y + stem*s*0.45} "
                     f"{x - 38*s},{y + stem*s*0.7} Q{x - 18*s},{y + stem*s*0.8} "
                     f"{x - 2*s},{y + stem*s*0.65} Z", sw=SWD))
    for i in range(petals):
        a = 360 * i / petals
        out.append(G(E(0, -22*s, 15*s, 22*s, sw=SWD), x, y, 1, rot=a))
    out.append(C(x, y, 13*s, sw=SWD))
    return "".join(out)


def tulip(x, y, s=1.0):
    return (Ln(f"M{x},{y} L{x},{y + 80*s}", sw=SWD) +
            P(f"M{x},{y + 60*s} Q{x + 30*s},{y + 30*s} {x + 34*s},{y + 50*s} "
              f"Q{x + 22*s},{y + 66*s} {x},{y + 66*s} Z", sw=SWD) +
            P(f"M{x - 26*s},{y - 40*s} L{x - 13*s},{y - 18*s} L{x},{y - 44*s} "
              f"L{x + 13*s},{y - 18*s} L{x + 26*s},{y - 40*s} "
              f"Q{x + 30*s},{y + 4*s} {x},{y + 4*s} Q{x - 30*s},{y + 4*s} {x - 26*s},{y - 40*s} Z",
              sw=SWD))


def heart(x, y, s=1.0, sw=SWD):
    return P(f"M{x},{y + 26*s} C{x - 40*s},{y - 2*s} {x - 30*s},{y - 34*s} {x},{y - 16*s} "
             f"C{x + 30*s},{y - 34*s} {x + 40*s},{y - 2*s} {x},{y + 26*s} Z", sw=sw)


def star(x, y, r=30, sw=SWD, rot=0):
    pts = []
    for i in range(10):
        a = math.radians(rot - 90 + 36 * i)
        rr = r if i % 2 == 0 else r * 0.48
        pts.append(f"{x + math.cos(a)*rr:.1f},{y + math.sin(a)*rr:.1f}")
    return P("M" + " L".join(pts) + " Z", sw=sw)


def tree(x, y, s=1.0):
    """Round friendly tree; (x, y) is the base of the trunk."""
    return (P(f"M{x - 28*s},{y} L{x - 20*s},{y - 150*s} L{x + 20*s},{y - 150*s} L{x + 28*s},{y} Z") +
            C(x - 60*s, y - 190*s, 70*s) + C(x + 60*s, y - 190*s, 70*s) + C(x, y - 250*s, 85*s) +
            Ln(f"M{x - 70*s},{y - 160*s} Q{x},{y - 120*s} {x + 70*s},{y - 160*s}", sw=0.1) )


def bush(x, y, s=1.0):
    return P(f"M{x - 90*s},{y} Q{x - 110*s},{y - 50*s} {x - 60*s},{y - 60*s} "
             f"Q{x - 40*s},{y - 100*s} {x},{y - 80*s} Q{x + 40*s},{y - 104*s} {x + 62*s},{y - 60*s} "
             f"Q{x + 110*s},{y - 52*s} {x + 90*s},{y} Z")


def rock(x, y, s=1.0):
    return P(f"M{x - 60*s},{y} Q{x - 64*s},{y - 40*s} {x - 20*s},{y - 50*s} "
             f"Q{x + 30*s},{y - 60*s} {x + 58*s},{y - 24*s} Q{x + 70*s},{y} {x + 60*s},{y} Z")


def mushroom(x, y, s=1.0):
    return (P(f"M{x - 18*s},{y} L{x - 14*s},{y - 44*s} L{x + 14*s},{y - 44*s} L{x + 18*s},{y} Z", sw=SWD) +
            P(f"M{x - 52*s},{y - 40*s} Q{x - 50*s},{y - 100*s} {x},{y - 100*s} "
              f"Q{x + 50*s},{y - 100*s} {x + 52*s},{y - 40*s} Z", sw=SWD) +
            C(x - 20*s, y - 68*s, 9*s, sw=SWD - 2) + C(x + 18*s, y - 76*s, 11*s, sw=SWD - 2))


def leaf(x, y, s=1.0, rot=0):
    return G([P("M0,0 Q30,-30 0,-80 Q-30,-30 0,0 Z", sw=SWD), Ln("M0,-8 L0,-66", sw=SWD - 3)],
             x, y, s, rot)


def bubble(x, y, r=18):
    return C(x, y, r, sw=SWD - 1) + Ln(f"M{x - r*0.45},{y - r*0.2} Q{x - r*0.4},{y - r*0.55} {x - r*0.05},{y - r*0.55}",
                                         sw=SWD - 3)


def waves(y, x0=40, x1=960, amp=18, n=8, sw=SW):
    step = (x1 - x0) / n
    d = f"M{x0},{y}"
    for i in range(n):
        d += f" q{step/4:.1f},{-amp} {step/2:.1f},0 q{step/4:.1f},{amp} {step/2:.1f},0"
    return Ln(d, sw=sw)


def seaweed(x, y, s=1.0, h=220):
    d = (f"M{x - 14*s},{y} Q{x - 40*s},{y - h*0.25*s} {x - 10*s},{y - h*0.5*s} "
         f"Q{x + 20*s},{y - h*0.75*s} {x},{y - h*s} "
         f"Q{x + 40*s},{y - h*0.75*s} {x + 14*s},{y - h*0.5*s} "
         f"Q{x - 10*s},{y - h*0.25*s} {x + 14*s},{y} Z")
    return P(d, sw=SWD)


def shell(x, y, s=1.0, rot=0):
    return G([P("M-40,0 Q-44,-50 0,-56 Q44,-50 40,0 Q0,14 -40,0 Z", sw=SWD),
              Ln("M0,4 L0,-50 M-20,2 L-14,-46 M20,2 L14,-46", sw=SWD - 3)], x, y, s, rot)


def butterfly(x, y, s=1.0, rot=0):
    return G([E(-26, -16, 26, 22, rot=-20, sw=SWD), E(26, -16, 26, 22, rot=20, sw=SWD),
              E(-20, 18, 18, 15, rot=20, sw=SWD), E(20, 18, 18, 15, rot=-20, sw=SWD),
              E(0, 0, 7, 30, sw=SWD), Ln("M-3,-28 Q-12,-50 -20,-52 M3,-28 Q12,-50 20,-52", sw=SWD - 3)],
             x, y, s, rot)


def moon(x, y, r=60):
    return P(f"M{x},{y - r} A{r},{r} 0 1,0 {x},{y + r} A{r*0.72},{r*0.82} 0 1,1 {x},{y - r} Z")


def frame():
    """Optional rounded border around the colouring area."""
    return R(14, 14, W - 28, H - 28, rx=40, fill="none", sw=SW)


def _wrap(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}">'
            f'<rect x="0" y="0" width="{W}" height="{H}" fill="{PAPER}"/>'
            f'{body}</svg>')


def ink_bbox(body):
    """Bounding box of all ink in user units (rendered at 1 px / unit)."""
    import io
    import cairosvg
    from PIL import Image, ImageOps
    png = cairosvg.svg2png(bytestring=_wrap(body).encode(), output_width=W, output_height=H)
    im = Image.open(io.BytesIO(png)).convert("L")
    bb = ImageOps.invert(im).point(lambda v: 255 if v > 40 else 0).getbbox()
    return bb  # (x0, y0, x1, y1)


PAD = 52          # gap between artwork and frame
MAX_SCALE = 1.45  # don't blow tiny drawings up too far (keeps line weight sane)


def page(items, border=True, fit=True):
    """Assemble a full illustration. With fit=True the artwork is scaled and
    centred so it fills the framed area consistently on every page."""
    body = "".join(items)
    if fit:
        bb = ink_bbox(body)
        if bb:
            x0, y0, x1, y1 = bb
            bw, bh = x1 - x0, y1 - y0
            aw, ah = W - 2 * (14 + PAD), H - 2 * (14 + PAD)
            s = min(aw / bw, ah / bh, MAX_SCALE)
            tx = (W - bw * s) / 2 - x0 * s
            ty = (H - bh * s) / 2 - y0 * s
            body = f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{body}</g>'
    fr = frame() if border else ""
    return _wrap(body + fr)

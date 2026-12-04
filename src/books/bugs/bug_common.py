"""Shared characters for the Bug book (black outline on white, lib style).

House rules for every page:
  * Original chibi bugs with friendly faces (big eyes, smiles). Nothing scary:
    no fangs, stingers kept tiny, spiders round and cute.
  * No trademarked characters (no famous film/TV bugs or bees).
  * Big open areas to colour, thick lines (SW / SWD), white fills only, no text.
  * Every character is drawn with its base at y=0, centred on x=0, about
    300 units tall at s=1, and takes an optional colour dict (used on the cover).
"""
import math
from lib import *
from books.unicorns.mag_common import tube, sparkle, girl, rainbow  # noqa: F401  (shared with Book 4)


def _c(defaults, col):
    c = dict(defaults)
    c.update(col or {})
    return c


def bug_face(x, y, s=1.0, eyes="open", mouth="smile"):
    """Eyes, cheeks and mouth centred at (x, y)."""
    out = []
    if eyes == "open":
        out += [eye(x - 26*s, y, 0.85*s), eye(x + 26*s, y, 0.85*s)]
    elif eyes == "closed":
        out += [closed_eye(x - 26*s, y + 2*s, 0.8*s), closed_eye(x + 26*s, y + 2*s, 0.8*s)]
    else:
        out += [sleepy_eye(x - 26*s, y, 0.8*s), sleepy_eye(x + 26*s, y, 0.8*s)]
    out += [cheek(x - 46*s, y + 24*s, 0.8*s), cheek(x + 46*s, y + 24*s, 0.8*s)]
    if mouth == "open":
        out.append(open_mouth(x, y + 26*s, 16*s, 13*s))
    else:
        out.append(smile(x, y + 26*s, 14*s, sw=SWD - 1))
    return "".join(out)


def antenna(x0, y0, x1, y1, bend=20, knob=13, fill=PAPER):
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    return Ln(f"M{x0},{y0} Q{mx},{my} {x1},{y1}", sw=SWD) + C(x1, y1, knob, sw=SWD - 1, fill=fill)


def band(cx, cy, rx, ry, x0, x1, fill=PAPER, sw=SWD):
    """Vertical stripe across an ellipse between x0 and x1 (relative to cx)."""
    def yy(x):
        return ry * math.sqrt(max(0.0, 1 - (x / rx) ** 2))
    n = 8
    top = [(x0 + (x1 - x0) * i / n) for i in range(n + 1)]
    d = "M" + " L".join(f"{cx + x:.1f},{cy - yy(x):.1f}" for x in top)
    d += " L" + " L".join(f"{cx + x:.1f},{cy + yy(x):.1f}" for x in reversed(top)) + " Z"
    return P(d, fill=fill, sw=sw)


# ------------------------------------------------------------------ Ladybird
def ladybird(x=0, y=0, s=1.0, flip=False, eyes="open", col=None):
    """Side-on ladybird facing right, ~300 wide x 240 tall."""
    c = _c(dict(shell=PAPER, spot=PAPER, head=PAPER, leg=PAPER), col)
    p = []
    for lx in (-80, 0, 80):                                                # legs
        p.append(tube(f"M{lx},-30 L{lx - 12},8", 18, fill=c["leg"]))
    p.append(antenna(150, -120, 140, -205, bend=-25, fill=c["head"]))
    p.append(antenna(185, -118, 225, -195, bend=20, fill=c["head"]))
    p.append(P("M-150,-22 Q-165,-235 0,-238 Q160,-235 152,-22 Q0,8 -150,-22 Z", fill=c["shell"]))
    p.append(Ln("M0,-236 Q8,-120 0,-8", sw=SWD))                         # wing split
    for sx, sy, r in ((-75, -160, 26), (75, -160, 26), (-100, -78, 22), (100, -78, 22),
                      (-40, -90, 15), (40, -90, 15)):
        p.append(C(sx, sy, r, sw=SWD, fill=c["spot"]))
    p.append(C(170, -78, 66, fill=c["head"]))                              # head
    p.append(bug_face(180, -82, 0.75, eyes=eyes))
    return G(p, x, y, s, flip=flip)


# ------------------------------------------------------------------ Bee
def bee(x=0, y=0, s=1.0, flip=False, eyes="open", col=None):
    """Chubby flying bee facing right, ~330 wide x 300 tall (base ~ y=0)."""
    c = _c(dict(body=PAPER, stripe=PAPER, wing=PAPER, head=PAPER), col)
    p = [E(-40, -235, 50, 72, rot=-25, fill=c["wing"]), E(30, -242, 50, 72, rot=20, fill=c["wing"])]
    p.append(Ln("M-36,-200 Q-46,-240 -56,-270", sw=SWD - 3) + Ln("M28,-205 Q38,-245 46,-275", sw=SWD - 3))
    p.append(P("M-150,-120 L-185,-108 L-150,-96 Z", sw=SWD))             # tiny stinger
    for lx in (-50, 0, 50):
        p.append(tube(f"M{lx},-50 L{lx - 8},-10", 16, fill=c["head"]))
    p.append(E(-10, -115, 145, 100, fill=c["body"]))
    p.append(band(-10, -115, 145, 100, -70, -30, fill=c["stripe"]))
    p.append(band(-10, -115, 145, 100, 10, 50, fill=c["stripe"]))
    p.append(antenna(140, -190, 120, -268, bend=-25, fill=c["head"]))
    p.append(antenna(178, -186, 215, -258, bend=20, fill=c["head"]))
    p.append(C(158, -130, 72, fill=c["head"]))
    p.append(bug_face(165, -134, 0.8, eyes=eyes))
    return G(p, x, y, s, flip=flip)


# ------------------------------------------------------------------ Butterfly
def butterfly_c(x=0, y=0, s=1.0, rot=0, eyes="open", col=None):
    """Front-facing butterfly, ~440 wide x 330 tall, base ~ y=0."""
    c = _c(dict(wing1=PAPER, wing2=PAPER, spot=PAPER, body=PAPER), col)
    half_hi = [P("M-12,-200 Q-110,-370 -205,-300 Q-250,-210 -160,-150 Q-70,-130 -12,-165 Z", fill=c["wing1"]),
               C(-140, -255, 36, sw=SWD, fill=c["spot"]), C(-75, -195, 18, sw=SWD, fill=c["spot"]),
               C(-185, -200, 14, sw=SWD, fill=c["spot"])]
    half_lo = [P("M-12,-150 Q-140,-160 -165,-80 Q-160,-2 -85,-10 Q-20,-30 -12,-115 Z", fill=c["wing2"]),
               C(-100, -75, 24, sw=SWD, fill=c["spot"])]
    p = [G(half_lo), G(half_lo, flip=True), G(half_hi), G(half_hi, flip=True)]
    p.append(tube("M0,-220 L0,-25", 44, fill=c["body"]))
    p.append(antenna(-14, -300, -70, -380, bend=-10, fill=c["body"]))
    p.append(antenna(14, -300, 70, -380, bend=10, fill=c["body"]))
    p.append(C(0, -268, 50, fill=c["body"]))
    p.append(bug_face(0, -272, 0.6, eyes=eyes))
    return G(p, x, y, s, rot=rot)


# ------------------------------------------------------------------ Caterpillar
def caterpillar(x=0, y=0, s=1.0, flip=False, n=5, eyes="open", col=None):
    """Wiggly caterpillar facing right, head on the right. ~ (110*n + 150) wide."""
    c = _c(dict(body=PAPER, alt=PAPER, head=PAPER, foot=PAPER), col)
    p = []
    segs = []
    for i in range(n):
        sx = -i * 95
        sy = -88 - 22 * math.sin(i * 1.3)
        segs.append((sx, sy))
    for i, (sx, sy) in enumerate(reversed(segs)):
        p.append(tube(f"M{sx - 16},{sy + 40} L{sx - 22},-12", 14, fill=c["foot"]) + tube(f"M{sx + 16},{sy + 40} L{sx + 22},-12", 14, fill=c["foot"]))
        p.append(C(sx, sy, 62, fill=c["alt"] if (n - 1 - i) % 2 else c["body"]))
    p.append(antenna(80, -205, 60, -280, bend=-25, fill=c["head"]))
    p.append(antenna(122, -208, 150, -278, bend=20, fill=c["head"]))
    p.append(C(100, -140, 80, fill=c["head"]))
    p.append(bug_face(108, -142, 0.85, eyes=eyes))
    return G(p, x, y, s, flip=flip)


# ------------------------------------------------------------------ Snail
def snail(x=0, y=0, s=1.0, flip=False, eyes="open", col=None):
    """Snail facing right, spiral shell, ~380 wide x 280 tall."""
    c = _c(dict(shell=PAPER, body=PAPER), col)
    p = [P("M-170,0 Q-180,-42 -125,-42 L70,-42 Q95,-160 150,-188 Q222,-200 222,-130 "
           "Q215,-55 195,-18 Q182,0 150,0 Z", fill=c["body"])]
    p.append(Ln("M150,-180 Q135,-225 128,-262", sw=SWD) + Ln("M188,-178 Q200,-222 210,-255", sw=SWD))
    p.append(C(126, -272, 20, sw=SWD, fill=c["body"]) + C(212, -265, 20, sw=SWD, fill=c["body"]))
    p.append(eye(128, -272, 0.6) + eye(213, -265, 0.6) if eyes == "open" else
             closed_eye(126, -270, 0.6) + closed_eye(212, -263, 0.6))
    p.append(smile(185, -120, 14, sw=SWD - 1) + cheek(208, -138, 0.7))
    p.append(C(-30, -150, 112, fill=c["shell"]))
    pts = []
    for i in range(70):
        t = i / 69 * 3.2 * math.pi
        r = 8 + 92 * i / 69
        pts.append(f"{-30 + r*math.cos(t + 1.2):.1f},{-150 + r*math.sin(t + 1.2):.1f}")
    p.append(Ln("M" + " L".join(pts), sw=SWD))
    return G(p, x, y, s, flip=flip)


# ------------------------------------------------------------------ Plants
def daisy(x, y, s=1.0, petals=8, stem=220, col=None):
    """Big flower head at (x, y - stem*s) on a stem rooted at (x, y)."""
    c = _c(dict(petal=PAPER, centre=PAPER, leaf=PAPER), col)
    h = stem
    p = [tube(f"M0,0 Q-14,{-h*0.5} 0,{-h}", 16, fill=c["leaf"]),
         P(f"M-4,{-h*0.35} Q-70,{-h*0.55} -95,{-h*0.4} Q-60,{-h*0.25} -4,{-h*0.35} Z", sw=SWD, fill=c["leaf"]),
         P(f"M4,{-h*0.55} Q70,{-h*0.75} 95,{-h*0.6} Q60,{-h*0.45} 4,{-h*0.55} Z", sw=SWD, fill=c["leaf"])]
    for i in range(petals):
        p.append(G(E(0, -48, 24, 42, sw=SWD, fill=c["petal"]), 0, -h, 1, rot=360 * i / petals))
    p.append(C(0, -h, 34, fill=c["centre"]))
    return G(p, x, y, s)


def big_leaf(x, y, s=1.0, rot=0, fill=PAPER):
    return G([P("M0,0 Q90,-80 0,-230 Q-90,-80 0,0 Z", fill=fill),
              Ln("M0,-10 L0,-200 M0,-70 L40,-110 M0,-70 L-40,-110 M0,-130 L32,-165 M0,-130 L-32,-165", sw=SWD - 3)],
             x, y, s, rot)


def grass_tufts(y, xs, s=1.0):
    return "".join(grass(gx, y, s) for gx in xs)

"""Shared helpers for the vehicle book (black outline on white, same style as lib).

House rules for every vehicle picture:
  * Vehicles have NO faces (no eyes on windscreens or fronts) - this keeps the
    art clearly original. Cuteness comes from round chunky shapes and from a
    friendly animal DRIVER peeking out of a window (see driver()).
  * Big simple panels, chunky wheels, a few details only (lights, door line,
    a stripe or star) so every area is easy to colour.
  * No text, letters or numbers anywhere.
"""
import math
from lib import *


def wheel(x, y, r=60, spokes=0):
    """Chunky tyre with hub cap. spokes>0 adds simple spokes (bikes, trains)."""
    out = [C(x, y, r), C(x, y, r * 0.48, sw=SWD)]
    for i in range(spokes):
        a = 2 * math.pi * i / spokes
        out.append(Ln(f"M{x + math.cos(a)*r*0.48:.1f},{y + math.sin(a)*r*0.48:.1f} "
                      f"L{x + math.cos(a)*r*0.86:.1f},{y + math.sin(a)*r*0.86:.1f}", sw=SWD - 2))
    out.append(C(x, y, r * 0.16, sw=SWD - 2))
    return "".join(out)


def window(x, y, w, h, rx=22):
    return R(x, y, w, h, rx=rx, sw=SWD)


def headlight(x, y, r=22):
    return C(x, y, r, sw=SWD) + C(x, y, r * 0.45, sw=SWD - 3)


def siren(x, y, s=1.0):
    """Dome light with little flash lines (fire engine, police, ambulance)."""
    return G([R(-34, -10, 68, 22, rx=6, sw=SWD), P("M-24,-10 Q-24,-50 0,-50 Q24,-50 24,-10 Z", sw=SWD),
              Ln("M-48,-40 L-70,-58 M48,-40 L70,-58 M0,-64 L0,-90", sw=SWD)], x, y, s)


def puff(x, y, s=1.0):
    """Little smoke / exhaust puff."""
    return G([C(0, 0, 24), C(30, -14, 30), C(66, -2, 22)], x, y, s)


def speed_lines(x, y, s=1.0, n=3):
    out = []
    for i in range(n):
        out.append(Ln(f"M0,{i*40} L{-90 + i*20},{i*40}", sw=SWD))
    return G(out, x, y, s)


def road(y, x0=20, x1=980):
    """Flat road: top edge plus dashed centre markings (outlined, not solid)."""
    out = [Ln(f"M{x0},{y} L{x1},{y}", sw=SW)]
    for xd in range(x0 + 40, x1 - 80, 170):
        out.append(R(xd, y + 40, 90, 18, rx=9, sw=SWD - 2))
    return "".join(out)


def rails(y, x0=20, x1=980):
    """Train track seen from the side: rail line with sleepers below."""
    out = [Ln(f"M{x0},{y} L{x1},{y}", sw=SW)]
    for xs in range(x0 + 10, x1 - 40, 90):
        out.append(R(xs, y + 6, 56, 22, rx=5, sw=SWD - 2))
    return "".join(out)


# ------------------------------------------------------------- drivers
# A small friendly animal head, centre (x, y), about 130 units wide at s=1.
# kinds: bear, bunny, cat, dog, pig, panda, fox, mouse, lion, monkey

def driver(kind="bear", x=0, y=0, s=1.0, flip=False, hat=None):
    p = []
    if kind == "bunny":
        p += [E(-24, -95, 18, 48), E(24, -95, 18, 48), E(-24, -92, 7, 30, sw=SWD - 3), E(24, -92, 7, 30, sw=SWD - 3)]
    elif kind in ("bear", "panda", "monkey"):
        p += [C(-46, -44, 22), C(46, -44, 22)]
        if kind == "monkey":
            p = [C(-62, 4, 22), C(62, 4, 22)]
    elif kind in ("cat", "fox"):
        p += [P("M-58,-20 L-50,-82 L-12,-50 Z"), P("M58,-20 L50,-82 L12,-50 Z")]
    elif kind == "mouse":
        p += [C(-50, -46, 32), C(50, -46, 32), C(-50, -46, 16, sw=SWD - 3), C(50, -46, 16, sw=SWD - 3)]
    elif kind == "pig":
        p += [P("M-50,-30 L-52,-72 L-18,-52 Z"), P("M50,-30 L52,-72 L18,-52 Z")]
    elif kind == "lion":
        for i in range(12):
            a = 2 * math.pi * i / 12
            p.append(C(math.cos(a) * 62, math.sin(a) * 58, 26))
    p.append(E(0, 0, 64, 58))                                   # face
    if kind == "dog":
        p += [E(-62, 4, 18, 36, rot=15), E(62, 4, 18, 36, rot=-15)]
    if kind == "panda":
        p += [E(-24, -6, 15, 19, rot=-25, fill="none", sw=SWD - 2), E(24, -6, 15, 19, rot=25, fill="none", sw=SWD - 2)]
    if kind == "monkey":
        p.append(E(0, 26, 40, 22, sw=SWD - 2))
    if kind == "fox":
        p.append(Ln("M-60,8 Q-30,20 0,46 Q30,20 60,8", sw=SWD - 3))
    p += [eye(-22, -8, 0.8), eye(22, -8, 0.8)]
    if kind == "pig":
        p += [E(0, 20, 22, 15, sw=SWD - 2), Dot(-7, 20, 3.5), Dot(7, 20, 3.5)]
    elif kind in ("cat", "bunny", "mouse", "fox", "lion"):
        p += [P("M-6,12 L6,12 L0,19 Z", sw=4), w_mouth(0, 22, 8, sw=SWD - 3)]
    else:
        p += [E(0, 12, 9, 6, fill=INK, sw=2), smile(0, 22, 14, sw=SWD - 3)]
    p += [cheek(-38, 18, 0.7), cheek(38, 18, 0.7)]
    if hat == "cap":
        p.append(P("M-58,-38 Q-56,-84 0,-86 Q56,-84 58,-38 Z") + Ln("M30,-40 Q70,-44 92,-34", sw=SW))
    elif hat == "helmet":
        p.append(P("M-66,-26 Q-62,-92 0,-94 Q62,-92 66,-26 Q0,-40 -66,-26 Z"))
    return G(p, x, y, s, flip=flip)

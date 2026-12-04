"""Jungle animals (10)."""
import math
import random
from lib import *

# ------------------------------------------------------------ local helpers

_cid = [0]


def ell_d(cx, cy, rx, ry):
    return (f"M{cx - rx},{cy} A{rx},{ry} 0 1,0 {cx + rx},{cy} "
            f"A{rx},{ry} 0 1,0 {cx - rx},{cy} Z")


def rect_d(x, y, w, h):
    return f"M{x},{y} L{x + w},{y} L{x + w},{y + h} L{x},{y + h} Z"


def clip(d, items):
    """Draw items clipped to path d."""
    _cid[0] += 1
    i = f"cj{_cid[0]}"
    return (f'<defs><clipPath id="{i}"><path d="{d}"/></clipPath></defs>'
            f'<g clip-path="url(#{i})">' + "".join(items) + "</g>")


def wedge(x0, y0, x1, y1, w, bend=0, sw=SWD):
    """Tapered stripe from a base (x0,y0) of width w to a point (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    b1 = (x0 + nx * w / 2, y0 + ny * w / 2)
    b2 = (x0 - nx * w / 2, y0 - ny * w / 2)
    mx, my = (x0 + x1) / 2 + nx * bend, (y0 + y1) / 2 + ny * bend
    c1 = (mx + nx * w * 0.4, my + ny * w * 0.4)
    c2 = (mx - nx * w * 0.4, my - ny * w * 0.4)
    return P(f"M{b1[0]:.1f},{b1[1]:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {x1:.1f},{y1:.1f} "
             f"Q{c2[0]:.1f},{c2[1]:.1f} {b2[0]:.1f},{b2[1]:.1f} Z", sw=sw)


def blob(x, y, r, seed=0, n=6, sw=SWD):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.25, 0.25)
        rr = r * rnd.uniform(0.78, 1.15)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2)
            for i in range(n)]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for i in range(n):
        d += f" Q{pts[i][0]:.1f},{pts[i][1]:.1f} {mids[i][0]:.1f},{mids[i][1]:.1f}"
    return P(d + " Z", sw=sw)


def tube(d, w, sw=SW):
    """Outlined tube along a path (limbs, tails, vines, branches)."""
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 2 * sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def U(shapes, sw=SW):
    """Union outline of several circles/ellipses (no inner overlap lines)."""
    a, b = [], []
    for s in shapes:
        if s[0] == "c":
            a.append(C(*s[1:], sw=sw * 2))
            b.append(C(*s[1:], sw=0))
        else:
            a.append(E(*s[1:], sw=sw * 2))
            b.append(E(*s[1:], sw=0))
    return "".join(a + b)


def drop(x, y, s=1.0):
    return P(f"M{x},{y - 30*s} C{x + 8*s},{y - 10*s} {x + 22*s},{y + 2*s} {x + 20*s},{y + 14*s} "
             f"A{20*s},{20*s} 0 0,1 {x - 20*s},{y + 14*s} "
             f"C{x - 22*s},{y + 2*s} {x - 8*s},{y - 10*s} {x},{y - 30*s} Z", sw=SWD)


def big_leaf(x, y, s=1.0, rot=0):
    return G([P("M0,0 Q75,-60 42,-150 Q22,-192 0,-212 Q-22,-192 -42,-150 Q-75,-60 0,0 Z"),
              Ln("M0,-12 L0,-182", sw=SWD - 1),
              Ln("M0,-70 L34,-102 M0,-70 L-34,-102 M0,-120 L24,-148 M0,-120 L-24,-148", sw=SWD - 2)],
             x, y, s, rot)


def blade(x, y, h, lean=0, w=30):
    return P(f"M{x - w},{y} Q{x - w * 0.6 + lean * 0.3},{y - h * 0.6} {x + lean},{y - h} "
             f"Q{x + w * 0.6 + lean * 0.3},{y - h * 0.6} {x + w},{y} Z", sw=SWD)


def lily_pad(x, y, s=1.0):
    rx, ry = 72 * s, 26 * s
    a1, a2 = -0.4, 0.4
    p1 = (x + rx * math.cos(a1), y + ry * math.sin(a1))
    p2 = (x + rx * math.cos(a2), y + ry * math.sin(a2))
    return P(f"M{x},{y} L{p1[0]:.1f},{p1[1]:.1f} A{rx},{ry} 0 1,0 {p2[0]:.1f},{p2[1]:.1f} Z", sw=SWD)


def lotus(x, y, s=1.0):
    return (P(f"M{x},{y} Q{x - 50*s},{y - 10*s} {x - 46*s},{y - 44*s} Q{x - 20*s},{y - 30*s} {x},{y} Z", sw=SWD) +
            P(f"M{x},{y} Q{x + 50*s},{y - 10*s} {x + 46*s},{y - 44*s} Q{x + 20*s},{y - 30*s} {x},{y} Z", sw=SWD) +
            P(f"M{x},{y} Q{x - 28*s},{y - 40*s} {x},{y - 74*s} Q{x + 28*s},{y - 40*s} {x},{y} Z", sw=SWD))


def cattail(x, y, h, s=1.0, lean=0):
    return (Ln(f"M{x},{y} Q{x + lean*0.3},{y - h*0.5} {x + lean},{y - h}", sw=SWD) +
            E(x + lean * 0.95, y - h * 0.86, 15 * s, 42 * s, rot=lean * 0.12) +
            P(f"M{x},{y} Q{x - 40*s},{y - h*0.35} {x - 60*s},{y - h*0.55} "
              f"Q{x - 22*s},{y - h*0.4} {x},{y - 6} Z", sw=SWD))


def acacia(x, y, s=1.0):
    k = lambda v: v * s
    trunk = P(f"M{x - k(22)},{y} L{x - k(12)},{y - k(170)} L{x - k(95)},{y - k(270)} "
              f"L{x - k(72)},{y - k(285)} L{x},{y - k(205)} L{x + k(72)},{y - k(292)} "
              f"L{x + k(94)},{y - k(278)} L{x + k(14)},{y - k(172)} L{x + k(22)},{y} Z")
    cy = y - k(300)
    canopy = P(f"M{x - k(170)},{cy} Q{x - k(205)},{cy - k(40)} {x - k(145)},{cy - k(62)} "
               f"Q{x - k(115)},{cy - k(105)} {x - k(45)},{cy - k(92)} Q{x},{cy - k(122)} {x + k(60)},{cy - k(96)} "
               f"Q{x + k(125)},{cy - k(110)} {x + k(152)},{cy - k(66)} Q{x + k(205)},{cy - k(44)} "
               f"{x + k(170)},{cy} Q{x},{cy + k(26)} {x - k(170)},{cy} Z")
    return trunk + canopy


def bamboo(x, yb, yt, w=48, leaves=()):
    out = []
    seg = 120
    y = yb
    while y - seg > yt - 1:
        out.append(R(x - w / 2, y - seg, w, seg, rx=12, sw=SWD + 1))
        y -= seg
    if y > yt:
        out.append(R(x - w / 2, yt, w, y - yt, rx=12, sw=SWD + 1))
    for (ly, side, rot) in leaves:
        out.append(bleaf(x + side * w / 2, ly, 1.0, rot, flip=side < 0))
    return "".join(out)


def bleaf(x, y, s=1.0, rot=0, flip=False):
    return G([P("M0,0 Q45,-24 130,-6 Q50,18 0,0 Z", sw=SWD), Ln("M10,-2 L110,-6", sw=SWD - 3)],
             x, y, s, rot, flip)


def stalk(x0, y0, x1, y1, w=40, node=95):
    """Diagonal bamboo stalk with node lines."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy * w / 2, ux * w / 2
    d = (f"M{x0 + nx:.1f},{y0 + ny:.1f} L{x1 + nx:.1f},{y1 + ny:.1f} "
         f"L{x1 - nx:.1f},{y1 - ny:.1f} L{x0 - nx:.1f},{y0 - ny:.1f} Z")
    out = [P(d)]
    t = node
    while t < L - 20:
        cx, cy = x0 + ux * t, y0 + uy * t
        out.append(Ln(f"M{cx + nx:.1f},{cy + ny:.1f} L{cx - nx:.1f},{cy - ny:.1f}", sw=SWD))
        t += node
    return "".join(out)


def palm(x, y, s=1.0):
    k = lambda v: v * s
    tx, ty = x + k(60), y - k(400)
    trunk = P(f"M{x - k(30)},{y} Q{x - k(10)},{y - k(220)} {tx - k(18)},{ty} "
              f"L{tx + k(18)},{ty + k(6)} Q{x + k(30)},{y - k(220)} {x + k(30)},{y} Z")
    rings = "".join(Ln(f"M{x - k(26) + k(i*7)},{y - k(70*i)} Q{x + k(i*7)},{y - k(70*i) + k(10)} "
                       f"{x + k(26) + k(i*8)},{y - k(70*i) - k(4)}", sw=SWD - 2) for i in range(1, 6))
    fronds = []
    for ang, ln in [(-160, 190), (-120, 170), (-60, 175), (-20, 190), (25, 150), (155, 150)]:
        fronds.append(G([P(f"M0,0 Q{ln*0.45},-48 {ln},10 Q{ln*0.5},-6 0,0 Z", sw=SWD),
                         Ln(f"M8,-4 Q{ln*0.5},-26 {ln - 12},6", sw=SWD - 3)], tx, ty, s, rot=ang))
    nuts = C(tx - k(14), ty + k(18), k(18), sw=SWD) + C(tx + k(14), ty + k(20), k(18), sw=SWD)
    return trunk + rings + "".join(fronds) + nuts


def dragonfly(x, y, s=1.0, rot=0):
    return G([E(-22, -18, 34, 12, rot=-20, sw=SWD - 1), E(22, -18, 34, 12, rot=20, sw=SWD - 1),
              E(-20, 2, 28, 10, rot=15, sw=SWD - 1), E(20, 2, 28, 10, rot=-15, sw=SWD - 1),
              R(-6, -20, 12, 76, rx=6, sw=SWD - 1), C(0, -26, 11, sw=SWD - 1)], x, y, s, rot)


def little_bird(x, y, s=1.0, flip=False):
    return G([P("M-40,0 L-62,-14 L-58,10 Z", sw=SWD), E(0, 0, 42, 30, sw=SWD),
              C(32, -26, 22, sw=SWD), P("M50,-30 L70,-24 L50,-18 Z", sw=SWD - 2),
              Dot(38, -30, 5), Ln("M-14,-6 Q2,14 22,-2", sw=SWD - 2),
              Ln("M-6,28 L-8,42 M8,28 L10,42", sw=SWD - 2)], x, y, s, 0, flip)


def toes(x, y, n=3, sp=16, h=16, rot=0):
    out = []
    for i in range(n - 1):
        dx = (i - (n - 2) / 2) * sp
        out.append(f"M{dx},{-h/2} L{dx},{h/2}")
    return G(Ln(" ".join(out), sw=SWD - 2), x, y, 1, rot)


# ---------------------------------------------------------------- 1 lion

def lion():
    scene = [sun(150, 160, 56), cloud(470, 150, 0.8), cloud(820, 240, 0.55),
             R(748, 560, 32, 220, sw=SW), acacia(764, 600, 0.8),
             bush(890, 945, 0.6), ground(945, x0=60, x1=940),
             grass(520, 1030), grass(760, 1045), grass(130, 1030),
             flower(250, 1045, 0.8, stem=0), flower(880, 1030, 0.8, stem=0),
             flower(640, 1070, 0.6, stem=0)]
    lion = [
        tube("M860,770 Q940,705 888,632", 18),
        blob(880, 610, 32, seed=3),
        E(610, 805, 285, 130),
        E(785, 795, 112, 102),
        E(835, 912, 84, 32), toes(858, 912, 3, 18, 18),
    ]
    mane = [C(330 + math.cos(a) * 165, 722 + math.sin(a) * 165, 62)
            for a in [2 * math.pi * i / 14 for i in range(14)]]
    lion += mane + [C(330, 722, 168, sw=0)]
    lion += [C(242, 608, 38), C(418, 608, 38), C(242, 608, 18, sw=SWD - 2), C(418, 608, 18, sw=SWD - 2)]
    lion += [E(225, 935, 92, 34), E(405, 940, 92, 34), toes(188, 935, 3, 18, 18), toes(440, 940, 3, 18, 18)]
    lion += [C(330, 728, 125),
             U([("e", 300, 790, 46, 34), ("e", 360, 790, 46, 34)], sw=SWD),
             P("M304,754 Q330,744 356,754 Q346,780 330,782 Q314,780 304,754 Z", sw=SWD),
             sleepy_eye(280, 712, 1.3), sleepy_eye(380, 712, 1.3),
             Ln("M314,832 Q330,844 346,832", sw=SWD - 2),
             cheek(232, 760, 1.1), cheek(428, 760, 1.1)]
    friend = [butterfly(150, 520, 1.0, rot=-20)]
    return page(scene + lion + friend)


# ------------------------------------------------------------ 2 elephant

def elephant():
    scene = [sun(820, 160, 56), cloud(560, 110, 0.7), cloud(880, 340, 0.5),
             cattail(80, 905, 300, lean=-10), cattail(930, 905, 280, lean=12)]
    legs_far = [R(455, 680, 78, 200, rx=30), R(705, 680, 78, 200, rx=30)]
    body = [tube("M845,585 Q885,645 872,705", 12), blob(872, 722, 20, seed=5),
            E(620, 610, 232, 172)]
    legs_near = [R(525, 690, 88, 215, rx=34), R(765, 690, 88, 215, rx=34)]
    trunk = [P("M300,592 Q210,655 150,560 Q103,480 120,330 L188,330 "
               "Q172,468 202,522 Q240,580 286,540 Z"),
             E(154, 330, 34, 12),
             Ln("M126,410 Q150,420 178,410 M132,470 Q156,482 184,468", sw=SWD - 2)]
    head = [C(380, 470, 140),
            P("M290,588 Q262,628 230,642 Q258,614 272,582 Z", sw=SWD),
            P("M445,385 Q585,355 588,488 Q592,612 482,628 Q428,600 445,385 Z"),
            Ln("M470,430 Q545,420 548,495 Q550,570 492,585", sw=SWD - 2),
            eye(335, 440, 1.05), cheek(300, 500),
            Ln("M325,585 Q350,600 375,588", sw=SWD - 1)]
    spray = [Ln("M138,300 Q105,240 78,205", sw=SWD), Ln("M156,296 Q160,220 188,170", sw=SWD),
             Ln("M175,300 Q225,240 272,222", sw=SWD),
             drop(66, 185), drop(195, 140), drop(290, 200), drop(120, 120, 0.8),
             drop(255, 105, 0.8), drop(40, 270, 0.7), drop(330, 140, 0.7)]
    pond = [E(540, 965, 430, 95),
            Ln("M200,960 Q240,945 280,960 M680,985 Q720,970 760,985 M430,1010 Q470,995 510,1010", sw=SWD - 1),
            lily_pad(300, 1005, 0.9), lotus(320, 990, 0.6), lily_pad(790, 935, 0.8)]
    return page(scene + legs_far + body + legs_near + pond + trunk + head + spray)


# ------------------------------------------------------------- 3 giraffe

def giraffe():
    canopy_d = ("M520,330 Q470,300 500,250 Q470,190 530,160 Q540,100 610,95 Q650,50 720,70 "
                "Q790,40 840,85 Q920,90 920,160 Q965,210 925,260 Q950,320 890,345 "
                "Q850,395 780,370 Q720,405 660,375 Q590,395 560,355 Q515,360 520,330 Z")
    scene = [sun(150, 170, 56), cloud(330, 330, 0.55),
             R(790, 340, 64, 640, rx=10), Ln("M822,600 Q835,640 822,680", sw=SWD - 2),
             P(canopy_d),
             leaf(560, 350, 0.75, rot=-150), leaf(870, 345, 0.75, rot=150), leaf(720, 380, 0.7, rot=180),
             leaf(905, 200, 0.7, rot=100), leaf(600, 130, 0.65, rot=-60),
             bush(110, 975, 0.7), ground(975),
             flower(560, 1040, 0.8, stem=0), grass(330, 1040), grass(700, 1060), flower(910, 1050, 0.7, stem=0)]
    neck_d = "M392,725 Q432,520 528,352 L590,382 Q502,540 482,745 Z"
    body_d = ell_d(330, 770, 170, 100)
    g = [
        R(238, 805, 40, 150, rx=16), R(400, 805, 40, 150, rx=16),
        tube("M165,760 Q128,820 138,885", 10), blob(138, 902, 18, seed=8),
        tube("M376,700 Q412,520 508,345", 26),
        Ln("M380,640 L405,650 M395,570 L420,582 M420,500 L444,514 M452,428 L474,444", sw=SWD - 2),
        P(neck_d),
        clip(neck_d, [blob(445, 650, 26, 1), blob(470, 560, 24, 2), blob(510, 470, 22, 3),
                      blob(545, 395, 18, 4), blob(420, 700, 18, 11)]),
        P(neck_d, fill="none"),
        P(body_d),
        clip(body_d, [blob(250, 730, 34, 5), blob(340, 715, 32, 6), blob(420, 760, 30, 7),
                      blob(300, 800, 34, 9), blob(200, 800, 26, 10), blob(380, 835, 26, 12),
                      blob(460, 700, 22, 13)]),
        P(body_d, fill="none"),
        R(192, 815, 44, 160, rx=18), R(444, 815, 44, 160, rx=18),
        Ln("M194,948 L234,948 M446,948 L486,948", sw=SWD),
    ]
    head = [
        E(520, 298, 42, 16, rot=25),
        tube("M556,275 L544,218", 10), C(542, 206, 16, sw=SWD),
        tube("M592,266 L594,206", 10), C(594, 194, 16, sw=SWD),
        E(585, 322, 82, 54, rot=-22),
        E(655, 350, 58, 44, rot=-15),
        eye(590, 305, 1.0), Dot(690, 335, 6), Dot(668, 344, 5),
        Ln("M648,378 Q670,388 692,372", sw=SWD - 2),
        cheek(610, 352, 0.8),
        leaf(712, 372, 0.6, rot=65),
    ]
    return page(scene + g + head)


# -------------------------------------------------------------- 4 monkey

def monkey():
    top = [tube("M40,115 Q500,160 960,100", 40),
           big_leaf(130, 120, 0.8, rot=200), big_leaf(260, 130, 0.7, rot=165),
           big_leaf(760, 135, 0.75, rot=195), big_leaf(890, 120, 0.85, rot=160),
           leaf(420, 135, 0.7, rot=190)]
    vine = [tube("M560,140 Q610,240 578,330 Q548,420 600,520 Q640,600 610,660", 16),
            leaf(608, 470, 0.6, rot=60), leaf(600, 620, 0.6, rot=-60), leaf(585, 210, 0.55, rot=70)]
    m = [
        tube("M528,640 Q575,500 578,350", 36),
        C(578, 336, 30), Ln("M556,320 Q578,312 600,322", sw=SWD - 2),
        tube("M542,768 Q680,790 692,700 Q698,630 642,632 Q612,640 628,672", 18),
        tube("M432,775 Q395,850 428,882", 36), E(440, 896, 42, 22),
        tube("M512,778 Q558,842 600,850", 36), E(616, 856, 42, 22, rot=-20),
        E(470, 690, 92, 112),
        E(470, 712, 56, 72, sw=SWD),
        C(360, 520, 42), C(360, 520, 22, sw=SWD - 1),
        C(580, 520, 42), C(580, 520, 22, sw=SWD - 1),
        C(470, 520, 110),
        U([("e", 438, 508, 44, 50, 0), ("e", 502, 508, 44, 50, 0), ("e", 470, 572, 74, 46, 0)], sw=SWD),
        Ln("M448,418 Q462,392 470,416 Q482,392 494,420", sw=SWD),
        eye(442, 506, 0.9), eye(498, 506, 0.9),
        Dot(460, 556, 5), Dot(480, 556, 5),
        smile(470, 578, 30, 20),
        tube("M415,650 Q368,690 332,656", 30),
        P("M292,556 Q246,690 352,724 Q384,728 376,704 Q300,680 316,562 Z"),
        R(291, 538, 20, 26, rx=5, sw=SWD - 2, rot=-12),
        C(330, 652, 27),
    ]
    bottom = [ground(1050), big_leaf(110, 1110, 0.9, rot=-22), big_leaf(190, 1115, 0.75, rot=18),
              big_leaf(880, 1110, 0.9, rot=22), big_leaf(800, 1115, 0.7, rot=-15),
              flower(330, 1095, 0.7, stem=0), flower(700, 1100, 0.65, stem=0)]
    return page(top + bottom + [G(vine + m, x=-84, y=-20, s=1.15)])


# --------------------------------------------------------------- 5 tiger

def tiger():
    head_d = ell_d(480, 570, 180, 150)
    body_d = ell_d(705, 625, 210, 118)
    top = [big_leaf(80, 40, 0.8, rot=150), big_leaf(170, 30, 0.65, rot=195),
           big_leaf(920, 40, 0.8, rot=210), sun(720, 190, 54), butterfly(210, 330, 1.1, rot=-15)]
    t = [
        tube("M885,600 Q965,520 905,425", 30),
        Ln("M902,585 L930,565 M935,530 L960,520 M940,480 L962,488", sw=SWD + 1),
        P(body_d),
        clip(body_d, [wedge(620, 500, 625, 590, 30, 6), wedge(700, 500, 700, 600, 34, -4),
                      wedge(780, 505, 775, 600, 32, 5), wedge(860, 520, 850, 600, 28, -5)]),
        P(body_d, fill="none"),
        C(340, 452, 52), C(340, 452, 26, sw=SWD - 1),
        C(620, 452, 52), C(620, 452, 26, sw=SWD - 1),
        P(head_d),
        clip(head_d, [wedge(480, 410, 480, 482, 30), wedge(430, 420, 440, 472, 22),
                      wedge(530, 420, 520, 472, 22),
                      wedge(290, 555, 372, 568, 30), wedge(295, 612, 366, 606, 26),
                      wedge(670, 555, 588, 568, 30), wedge(665, 612, 594, 606, 26)]),
        P(head_d, fill="none"),
        U([("e", 440, 640, 60, 45), ("e", 520, 640, 60, 45)], sw=SWD),
        P("M452,605 Q480,594 508,605 Q500,632 480,636 Q460,632 452,605 Z", sw=SWD),
        Ln("M480,636 L480,655", sw=SWD - 2),
        Dot(420, 640, 5), Dot(436, 660, 5), Dot(540, 640, 5), Dot(524, 660, 5),
        eye(410, 548, 1.15), eye(550, 548, 1.15),
    ]
    grass_ = []
    spec = [(90, 450, 25), (175, 400, -30), (255, 360, 20), (330, 300, -15), (410, 330, 25),
            (490, 290, -20), (570, 320, 20), (650, 300, -25), (730, 350, 15), (810, 420, -25),
            (890, 470, 20), (140, 300, 10), (860, 330, -10)]
    for x, h, lean in spec:
        grass_.append(blade(x, 1080, h, lean, 34))
    grass_.append(Ln("M50,1080 L950,1080", sw=SW))
    paws = [E(360, 760, 70, 44), toes(360, 748, 4, 20, 22),
            E(600, 760, 70, 44), toes(600, 748, 4, 20, 22)]
    return page(top + [G(t, x=-72, y=-105, s=1.15)] + grass_ + [G(paws, x=-72, y=-105, s=1.15)])


# --------------------------------------------------------------- 6 zebra

def zebra():
    scene = [sun(830, 160, 56), cloud(520, 120, 0.75), cloud(150, 210, 0.55),
             bush(900, 945, 0.65), ground(945, x0=60, x1=940),
             grass(580, 1020), grass(800, 1045), grass(260, 1035),
             flower(140, 1020, 0.85, stem=0), flower(890, 1030, 0.75, stem=0),
             flower(470, 1065, 0.65, stem=0)]
    body_d = ell_d(625, 665, 210, 122)
    neck_d = "M318,440 Q372,560 418,650 L548,620 Q478,520 450,410 Z"
    head_d = ell_d(370, 372, 98, 108)

    def leg(x, y, w, h):
        d = rect_d(x, y, w, h - 32)
        return [P(d), clip(d, [R(x - 5, y + 85 + i * 58, w + 10, 26, sw=SWD - 1) for i in range(2)]),
                P(d, fill="none"), R(x - 3, y + h - 34, w + 6, 34, rx=9)]

    z = (leg(482, 730, 48, 205) + leg(735, 730, 48, 205) +
         [tube("M822,610 Q868,660 852,735", 12), blob(852, 754, 22, seed=21)] +
         [P("M440,330 L482,345 L470,378 L510,390 L494,424 L532,438 L512,470 L552,484 "
            "L530,516 L568,534 L546,564 L582,590 L548,622 L452,412 Z", sw=SWD),
          P(neck_d),
          clip(neck_d, [wedge(300, 470, 430, 482, 34, 0), wedge(330, 545, 470, 548, 36, 0),
                        wedge(360, 618, 500, 610, 34, 0)]),
          P(neck_d, fill="none"),
          P(body_d),
          clip(body_d, [wedge(500, 540, 512, 690, 38, 8), wedge(590, 540, 594, 720, 40, -6),
                        wedge(680, 540, 678, 720, 40, 6), wedge(770, 548, 758, 700, 38, -6),
                        wedge(840, 650, 748, 665, 32, 0)]),
          P(body_d, fill="none")] +
         leg(775, 735, 52, 210) +
         [tube("M520,715 L462,808 L474,868", 46),
          Ln("M486,760 L522,774 M450,818 L490,826", sw=SWD - 1),
          R(450, 868, 50, 34, rx=9, rot=6)] +
         [E(312, 282, 22, 52, rot=-22), E(428, 282, 22, 52, rot=22),
          E(312, 286, 9, 30, rot=-22, sw=SWD - 3), E(428, 286, 9, 30, rot=22, sw=SWD - 3),
          P(head_d),
          clip(head_d, [wedge(370, 262, 370, 320, 34), wedge(305, 280, 330, 325, 26),
                        wedge(435, 280, 410, 325, 26), wedge(268, 380, 300, 392, 26),
                        wedge(472, 380, 440, 392, 26)]),
          P(head_d, fill="none"),
          P("M345,272 L356,240 L370,266 L384,240 L396,272 Z", sw=SWD - 1),
          E(370, 455, 82, 58),
          Dot(346, 448, 8), Dot(394, 448, 8),
          smile(370, 478, 28, 16),
          eye(335, 370, 1.05), eye(405, 370, 1.05),
          cheek(292, 418, 0.9), cheek(448, 418, 0.9)])
    friend = [butterfly(200, 640, 1.0, rot=15)]
    return page(scene + z + friend)


# --------------------------------------------------------------- 7 hippo

def hippo():
    sky = [sun(160, 150, 52), cloud(780, 130, 0.75), cloud(470, 90, 0.5),
           cattail(85, 1000, 480, lean=-12), cattail(140, 1000, 380, lean=8),
           cattail(915, 1000, 470, lean=12), cattail(860, 1000, 360, lean=-8)]
    h = [E(500, 705, 330, 128),
         E(345, 348, 32, 24, rot=-30), E(655, 348, 32, 24, rot=30),
         E(345, 348, 14, 10, rot=-30, sw=SWD - 2), E(655, 348, 14, 10, rot=30, sw=SWD - 2),
         C(410, 368, 50), C(590, 368, 50),
         E(500, 475, 178, 145),
         E(500, 630, 240, 138),
         eye(410, 380, 1.0), eye(590, 380, 1.0),
         E(430, 552, 26, 17, sw=SWD), Dot(430, 554, 7), E(570, 552, 26, 17, sw=SWD), Dot(570, 554, 7),
         R(462, 692, 32, 28, rx=6, sw=SWD - 1), R(506, 692, 32, 28, rx=6, sw=SWD - 1),
         Ln("M335,640 Q500,760 665,640", sw=SWD + 1),
         cheek(340, 600), cheek(660, 600),
         little_bird(505, 300, 0.95)]
    wave_top = "M50,735"
    step = 900 / 10
    for i in range(10):
        wave_top += f" q{step/4:.1f},-16 {step/2:.1f},0 q{step/4:.1f},16 {step/2:.1f},0"
    water = [P(wave_top + " L950,1030 Q950,1085 895,1085 L105,1085 Q50,1085 50,1030 Z"),
             Ln("M190,790 Q240,775 290,790 M710,790 Q760,775 810,790", sw=SWD - 1),
             Ln("M400,860 Q450,845 500,860 M560,950 Q610,935 660,950 M300,990 Q340,978 380,990", sw=SWD - 1),
             lily_pad(230, 900, 1.0), lotus(250, 885, 0.7), lily_pad(760, 990, 0.95),
             lily_pad(800, 870, 0.7), bubble(640, 820, 16), bubble(670, 790, 10)]
    return page(sky + h + water)


# --------------------------------------------------------------- 8 sloth

def sloth():
    top = [sun(150, 120, 48), cloud(760, 110, 0.7),
           tube("M50,272 Q500,228 950,282", 48),
           leaf(140, 250, 0.9, rot=-35), leaf(230, 248, 0.8, rot=25), leaf(760, 250, 0.85, rot=-25),
           leaf(860, 262, 0.9, rot=30), leaf(820, 300, 0.85, rot=160), leaf(200, 290, 0.8, rot=-165),
           leaf(700, 296, 0.7, rot=190)]
    s = [
        tube("M432,485 Q402,385 392,286", 56), tube("M568,485 Q598,385 608,286", 56),
        Ln("M368,290 Q360,240 384,234 M384,288 Q378,236 402,232 M400,290 Q396,240 420,236", sw=SWD),
        Ln("M584,290 Q580,238 604,234 M600,290 Q598,236 622,234 M616,292 Q616,240 640,238", sw=SWD),
        tube("M452,750 Q440,822 430,868", 50), E(428, 886, 38, 21),
        Ln("M404,900 L400,918 M424,904 L422,922 M446,902 L448,920", sw=SWD - 2),
        tube("M548,750 Q566,820 582,862", 50), E(586, 878, 38, 21),
        Ln("M562,892 L558,910 M584,896 L584,914 M606,892 L610,910", sw=SWD - 2),
        E(500, 615, 142, 165),
        E(500, 648, 82, 102, sw=SWD),
        Ln("M470,600 L480,615 M520,600 L510,615 M495,690 L500,705", sw=SWD - 3),
        C(500, 430, 112),
        Ln("M470,322 L478,340 M500,318 L500,338 M530,322 L522,340", sw=SWD - 2),
        E(500, 452, 90, 74, sw=SWD),
        E(456, 440, 36, 22, rot=-22, sw=SWD), E(544, 440, 36, 22, rot=22, sw=SWD),
        eye(462, 440, 0.75), eye(538, 440, 0.75),
        E(500, 476, 16, 11, fill=INK, sw=0),
        smile(500, 494, 26, 16),
        cheek(430, 485, 0.8), cheek(570, 485, 0.8),
    ]
    bottom = [ground(990), big_leaf(100, 1080, 1.0, rot=-25), big_leaf(185, 1090, 0.85, rot=12),
              big_leaf(900, 1080, 1.0, rot=25), big_leaf(810, 1090, 0.8, rot=-12),
              flower(380, 1040, 0.8, stem=0), flower(620, 1050, 0.75, stem=0), grass(500, 1060),
              butterfly(790, 600, 0.95, rot=15)]
    return page(top + bottom + s)


# ----------------------------------------------------------- 9 crocodile

def crocodile():
    scene = [sun(820, 150, 54), cloud(560, 110, 0.65),
             palm(150, 870, 1.0), ground(870),
             grass(620, 900), cattail(905, 960, 300, lean=10), cattail(860, 960, 230, lean=-8)]
    c = [
        P("M715,780 Q865,800 905,715 Q925,650 880,612 Q885,690 832,718 Q780,742 715,712 Z"),
        E(705, 845, 50, 30), toes(722, 846),
        C(430, 690, 22, sw=SWD), C(488, 682, 22, sw=SWD), C(546, 682, 22, sw=SWD),
        C(604, 688, 22, sw=SWD), C(660, 702, 20, sw=SWD),
        E(530, 765, 212, 86),
        Ln("M360,800 Q530,840 700,800", sw=SWD - 1),
        C(345, 655, 34), C(398, 648, 34),
        P("M120,742 Q108,692 170,690 L318,672 Q362,640 425,662 Q465,705 446,792 "
          "Q385,816 300,806 L170,798 Q114,794 120,742 Z"),
        Ln("M138,748 Q280,780 425,748", sw=SWD + 1),
        P("M196,758 L206,776 L216,760 Z", sw=5), P("M252,765 L262,783 L272,766 Z", sw=5),
        P("M310,768 L320,786 L330,767 Z", sw=5),
        eye(345, 652, 0.9), eye(398, 645, 0.9),
        Dot(148, 708, 6), Dot(170, 702, 6),
        cheek(390, 735, 0.9),
        E(395, 835, 46, 28), toes(378, 838),
        E(490, 845, 48, 30), toes(472, 848),
    ]
    pond = [E(500, 1000, 430, 80),
            lily_pad(250, 990, 0.9), lotus(270, 975, 0.6), lily_pad(720, 1020, 0.85),
            Ln("M450,985 Q490,972 530,985 M560,1035 Q600,1022 640,1035", sw=SWD - 1)]
    friend = [butterfly(600, 470, 1.1, rot=20)]
    return page(scene + pond + c + friend)


# --------------------------------------------------------------- 10 panda

def panda():
    back = [cloud(500, 100, 0.6),
            bamboo(110, 990, 120, 50, leaves=[(400, 1, -20), (650, -1, -25), (250, -1, -15)]),
            bamboo(890, 990, 150, 50, leaves=[(330, -1, -20), (600, 1, -25), (470, 1, -10)]),
            bamboo(200, 990, 560, 42, leaves=[(700, 1, -30)]),
            bamboo(800, 990, 600, 42, leaves=[(740, -1, -30)]),
            ground(990)]
    p = [
        E(500, 775, 212, 190),
        E(500, 800, 120, 110, sw=SWD),
        E(360, 935, 82, 60, rot=-20), E(640, 935, 82, 60, rot=20),
        E(355, 945, 38, 26, rot=-20, sw=SWD), E(645, 945, 38, 26, rot=20, sw=SWD),
        C(318, 900, 11, sw=SWD - 2), C(345, 888, 11, sw=SWD - 2), C(374, 886, 11, sw=SWD - 2),
        C(682, 900, 11, sw=SWD - 2), C(655, 888, 11, sw=SWD - 2), C(626, 886, 11, sw=SWD - 2),
        stalk(430, 905, 585, 560, 40),
        C(370, 318, 56), C(630, 318, 56),
        C(370, 318, 28, sw=SWD - 1), C(630, 318, 28, sw=SWD - 1),
        C(500, 455, 165),
        E(434, 462, 46, 62, rot=35, sw=SWD), E(566, 462, 46, 62, rot=-35, sw=SWD),
        eye(442, 458, 0.95), eye(558, 458, 0.95),
        P("M482,500 Q500,494 518,500 Q512,516 500,518 Q488,516 482,500 Z", fill=INK, sw=4),
        w_mouth(500, 528, 14),
        cheek(395, 535), cheek(605, 535),
        bleaf(585, 562, 0.8, rot=-50), bleaf(585, 562, 0.75, rot=-15),
        tube("M330,650 Q380,712 455,712", 70), tube("M670,650 Q620,700 555,690", 70),
        C(468, 708, 40), C(545, 686, 40),
    ]
    front = [flower(150, 1045, 0.8, stem=0), flower(850, 1050, 0.8, stem=0),
             grass(330, 1050), grass(670, 1050), grass(500, 1070)]
    return page(back + p + front)


ITEMS = [
    ("Lion Takes a Nap", lion),
    ("Elephant Sprays Water", elephant),
    ("Giraffe Munches Leaves", giraffe),
    ("Monkey Swings on a Vine", monkey),
    ("Tiger Hides in the Grass", tiger),
    ("Zebra Says Hello", zebra),
    ("Hippo Bathes in the River", hippo),
    ("Sloth Hangs Around", sloth),
    ("Happy Crocodile by the Pond", crocodile),
    ("Panda Eats Bamboo", panda),
]

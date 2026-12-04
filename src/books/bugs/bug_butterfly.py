"""Butterflies and Moths (10).

Each species gets its own wing shape and pattern, built with the mirrored
bfly() helper below. Shared plants and the caterpillar come from bug_common.
"""
import math
from lib import *
from books.bugs.bug_common import *


# ------------------------------------------------------------------ helpers

def feather_antenna(x0, y0, x1, y1, bend=0, n=7, flip=1):
    """Moth antenna: curved stalk with short comb ticks."""
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    out = [Ln(f"M{x0},{y0} Q{mx},{my} {x1},{y1}", sw=SWD)]
    for i in range(1, n + 1):
        t = i / (n + 1)
        px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1
        py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1
        L = 14 + 8 * math.sin(t * math.pi)
        out.append(Ln(f"M{px:.1f},{py:.1f} l{-L*flip:.1f},{-L*0.4:.1f} M{px:.1f},{py:.1f} l{L*flip*0.5:.1f},{-L:.1f}",
                      sw=SWD - 3))
    return "".join(out)


def bfly(x, y, s, up, lo, up_dec=(), lo_dec=(), rot=0, eyes="open", moth=False, mouth="smile"):
    """Mirrored butterfly/moth. up/lo: LEFT half-wing paths (body at x=0, base ~y=0)."""
    half_hi = [P(up)] + list(up_dec)
    half_lo = [P(lo)] + list(lo_dec)
    p = [G(half_lo), G(half_lo, flip=True), G(half_hi), G(half_hi, flip=True)]
    if moth:
        p.append(feather_antenna(-14, -300, -80, -385, bend=-10, flip=1))
        p.append(feather_antenna(14, -300, 80, -385, bend=10, flip=-1))
        p.append(P(scallop(0, -135, 36, 112, 10, 0.12)))
        p.append(Ln("M-26,-170 Q0,-158 26,-170 M-30,-120 Q0,-108 30,-120 M-26,-70 Q0,-58 26,-70", sw=SWD - 3))
    else:
        p.append(antenna(-14, -300, -70, -380, bend=-10))
        p.append(antenna(14, -300, 70, -380, bend=10))
        p.append(tube("M0,-220 L0,-30", 44))
    p.append(C(0, -268, 50))
    p.append(bug_face(0, -272, 0.6, eyes=eyes, mouth=mouth))
    return G(p, x, y, s, rot=rot)


def scallop(cx, cy, rx, ry, n=10, bump=0.15):
    """Bumpy closed outline around an ellipse (fuzzy moth body)."""
    d = ""
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        if i == 0:
            d = f"M{px:.1f},{py:.1f}"
        else:
            am = 2 * math.pi * (i - 0.5) / n
            qx = cx + rx * (1 + bump * 2) * math.cos(am)
            qy = cy + ry * (1 + bump) * math.sin(am)
            d += f" Q{qx:.1f},{qy:.1f} {px:.1f},{py:.1f}"
    return d + " Z"


def lavender(x, y, h=300, s=1.0):
    """Tall flower spike rooted at (x, y)."""
    out = [Ln(f"M{x},{y} Q{x - 10*s},{y - h*0.5*s} {x},{y - h*s}", sw=SWD)]
    for i in range(6):
        yy = y - h * s + i * 26 * s
        out.append(E(x - 11*s, yy, 11*s, 16*s, rot=-25, sw=SWD - 2) + E(x + 11*s, yy, 11*s, 16*s, rot=25, sw=SWD - 2))
    out.append(E(x, y - h*s - 14*s, 10*s, 15*s, sw=SWD - 2))
    out.append(P(f"M{x},{y - h*0.3*s} Q{x - 50*s},{y - h*0.45*s} {x - 62*s},{y - h*0.3*s} "
                 f"Q{x - 40*s},{y - h*0.2*s} {x},{y - h*0.3*s} Z", sw=SWD))
    return "".join(out)


def thistle(x, y, h=260, s=1.0):
    out = [Ln(f"M{x},{y} L{x},{y - h*s}", sw=SWD)]
    out.append(P(f"M{x},{y - h*0.4*s} l{-45*s},{-20*s} l{18*s},{-8*s} l{-20*s},{-22*s} l{30*s},{4*s} Z", sw=SWD - 2))
    cy = y - h * s
    spikes = "".join(f" L{x + 40*s*math.cos(math.radians(a)):.1f},{cy - 30*s + 40*s*math.sin(math.radians(a)):.1f}"
                     f" L{x + 26*s*math.cos(math.radians(a + 12)):.1f},{cy - 30*s + 26*s*math.sin(math.radians(a + 12)):.1f}"
                     for a in range(200, 341, 24))
    out.append(P(f"M{x - 24*s},{cy - 22*s}" + spikes + f" L{x + 24*s},{cy - 22*s} Z", sw=SWD - 2))
    out.append(P(f"M{x - 26*s},{cy - 20*s} Q{x - 30*s},{cy + 22*s} {x},{cy + 26*s} "
                 f"Q{x + 30*s},{cy + 22*s} {x + 26*s},{cy - 20*s} Z", sw=SWD))
    out.append(Ln(f"M{x - 16*s},{cy - 6*s} L{x + 16*s},{cy + 14*s} M{x + 16*s},{cy - 6*s} L{x - 16*s},{cy + 14*s}", sw=SWD - 3))
    return "".join(out)


def hibiscus(x, y, s=1.0, rot=0):
    pet = [G(P("M0,0 Q-48,-30 -36,-78 Q0,-100 36,-78 Q48,-30 0,0 Z", sw=SWD), 0, 0, 1, rot=a) for a in range(0, 360, 72)]
    return G(pet + [Ln("M0,0 Q14,-30 30,-52", sw=SWD - 2), C(30, -56, 8, sw=SWD - 3), C(0, 0, 14, sw=SWD - 2)],
             x, y, s, rot)


def cabbage(x, y, s=1.0):
    out = []
    for i, (dx, rx, ry) in enumerate(((0, 120, 70), (-60, 70, 60), (60, 70, 60), (0, 75, 62))):
        out.append(E(x + dx*s, y - (ry + 10 * i) * s, rx * s, ry * s, sw=SWD + 1))
    out.append(C(x, y - 95*s, 44*s, sw=SWD))
    out.append(Ln(f"M{x},{y - 60*s} Q{x - 6*s},{y - 100*s} {x - 18*s},{y - 130*s} "
                  f"M{x - 60*s},{y - 40*s} Q{x - 80*s},{y - 70*s} {x - 105*s},{y - 80*s} "
                  f"M{x + 60*s},{y - 40*s} Q{x + 80*s},{y - 70*s} {x + 105*s},{y - 80*s}", sw=SWD - 3))
    return "".join(out)


def carrot_top(x, y, s=1.0):
    return (P(f"M{x - 26*s},{y} Q{x},{y - 28*s} {x + 26*s},{y} Z", sw=SWD) +
            "".join(P(f"M{x},{y - 14*s} Q{x + dx*s - 20*s},{y - 70*s} {x + dx*s},{y - 120*s} "
                      f"Q{x + dx*s + 20*s},{y - 70*s} {x},{y - 14*s} Z", sw=SWD - 2) for dx in (-40, 0, 40)))


def watering_can(x, y, s=1.0):
    return G([P("M60,-60 L170,-150 L182,-136 L80,-40 Z", sw=SWD),
              R(160, -172, 50, 28, rx=8, sw=SWD, rot=-40),
              P("M-80,0 L-70,-150 L70,-150 L80,0 Z"),
              P("M-60,-150 Q0,-250 60,-150", fill="none"),
              Ln("M-72,-100 L72,-100", sw=SWD - 3)], x, y, s)


def chrysalis(x, y, s=1.0, eyes="sleepy"):
    return G([Ln("M0,-30 L0,0", sw=SWD),
              P("M0,0 Q75,60 64,175 Q44,265 0,290 Q-44,265 -64,175 Q-75,60 0,0 Z"),
              Ln("M-58,120 Q0,140 58,120 M-62,205 Q0,228 62,205", sw=SWD - 2),
              C(0, 45, 9, sw=SWD - 3),
              bug_face(0, 165, 0.65, eyes=eyes)], x, y, s)


def sky_stars(pts):
    return "".join(star(px, py, r, sw=SWD - 1) for px, py, r in pts)


# ------------------------------------------------------------- wing shapes
MON_UP = "M-12,-200 Q-110,-370 -215,-310 Q-250,-230 -170,-160 Q-80,-130 -12,-165 Z"
MON_LO = "M-12,-150 Q-140,-160 -165,-80 Q-160,-2 -85,-10 Q-20,-30 -12,-115 Z"

# ------------------------------------------------------------------ pages

def monarch():
    up_dec = [Ln("M-16,-185 Q-90,-250 -150,-320 M-16,-178 Q-120,-220 -215,-262 M-16,-172 Q-110,-180 -175,-175", sw=SWD - 2)]
    up_dec += [C(px, py, 8, sw=SWD - 3) for px, py in ((-195, -300), (-225, -255), (-215, -215), (-190, -180))]
    lo_dec = [Ln("M-16,-135 Q-90,-120 -150,-95 M-16,-125 Q-70,-80 -95,-25", sw=SWD - 2)]
    lo_dec += [C(px, py, 8, sw=SWD - 3) for px, py in ((-155, -55), (-130, -25))]
    items = [sun(130, 150, 52), cloud(780, 150, 0.9), cloud(560, 80, 0.5),
             ground(1080, 40, 960, 12),
             daisy(160, 1080, 0.85, stem=300), daisy(850, 1080, 0.8, stem=250, petals=10),
             daisy(500, 1080, 1.0, stem=320),
             bfly(500, 735, 1.3, MON_UP, MON_LO, up_dec, lo_dec),
             grass_tufts(1080, (300, 680, 930), 0.9)]
    return page(items)


def swallowtail():
    up = "M-12,-205 Q-90,-365 -245,-335 Q-220,-245 -150,-162 Q-70,-140 -12,-170 Z"
    lo = ("M-12,-150 Q-120,-172 -150,-105 Q-152,-52 -112,-32 Q-108,28 -84,78 "
          "Q-60,40 -70,-14 Q-26,-34 -12,-112 Z")
    up_dec = [E(-70, -228, 16, 30, rot=-30, sw=SWD - 2), E(-120, -255, 18, 34, rot=-40, sw=SWD - 2),
              E(-178, -290, 16, 26, rot=-55, sw=SWD - 2)]
    lo_dec = [C(-115, -100, 16, sw=SWD - 2), C(-70, -70, 12, sw=SWD - 2), C(-84, 40, 9, sw=SWD - 3)]
    fence = []
    for i in range(9):
        fx = 70 + i * 108
        fence.append(P(f"M{fx},{1060} L{fx},{760} L{fx + 40},{725} L{fx + 80},{760} L{fx + 80},{1060} Z"))
    fence = [R(40, 820, 920, 36, rx=8), R(40, 960, 920, 36, rx=8)] + fence
    items = [cloud(160, 140, 0.8), cloud(800, 110, 0.6)] + fence + [
        lavender(140, 1080, 360), lavender(660, 1080, 420), lavender(770, 1080, 360, 0.95), lavender(880, 1080, 400),
        bfly(450, 560, 1.15, up, lo, up_dec, lo_dec, rot=12),
        ground(1080, 40, 960, 8)]
    return page(items)


def peacock():
    up = "M-12,-200 Q-80,-382 -212,-322 Q-262,-240 -176,-160 Q-80,-135 -12,-168 Z"
    lo = "M-12,-150 Q-150,-170 -170,-90 Q-165,-5 -85,-12 Q-20,-30 -12,-115 Z"
    up_dec = [C(-150, -262, 46, sw=SWD - 1), C(-150, -262, 28, sw=SWD - 2), C(-150, -262, 11, sw=SWD - 3)]
    lo_dec = [C(-105, -85, 34, sw=SWD - 1), C(-105, -85, 16, sw=SWD - 2)]
    cones = []
    for cx, cy, r in ((230, 790, 1.0), (420, 740, 1.1), (610, 760, 1.0), (790, 800, 0.9)):
        cones.append(P(f"M{cx - 34*r},{cy} Q{cx - 40*r},{cy - 90*r} {cx},{cy - 140*r} "
                       f"Q{cx + 40*r},{cy - 90*r} {cx + 34*r},{cy} Q{cx},{cy + 20*r} {cx - 34*r},{cy} Z", sw=SWD))
        cones += [C(cx + dx*r, cy + dy*r, 9*r, sw=SWD - 3) for dx, dy in ((-12, -30), (12, -60), (-6, -95), (14, -18))]
    items = [sun(860, 140, 50),
             P("M60,1080 Q40,900 160,880 Q190,780 330,800 Q400,700 520,760 Q620,700 700,790 "
               "Q840,770 860,880 Q960,900 940,1080 Z")] + cones + [
        leaf(200, 960, 1.0, rot=-50), leaf(330, 900, 0.9, rot=30), leaf(560, 980, 1.0, rot=-20),
        leaf(700, 900, 0.9, rot=40), leaf(820, 990, 1.0, rot=60), leaf(450, 1040, 0.9, rot=-70),
        flower(300, 1000, 1.0, stem=0), flower(470, 900, 1.1, stem=0), flower(660, 1000, 1.0, stem=0),
        flower(820, 900, 0.9, stem=0),
        bfly(510, 610, 1.3, up, lo, up_dec, lo_dec, rot=-6),
        tulip(110, 980, 0.8), ground(1080, 40, 960, 6)]
    return page(items)


def morpho():
    up = "M-12,-195 Q-60,-392 -222,-342 Q-278,-252 -192,-160 Q-90,-130 -12,-165 Z"
    lo = "M-12,-150 Q-160,-172 -182,-90 Q-172,2 -85,-8 Q-20,-30 -12,-115 Z"
    up_dec = [Ln("M-34,-222 Q-100,-338 -200,-312 Q-238,-252 -178,-188", sw=SWD - 2)]
    up_dec += [C(px, py, 9, sw=SWD - 3) for px, py in ((-222, -318), (-250, -268), (-238, -212), (-200, -176))]
    lo_dec = [Ln("M-28,-132 Q-132,-148 -152,-92 Q-152,-38 -96,-32", sw=SWD - 2),
              C(-164, -62, 9, sw=SWD - 3), C(-130, -22, 9, sw=SWD - 3)]
    vines = []
    for vx, L in ((280, 260), (720, 220)):
        vines.append(Ln(f"M{vx},40 Q{vx + 30},{40 + L*0.5} {vx},{40 + L}", sw=SWD))
        vines += [leaf(vx + (14 if i % 2 else -14), 70 + i * 55, 0.6, rot=(70 if i % 2 else -70))
                  for i in range(int(L / 55))]
    items = [P("M40,40 L150,40 Q130,500 170,1080 L40,1080 Z"),
             Ln("M70,200 Q100,240 80,300 M100,600 Q120,650 95,700", sw=SWD - 3)] + vines + [
        big_leaf(860, 1080, 1.5, rot=-28), big_leaf(960, 760, 1.2, rot=-60),
        big_leaf(150, 1080, 1.4, rot=30), big_leaf(330, 1090, 1.0, rot=10),
        hibiscus(660, 980, 0.9), hibiscus(860, 520, 0.7, rot=20),
        bfly(530, 700, 1.25, up, lo, up_dec, lo_dec, rot=8)]
    return page(items)


def painted_lady():
    up = "M-12,-205 Q-100,-352 -232,-346 L-208,-250 Q-170,-170 -12,-170 Z"
    lo = "M-12,-150 Q-132,-176 -160,-110 Q-170,-40 -90,-15 Q-25,-35 -12,-115 Z"
    up_dec = [E(-118, -250, 32, 22, rot=-20, sw=SWD - 2), E(-70, -200, 18, 14, sw=SWD - 2),
              C(-196, -312, 12, sw=SWD - 3), C(-208, -282, 9, sw=SWD - 3), C(-186, -292, 7, sw=SWD - 3)]
    lo_dec = [C(px, py, 10, sw=SWD - 3) for px, py in ((-150, -95), (-140, -62), (-118, -38))]
    lo_dec += [Ln("M-30,-130 Q-90,-130 -120,-110", sw=SWD - 3)]
    items = [cloud(150, 130, 0.7), cloud(560, 150, 0.6),
             Ln("M40,800 Q260,690 520,790 Q760,880 960,750", sw=SW),
             Ln("M40,930 Q300,850 560,930 Q780,1000 960,910", sw=SW),
             Ln("M440,1080 Q490,1000 600,960 M520,1080 Q560,1010 640,972", sw=SWD),
             ground(1080, 40, 960, 8),
             thistle(130, 1075, 330, 1.35), thistle(300, 1075, 250, 1.15), thistle(850, 1075, 300, 1.3),
             bfly(420, 580, 1.12, up, lo, up_dec, lo_dec, rot=-10),
             bfly(800, 360, 0.55, up, lo, up_dec, lo_dec, rot=18, eyes="closed")]
    return page(items)


def cabbage_white():
    up = "M-12,-200 Q-100,-372 -212,-318 Q-252,-235 -172,-160 Q-80,-132 -12,-166 Z"
    lo = "M-12,-150 Q-140,-165 -162,-86 Q-158,-4 -84,-10 Q-20,-30 -12,-115 Z"
    up_dec = [C(-125, -232, 20, sw=SWD - 2), C(-80, -195, 12, sw=SWD - 3), C(-195, -290, 10, sw=SWD - 3)]
    lo_dec = [C(-100, -80, 12, sw=SWD - 3)]
    items = [sun(120, 130, 48), cloud(560, 90, 0.6),
             P("M40,740 Q500,700 960,740 L960,1080 L40,1080 Z"),
             Ln("M60,860 Q500,835 940,860 M60,975 Q500,950 940,975", sw=SWD - 2),
             cabbage(230, 900, 1.35), cabbage(560, 905, 1.3),
             watering_can(850, 905, 0.85),
             carrot_top(120, 1060, 0.85), carrot_top(290, 1062, 0.85), carrot_top(460, 1060, 0.85),
             carrot_top(630, 1062, 0.85), carrot_top(800, 1060, 0.85),
             caterpillar(255, 735, 0.32, n=3),
             bfly(470, 500, 1.0, up, lo, up_dec, lo_dec, rot=-8),
             bfly(820, 360, 0.55, up, lo, up_dec, lo_dec, rot=20)]
    return page(items)


def luna_moth():
    up = "M-12,-200 Q-80,-362 -192,-332 Q-232,-270 -162,-170 Q-80,-140 -12,-170 Z"
    lo = ("M-12,-150 Q-120,-162 -140,-92 Q-142,-30 -100,0 Q-92,80 -140,150 "
          "Q-66,124 -68,10 Q-30,-40 -12,-115 Z")
    up_dec = [C(-118, -238, 20, sw=SWD - 2), Ln("M-20,-195 Q-80,-300 -170,-325", sw=SWD - 3)]
    lo_dec = [C(-95, -82, 17, sw=SWD - 2)]
    items = [moon(820, 190, 90),
             sky_stars([(140, 130, 22), (330, 90, 16), (560, 160, 18), (660, 70, 14), (940, 380, 16), (90, 420, 15)]),
             tube("M40,1020 Q400,960 640,1000 Q800,1030 960,980", 40),
             Ln("M520,985 Q560,920 620,900", sw=SWD),
             leaf(600, 905, 1.1, rot=60), leaf(250, 985, 1.0, rot=-40), leaf(820, 1005, 1.0, rot=40),
             leaf(380, 980, 0.9, rot=20),
             mushroom(150, 1085, 0.9), mushroom(880, 1085, 0.7),
             bfly(500, 610, 1.22, up, lo, up_dec, lo_dec, moth=True, rot=-4)]
    return page(items)


def atlas_moth():
    up = ("M-12,-210 Q-120,-342 -272,-322 Q-305,-300 -288,-268 Q-262,-286 -240,-262 "
          "Q-200,-170 -12,-170 Z")
    lo = "M-12,-150 Q-172,-170 -202,-90 Q-192,-10 -90,-10 Q-25,-30 -12,-115 Z"
    up_dec = [P("M-122,-252 L-88,-214 L-142,-208 Z", sw=SWD - 2),
              Ln("M-30,-198 Q-140,-280 -250,-296", sw=SWD - 3),
              Ln("M-40,-180 Q-130,-196 -200,-208", sw=SWD - 3)]
    lo_dec = [P("M-112,-102 L-80,-70 L-128,-62 Z", sw=SWD - 2),
              Ln("M-172,-60 Q-152,-40 -132,-52 Q-112,-30 -92,-42", sw=SWD - 3)]
    items = [big_leaf(80, 300, 1.3, rot=120), big_leaf(920, 260, 1.3, rot=-120),
             big_leaf(90, 1080, 1.5, rot=35), big_leaf(240, 1090, 1.2, rot=10),
             big_leaf(910, 1080, 1.5, rot=-35), big_leaf(760, 1090, 1.1, rot=-8),
             hibiscus(400, 980, 1.0, rot=-10), hibiscus(600, 1010, 0.85, rot=20),
             bfly(500, 690, 1.3, up, lo, up_dec, lo_dec, moth=True)]
    return page(items)


def caterpillar_munch():
    lf = []
    for lx, ly, sc, rot, holes in ((820, 640, 1.3, 35, ((0, -120, 18), (-20, -170, 12))),
                                   (300, 700, 1.0, -30, ()), (560, 830, 1.0, 160, ()),
                                   (180, 840, 0.9, 200, ()), (900, 860, 1.0, 150, ((0, -110, 14),))):
        lf.append(big_leaf(lx, ly, sc, rot=rot))
        for hx, hy, r in holes:
            a = math.radians(rot)
            px = lx + sc * (hx * math.cos(a) - hy * math.sin(a))
            py = ly + sc * (hx * math.sin(a) + hy * math.cos(a))
            lf.append(C(px, py, r, sw=SWD - 2))
    items = [sun(150, 160, 56), cloud(620, 140, 0.8), cloud(880, 260, 0.5),
             tube("M40,780 Q400,740 700,770 Q860,790 960,740", 46)] + lf + [
        caterpillar(640, 772, 0.95, n=6),
        Ln("M820,600 l18,-14 M832,624 l22,-6", sw=SWD - 3),
        flower(140, 980, 0.9, stem=90), flower(420, 1000, 0.8, stem=70), flower(760, 990, 0.9, stem=80),
        ground(1080, 40, 960, 10)]
    return page(items)


def chrysalis_page():
    items = [tube("M40,150 Q500,110 960,180", 30),
             leaf(200, 140, 1.0, rot=-60), leaf(660, 130, 1.1, rot=70), leaf(860, 160, 0.9, rot=120),
             chrysalis(420, 175, 1.25),
             bfly(730, 620, 0.75, MON_UP, MON_LO, rot=14, mouth="open"),
             sparkle(600, 420, 20), sparkle(880, 400, 16),
             big_leaf(290, 1080, 1.3, rot=-50),
             caterpillar(330, 950, 0.5, n=4),
             daisy(800, 1080, 0.75, stem=260), daisy(590, 1080, 0.6, stem=200, petals=10),
             grass_tufts(1080, (120, 680, 940), 0.9), ground(1080, 40, 960, 8)]
    return page(items)


ITEMS = [
    ("Monarch Butterfly on a Flower", monarch, "Monarch butterflies fly thousands of miles every year."),
    ("Swallowtail Sips Nectar", swallowtail, "Butterflies drink nectar through a long, curly tongue."),
    ("Peacock Butterfly Shows Its Eyespots", peacock, "Big eyespots on its wings scare away hungry birds."),
    ("Morpho Butterfly in the Rainforest", morpho, "Morpho butterflies have shiny wings as big as your hand."),
    ("Painted Lady Flutters By", painted_lady, "Painted ladies live on every continent except Antarctica."),
    ("Cabbage White in the Vegetable Patch", cabbage_white, "Cabbage white caterpillars love to munch cabbage leaves."),
    ("Luna Moth Under the Moon", luna_moth, "Luna moths have long, swirly tails on their wings."),
    ("Atlas Moth Spreads Its Wings", atlas_moth, "The atlas moth is one of the biggest moths in the world."),
    ("Caterpillar Munches a Leaf", caterpillar_munch, "A caterpillar can eat many times its own weight in leaves."),
    ("Chrysalis Hangs From a Twig", chrysalis_page, "Inside a chrysalis, a caterpillar turns into a butterfly."),
]

"""Bugs Around the World (10): mantises, stick and leaf insects, beetles,
a gentle tarantula and termites, each in its own habitat.

Built from lib + bug_common; local helpers below.
"""
import math
from lib import *
from books.bugs.bug_common import *


# ------------------------------------------------------------------ helpers

def bumpy_circle(cx, cy, r, n=18, bump=0.13, fill=PAPER, sw=SW):
    """Fuzzy outline (scalloped circle)."""
    d = f"M{cx + r:.1f},{cy:.1f}"
    for i in range(n):
        a1 = 2 * math.pi * (i + 1) / n
        am = 2 * math.pi * (i + 0.5) / n
        d += (f" Q{cx + r*(1 + 2*bump)*math.cos(am):.1f},{cy + r*(1 + 2*bump)*math.sin(am):.1f} "
              f"{cx + r*math.cos(a1):.1f},{cy + r*math.sin(a1):.1f}")
    return P(d + " Z", fill=fill, sw=sw)


def cactus(x, y, s=1.0):
    p = [tube("M-30,-150 L-100,-150 L-100,-235", 46), tube("M30,-200 L95,-200 L95,-275", 42),
         R(-42, -330, 84, 330, rx=42),
         Ln("M-14,-300 L-14,-20 M14,-300 L14,-20", sw=SWD - 3)]
    return G(p, x, y, s)


def acacia(x, y, s=1.0):
    p = [tube("M0,0 Q-6,-90 0,-150 Q-30,-200 -70,-232", 30), tube("M0,-150 Q40,-195 80,-240", 26),
         P("M-215,-232 Q-225,-300 -130,-300 Q-70,-345 15,-322 Q100,-350 165,-302 "
           "Q240,-292 218,-236 Q0,-212 -215,-232 Z")]
    return G(p, x, y, s)


def fern(x, y, s=1.0, rot=0, n=7, length=260):
    p = [Ln(f"M0,0 Q20,{-length*0.5} 0,{-length}", sw=SWD)]
    for i in range(1, n + 1):
        t = i / (n + 1)
        yy = -length * t
        w = 52 * (1 - t * 0.6)
        p.append(E(-w * 0.6, yy, w * 0.6, 13, rot=-25, sw=SWD - 1))
        p.append(E(w * 0.6, yy - 6, w * 0.6, 13, rot=25, sw=SWD - 1))
    return G(p, x, y, s, rot)


def vine(x, y0, y1, side=1):
    """Hanging jungle vine from the top edge with leaves."""
    d = f"M{x},{y0} Q{x + 40*side},{(y0 + y1)/2} {x},{y1}"
    p = [Ln(d, sw=SWD)]
    for i, t in enumerate((0.25, 0.5, 0.75, 0.97)):
        yy = y0 + (y1 - y0) * t
        xx = x + 40 * side * 2 * t * (1 - t) * 1.0
        p.append(leaf(xx, yy, 0.6, rot=(60 if i % 2 else -60)))
    return "".join(p)


def orchid(x, y, s=1.0, rot=0):
    p = [E(0, -48, 22, 40, sw=SWD), E(-44, 18, 22, 38, rot=-120, sw=SWD), E(44, 18, 22, 38, rot=120, sw=SWD),
         E(-42, -8, 36, 24, rot=-15, sw=SWD), E(42, -8, 36, 24, rot=15, sw=SWD),
         P("M-22,6 Q-30,52 0,58 Q30,52 22,6 Q0,-6 -22,6 Z", sw=SWD),
         C(0, -6, 10, sw=SWD - 2)]
    return G(p, x, y, s, rot)


def hibiscus(x, y, s=1.0, rot=0):
    p = []
    for i in range(5):
        p.append(G(P("M0,0 Q-62,-40 -48,-100 Q0,-130 48,-100 Q62,-40 0,0 Z", sw=SWD), 0, 0, 1, rot=72 * i))
    p += [tube("M0,0 Q20,-50 40,-95", 10), C(40, -100, 12, sw=SWD - 2), C(0, 0, 18, sw=SWD)]
    return G(p, x, y, s, rot)


def pebbles(pts):
    return "".join(E(px, py, r, r * 0.6, sw=SWD - 1) for px, py, r in pts)


def sparkles(pts, r=24):
    return "".join(sparkle(px, py, r) for px, py in pts)


def bug_legs(pairs, w=14):
    return "".join(tube(d, w) for d in pairs)


# ------------------------------------------------------------------ characters

def mantis(x=0, y=0, s=1.0, wave=True, petals=False, flip=False):
    """Upright chibi mantis facing viewer-right, feet at y=0, ~430 tall."""
    p = []
    # walking legs
    p.append(bug_legs(["M-60,-175 Q-110,-120 -140,0", "M-20,-175 Q-40,-90 -60,0", "M30,-185 Q70,-100 90,0"], 16))
    if petals:  # orchid-mantis petal lobes on the legs
        p += [E(-112, -100, 34, 22, rot=-55, sw=SWD), E(-45, -95, 30, 20, rot=-70, sw=SWD),
              E(68, -100, 30, 20, rot=60, sw=SWD)]
    # abdomen + wing
    p.append(E(-90, -200, 130, 52, rot=-18))
    p.append(E(-70, -215, 110, 36, rot=-18, sw=SWD))
    if petals:
        p.append(E(-150, -168, 40, 30, rot=-18, sw=SWD))
    # thorax
    p.append(tube("M20,-200 Q28,-270 40,-330", 44))
    # folded arm (left)
    p.append(tube("M28,-290 L-30,-255 L0,-215", 26))
    # head
    p.append(antenna(20, -400, -10, -480, bend=-20))
    p.append(antenna(80, -400, 120, -478, bend=20))
    p.append(P("M-35,-372 Q-30,-420 48,-424 Q126,-420 130,-372 Q118,-318 48,-305 Q-22,-318 -35,-372 Z"))
    p.append(C(-8, -380, 26, sw=SWD) + C(104, -380, 26, sw=SWD))
    p.append(eye(-8, -380, 0.9) + eye(104, -380, 0.9))
    p.append(cheek(10, -340, 0.8) + cheek(86, -340, 0.8) + smile(48, -340, 14, sw=SWD - 1))
    # waving arm (right)
    if wave:
        p.append(tube("M55,-290 L135,-310 L130,-400", 26))
        p.append(Ln("M165,-420 Q180,-400 172,-378 M188,-438 Q210,-405 196,-368", sw=SWD - 2))
    else:
        p.append(tube("M55,-290 L110,-255 L80,-215", 26))
    return G(p, x, y, s, flip=flip)


def termite(x=0, y=0, s=1.0, flip=False):
    """Tiny walking termite facing right, ~90 tall at s=1."""
    p = [bug_legs(["M-40,-30 L-55,0", "M-10,-30 L-14,0", "M20,-30 L30,0"], 9),
         E(-55, -42, 40, 28, sw=SWD), C(0, -45, 22, sw=SWD),
         antenna(42, -78, 40, -112, bend=-12, knob=7), antenna(60, -76, 78, -106, bend=12, knob=7),
         C(48, -52, 32, sw=SWD), bug_face(52, -56, 0.42)]
    return G(p, x, y, s, flip=flip)


# ------------------------------------------------------------------ pages

def praying_mantis():
    items = [
        vine(120, 30, 380, 1), vine(880, 30, 300, -1),
        big_leaf(140, 1010, 1.2, rot=-25), big_leaf(870, 1000, 1.15, rot=25),
        fern(250, 1040, 0.9, rot=-10), fern(760, 1040, 0.85, rot=12),
        hibiscus(160, 560, 0.75, rot=10),
        # the leafy branch the mantis stands on
        P("M180,880 Q500,820 860,880 Q880,905 850,915 Q500,870 190,915 Q160,900 180,880 Z"),
        Ln("M240,895 Q500,860 820,895", sw=SWD - 3),
        big_leaf(860, 890, 0.6, rot=70),
        mantis(520, 870, 1.15, wave=True),
        butterfly(820, 420, 0.9, rot=15),
    ]
    return page(items)


def stick_insect():
    br = "M60,980 Q400,780 940,520"
    items = [
        sun(830, 170, 70), cloud(180, 170, 1.0), cloud(560, 110, 0.7),
        tube(br, 46),
        tube("M330,830 Q300,720 250,660", 22), tube("M640,680 Q700,600 690,520", 20),
        tube("M760,620 Q820,640 880,700", 18),
        leaf(250, 660, 1.1, rot=-40), leaf(690, 520, 1.1, rot=20), leaf(880, 700, 1.0, rot=130),
        leaf(500, 760, 0.9, rot=-140), leaf(150, 940, 1.0, rot=-120),
        C(220, 870, 20, sw=SWD), C(250, 895, 18, sw=SWD),  # gumnuts
        # stick insect lying along the branch (above it) - the clear subject
        G([bug_legs(["M-300,-16 L-350,-80 L-410,10", "M-160,-18 L-200,-90 L-250,20",
                     "M-40,-18 L-70,-95 L-120,25", "M60,-18 L110,-95 L150,25",
                     "M180,-18 L230,-90 L290,15", "M250,-20 L300,-80 L360,-10"], 10),
           tube("M-440,-12 L310,-20", 38),
           Ln("M-300,-14 L-300,-24 M-160,-14 L-160,-26 M-40,-16 L-40,-28 M80,-16 L80,-28 M200,-18 L200,-30",
              sw=SWD - 3),
           antenna(372, -88, 440, -190, bend=-14), antenna(410, -70, 520, -130, bend=14),
           C(375, -30, 72), bug_face(386, -36, 0.95)], 440, 735, 1.0, rot=-24),
        leaf(780, 900, 1.0, rot=160), leaf(840, 860, 0.9, rot=120),
    ]
    return page(items)


def leaf_insect():
    body = P("M-200,-60 Q-120,-170 40,-150 Q170,-130 210,-60 Q170,10 40,20 Q-120,20 -200,-60 Z")
    veins = Ln("M-190,-62 Q0,-80 205,-62 M-120,-70 L-80,-130 M-120,-62 L-80,-10 M-30,-72 L10,-140 "
               "M-30,-66 L10,0 M60,-70 L100,-130 M60,-66 L100,-6", sw=SWD - 3)
    legs = [G([Ln("M0,30 L0,0", sw=SWD + 2), P("M0,0 Q30,-30 0,-70 Q-30,-30 0,0 Z", sw=SWD),
               Ln("M0,-6 L0,-60", sw=SWD - 4)],
              lx, ly, 1.0, rot=r) for lx, ly, r in
            [(-110, 8, 200), (-20, 18, 180), (90, 10, 160), (-110, -140, -20), (-20, -150, 0), (90, -140, 20)]]
    insect = G(legs + [body, veins, C(240, -66, 48), bug_face(248, -70, 0.6),
                       antenna(250, -110, 300, -170, bend=-10), antenna(268, -106, 340, -140, bend=10)],
               470, 640, 1.2, rot=-8)
    items = [
        big_leaf(200, 1060, 1.6, rot=-25), big_leaf(800, 1060, 1.6, rot=25),
        big_leaf(500, 1100, 1.3, rot=0),
        fern(330, 1080, 0.8, rot=-30), fern(680, 1080, 0.8, rot=30),
        vine(90, 30, 330, 1), vine(910, 30, 260, -1),
        insect,
        C(200, 380, 16, sw=SWD), C(820, 420, 14, sw=SWD), C(780, 360, 10, sw=SWD),  # rain drops
    ]
    return page(items)


def rhino_beetle():
    beetle = G([
        bug_legs(["M-90,-40 L-120,10", "M-10,-40 L-20,12", "M70,-40 L95,10"], 18),
        E(-20, -130, 175, 115),
        Ln("M-20,-245 Q-10,-130 -20,-18", sw=SWD),
        Ln("M-140,-180 Q-100,-215 -40,-225", sw=SWD - 3),
        C(170, -100, 74),
        P("M180,-160 Q235,-230 205,-330 Q250,-250 228,-150 Z"),
        P("M150,-168 Q140,-205 122,-225 Q160,-215 172,-165 Z", sw=SWD),
        bug_face(180, -100, 0.75),
        antenna(225, -130, 280, -175, bend=-10),
    ], 470, 890, 1.05)
    lifted_leaf = big_leaf(700, 560, 1.0, rot=-75)
    items = [
        P("M40,920 Q300,880 960,915 L960,975 Q500,950 40,985 Z"),           # mossy log
        Ln("M120,950 Q300,930 500,945 M600,940 Q780,930 900,945", sw=SWD - 3),
        C(70, 952, 30, sw=SWD), C(70, 952, 14, sw=SWD - 3),
        mushroom(170, 920, 1.2), mushroom(250, 920, 0.8),
        fern(880, 920, 0.9, rot=15), fern(780, 920, 0.6, rot=-5),
        beetle, lifted_leaf,
        vine(130, 30, 400, 1),
        Ln("M760,420 Q780,400 810,410 M800,450 Q820,430 850,440", sw=SWD - 3),   # effort lines
        ground(1060, 40, 960, 12),
    ]
    return page(items)


def tarantula():
    legs = []
    for i in (3, 2, 1, 0):                      # back legs first so front legs overlap them
        for side in (-1, 1):
            if side == 1 and i == 0:
                continue                        # this one waves
            legs.append(tube(f"M{side*95},{-200 + 30*i} L{side*(175 + 72*i)},{-330 + 45*i} "
                             f"L{side*(200 + 78*i)},0", 26))
    wave = (tube("M95,-200 L215,-330 L260,-470", 26) +
            Ln("M295,-490 Q313,-470 305,-445 M317,-510 Q340,-475 327,-438", sw=SWD - 2))
    spider = G(legs + [wave,
                       bumpy_circle(0, -255, 70, n=14, bump=0.1),
                       bumpy_circle(0, -140, 125, n=22, bump=0.09),
                       bug_face(0, -150, 1.2)], 500, 920, 1.15)
    items = [
        sun(160, 170, 75),
        Ln("M40,820 Q300,760 560,810 Q780,850 960,790", sw=SW),           # dunes
        Ln("M40,980 Q260,930 500,970 Q760,1010 960,950", sw=SWD),
        cactus(110, 860, 0.8), cactus(900, 840, 0.7),
        rock(780, 960, 1.0), pebbles([(300, 1000, 22), (660, 1040, 18), (420, 1060, 14)]),
        spider,
    ]
    return page(items)


def jewel_beetle():
    beetle = G([
        bug_legs(["M-60,-60 L-130,-100", "M-60,0 L-140,10", "M-55,60 L-120,120",
                  "M60,-60 L130,-100", "M60,0 L140,10", "M55,60 L120,120"], 16),
        P("M-95,-60 Q-110,120 0,190 Q110,120 95,-60 Q0,-90 -95,-60 Z"),          # wing cases
        Ln("M0,-80 L0,188", sw=SWD),
        P("M-80,0 Q-40,-10 -12,0 L-12,40 Q-45,32 -85,42 Z", sw=SWD - 2),
        P("M80,0 Q40,-10 12,0 L12,40 Q45,32 85,42 Z", sw=SWD - 2),
        P("M-60,90 Q-35,82 -12,90 L-12,125 Q-35,120 -50,128 Z", sw=SWD - 2),
        P("M60,90 Q35,82 12,90 L12,125 Q35,120 50,128 Z", sw=SWD - 2),
        E(0, -90, 82, 40),                                                       # thorax
        antenna(-30, -180, -90, -250, bend=-15), antenna(30, -180, 90, -250, bend=15),
        C(0, -150, 62), bug_face(0, -152, 0.75),
    ], 500, 640, 1.05)
    items = [
        G([P("M0,0 Q260,-200 0,-640 Q-260,-200 0,0 Z"),
           Ln("M0,-20 L0,-600 M0,-180 L120,-290 M0,-180 L-120,-290 M0,-360 L95,-460 M0,-360 L-95,-460", sw=SWD - 3)],
          500, 1080, 1.05, rot=-6),
        hibiscus(170, 300, 0.9, rot=20), hibiscus(840, 880, 0.8, rot=-20),
        beetle,
        sparkles([(170, 260), (830, 230), (210, 520), (820, 560)], 30),
        sparkles([(300, 140), (700, 120)], 20),
    ]
    return page(items)


def termite_mound():
    mound = P("M250,980 Q270,820 330,700 Q350,560 400,470 Q420,330 470,250 Q500,210 525,255 "
              "Q560,330 580,440 Q620,400 640,450 Q660,560 690,660 Q740,800 760,980 Z")
    holes = "".join(E(hx, hy, rx, rx * 0.75, sw=SWD) for hx, hy, rx in
                    [(500, 360, 22), (460, 540, 26), (600, 560, 22), (380, 760, 30), (650, 800, 26), (520, 870, 28)])
    items = [
        sun(160, 160, 70),
        Ln("M40,860 Q200,810 360,850 M660,840 Q820,800 960,850", sw=SWD),        # far hills
        acacia(840, 860, 0.9),
        mound, holes,
        termite(380, 760, 0.55), termite(650, 800, 0.5, flip=True),
        termite(330, 1010, 0.9), termite(700, 1015, 0.85, flip=True), termite(520, 1040, 0.8),
        grass(100, 1000, 1.2), grass(890, 1000, 1.1), grass(200, 1040, 0.9),
        ground(990, 40, 960, 10),
    ]
    return page(items)


def orchid_mantis():
    stems = [Ln("M120,1080 Q160,700 330,520", sw=SWD), Ln("M880,1080 Q840,760 700,560", sw=SWD),
             Ln("M500,1080 L500,900", sw=SWD)]
    flowers = [orchid(330, 500, 1.0, rot=10), orchid(200, 700, 0.9, rot=-15), orchid(150, 900, 0.8),
               orchid(700, 540, 1.0, rot=-10), orchid(820, 760, 0.9, rot=15), orchid(860, 950, 0.75)]
    items = stems + flowers + [
        big_leaf(380, 1090, 1.1, rot=-50), big_leaf(620, 1090, 1.1, rot=50),
        P("M330,930 Q500,880 670,930 Q500,960 330,930 Z"),                 # leaf perch
        mantis(500, 920, 0.95, wave=True, petals=True),
        butterfly(500, 170, 0.8),
        sparkles([(250, 330), (760, 340)], 20),
    ]
    return page(items)


def weevil():
    bug = G([
        bug_legs(["M-80,-40 L-105,8", "M-10,-40 L-15,10", "M60,-45 L80,8"], 16),
        E(-30, -125, 150, 105),
        Ln("M-160,-150 Q-60,-170 60,-200", sw=SWD - 3), Ln("M-170,-95 Q-60,-110 80,-140", sw=SWD - 3),
        C(130, -150, 62),
        tube("M170,-130 Q260,-110 300,-40", 26),                     # long snout
        antenna(230, -112, 250, -200, bend=-15),
        eye(130, -160, 0.85), cheek(150, -128, 0.7), smile(112, -125, 12, sw=SWD - 1),
    ], 420, 760, 1.25)
    acorn = G([P("M-70,-80 Q-80,40 0,80 Q80,40 70,-80 Z"),
               P("M-90,-80 Q-90,-140 0,-145 Q90,-140 90,-80 Q0,-65 -90,-80 Z"),
               Ln("M-60,-115 L60,-115 M-70,-95 L70,-95", sw=SWD - 3), tube("M0,-145 L8,-180", 14)],
              790, 870, 1.0)
    oak = G([P("M0,0 Q-40,-30 -30,-70 Q-60,-90 -30,-120 Q-50,-160 0,-180 Q50,-160 30,-120 "
               "Q60,-90 30,-70 Q40,-30 0,0 Z", sw=SWD), Ln("M0,-6 L0,-160", sw=SWD - 3)], 0, 0, 1)
    items = [
        G(oak, 160, 420, 1.4, rot=-25), G(oak, 860, 380, 1.3, rot=30),
        sun(500, 200, 60),
        acorn, acorn_small(160, 1000),
        mushroom(250, 1000, 1.0),
        Ln("M40,800 Q500,760 960,800", sw=SW),                          # the stem the weevil walks on
        P("M60,770 Q500,730 940,770 L940,800 Q500,760 60,800 Z"),
        bug,
        grass(400, 1010, 1.0), grass(560, 1020, 0.9),
        ground(1010, 40, 960, 10),
    ]
    return page(items)


def acorn_small(x, y):
    return G([P("M-70,-80 Q-80,40 0,80 Q80,40 70,-80 Z"),
              P("M-90,-80 Q-90,-140 0,-145 Q90,-140 90,-80 Q0,-65 -90,-80 Z"),
              Ln("M-60,-115 L60,-115", sw=SWD - 3)], x, y - 80, 0.55, rot=-20)


def dung_beetle():
    ball = C(320, 830, 150)
    ball_lines = Ln("M220,760 Q260,740 290,760 M360,880 Q400,860 420,890 M250,890 Q270,910 300,900", sw=SWD - 3)
    beetle = G([
        bug_legs(["M-60,-40 L-90,10", "M10,-40 L20,10"], 16),
        tube("M-110,-120 L-170,-150", 18), tube("M-100,-80 L-170,-60", 18),   # pushing legs
        E(20, -120, 140, 95),
        Ln("M20,-215 Q30,-120 20,-26", sw=SWD),
        C(170, -95, 64), bug_face(176, -98, 0.72, mouth="open"),
        antenna(205, -150, 250, -205, bend=-10), antenna(222, -140, 285, -175, bend=10),
    ], 640, 980, 1.0, flip=True)
    items = [
        sun(830, 170, 75), cloud(200, 160, 0.9),
        Ln("M40,720 Q300,660 560,710 Q800,760 960,690", sw=SWD),         # dune
        G(acacia(0, 0, 1.0), 120, 700, 0.55),
        ball, ball_lines, beetle,
        Ln("M820,900 Q860,880 900,900 M840,940 Q880,920 920,940", sw=SWD - 2),   # movement lines
        pebbles([(150, 1040, 20), (560, 1060, 16), (880, 1040, 24)]),
        grass(470, 1000, 0.9), grass(900, 1000, 1.0),
        ground(985, 40, 960, 10),
    ]
    return page(items)


ITEMS = [
    ("Praying Mantis Says Hello", praying_mantis, "A praying mantis can turn its head to look behind it."),
    ("Stick Insect Hides on a Branch", stick_insect, "Stick insects look just like twigs."),
    ("Leaf Insect in Disguise", leaf_insect, "Leaf insects are shaped like leaves to hide from birds."),
    ("Rhinoceros Beetle Lifts a Leaf", rhino_beetle, "Rhinoceros beetles are super strong for their size."),
    ("Tarantula Waves Hello", tarantula, "Tarantulas are big, hairy spiders that are mostly gentle."),
    ("Jewel Beetle Shines in the Sun", jewel_beetle, "Jewel beetles sparkle like shiny gems."),
    ("Termite Mound in the Savanna", termite_mound, "Termites build mounds taller than a grown-up."),
    ("Orchid Mantis Among the Flowers", orchid_mantis, "Orchid mantises look like pretty flower petals."),
    ("Weevil With a Long Nose", weevil, "Weevils have a long snout with tiny jaws on the end."),
    ("Dung Beetle Rolls a Ball", dung_beetle, "Dung beetles roll balls many times bigger than themselves."),
]

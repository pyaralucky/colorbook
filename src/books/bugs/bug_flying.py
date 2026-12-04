"""Buzzing and Flying Bugs (10).

Built on the shared bug_common characters (bee, daisy, bug_face ...) plus local
flying bugs: dragonfly, firefly, hoverfly, damselfly, cicada, cricket, stag beetle.
"""
import math
from lib import *
from books.bugs.bug_common import *


# ------------------------------------------------------------------ helpers

def note(x, y, s=1.0, double=False):
    """Music note outline (head + stem + flag), no text."""
    out = [E(x, y, 22*s, 16*s, rot=-20, sw=SWD), Ln(f"M{x + 19*s},{y - 6*s} L{x + 19*s},{y - 90*s}", sw=SWD)]
    if double:
        out += [E(x + 70*s, y - 14*s, 22*s, 16*s, rot=-20, sw=SWD),
                Ln(f"M{x + 89*s},{y - 20*s} L{x + 89*s},{y - 104*s}", sw=SWD),
                P(f"M{x + 19*s},{y - 90*s} L{x + 89*s},{y - 104*s} L{x + 89*s},{y - 84*s} L{x + 19*s},{y - 70*s} Z", sw=SWD)]
    else:
        out.append(Ln(f"M{x + 19*s},{y - 90*s} Q{x + 50*s},{y - 70*s} {x + 44*s},{y - 40*s}", sw=SWD))
    return "".join(out)


def motion(x, y, n=3, length=60, gap=26, sw=SWD - 1):
    """Short horizontal speed lines starting at x going left."""
    return "".join(Ln(f"M{x},{y + i*gap} L{x - length + i*12},{y + i*gap}", sw=sw) for i in range(n))


def zz(x, y, s=1.0):
    """Sleepy Z shape drawn as a path (not a letter glyph)."""
    return Ln(f"M{x},{y} L{x + 30*s},{y} L{x},{y + 30*s} L{x + 30*s},{y + 30*s}", sw=SWD)


def lily_pad(x, y, rx=110, ry=40):
    """Round pad seen at an angle, with a wedge notch cut towards the viewer."""
    a0, a1 = math.radians(75), math.radians(105)
    x0, y0 = x + rx*math.cos(a0), y + ry*math.sin(a0)
    x1, y1 = x + rx*math.cos(a1), y + ry*math.sin(a1)
    return (P(f"M{x},{y} L{x0:.1f},{y0:.1f} A{rx},{ry} 0 1,0 {x1:.1f},{y1:.1f} Z", sw=SWD) +
            Ln(f"M{x},{y} L{x - rx*0.6:.1f},{y - ry*0.3:.1f} M{x},{y} L{x + rx*0.6:.1f},{y - ry*0.3:.1f}", sw=SWD - 4))


def cattail(x, y, h=330, lean=0):
    return (Ln(f"M{x},{y} Q{x + lean*0.4},{y - h*0.5} {x + lean},{y - h}", sw=SWD) +
            R(x + lean - 16, y - h - 20, 32, 110, rx=16, sw=SWD, rot=lean / 10) +
            Ln(f"M{x + lean},{y - h - 20} L{x + lean},{y - h - 60}", sw=SWD))


def reed_leaf(x, y, h=260, lean=40):
    return P(f"M{x - 10},{y} Q{x - 6},{y - h*0.6} {x + lean},{y - h} Q{x + 10},{y - h*0.6} {x + 12},{y} Z", sw=SWD)


def wing(x, y, rx, ry, rot, veins=True):
    out = E(x, y, rx, ry, rot=rot, sw=SWD)
    if veins:
        out += G(Ln(f"M{-rx*0.75},0 Q0,{-ry*0.25} {rx*0.75},0", sw=SWD - 3), x, y, 1, rot=rot)
    return out


def fuzzy_circle(cx, cy, r, n=22, bump=10):
    d = ""
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        if i == 0:
            d = f"M{px:.1f},{py:.1f}"
        else:
            am = 2 * math.pi * (i - 0.5) / n
            qx, qy = cx + (r + bump * 1.8) * math.cos(am), cy + (r + bump * 1.8) * math.sin(am)
            d += f" Q{qx:.1f},{qy:.1f} {px:.1f},{py:.1f}"
    return P(d + " Z")


# ------------------------------------------------------------------ bugs

def bumblebee(x, y, s=1.0, eyes="closed", flip=False):
    """Fluffy round bumblebee, body centre at (x, y)."""
    p = [E(-30, -150, 48, 66, rot=-25, sw=SWD), E(40, -150, 48, 66, rot=25, sw=SWD),
         fuzzy_circle(0, 0, 150, n=24, bump=11),
         band(0, 0, 150, 150, -75, -25), band(0, 0, 150, 150, 30, 80),
         antenna(140, -100, 128, -175, bend=-20), antenna(178, -96, 215, -165, bend=20),
         fuzzy_circle(160, -20, 78, n=14, bump=8),
         bug_face(168, -24, 0.85, eyes=eyes)]
    return G(p, x, y, s, flip=flip)


def dragonfly(x, y, s=1.0, rot=0, eyes="open"):
    """Top-view dragonfly facing right, thorax at (x, y), ~520 long."""
    p = [wing(40, -120, 40, 125, 14), wing(40, 120, 40, 125, -14),
         wing(-35, -112, 34, 112, -16), wing(-35, 112, 34, 112, 16),
         tube("M-40,0 Q-190,8 -340,0", 34)]
    for i in range(6):
        sx = -90 - i * 42
        p.append(Ln(f"M{sx},-17 L{sx},17", sw=SWD - 2))
    p += [E(0, 0, 56, 44), C(92, 0, 60), bug_face(98, -4, 0.8, eyes=eyes)]
    return G(p, x, y, s, rot=rot)


def firefly(x, y, s=1.0, rot=0, eyes="open", rays=True):
    """Front-view firefly, glowing tail at the bottom, ~330 tall. Base ~ y=0."""
    p = []
    if rays:
        for i in range(9):
            a = math.radians(-10 + i * 25)
            p.append(Ln(f"M{95*math.cos(a):.1f},{-40 + 95*math.sin(a):.1f} "
                        f"L{140*math.cos(a):.1f},{-40 + 140*math.sin(a):.1f}", sw=SWD - 1))
    p += [E(-70, -170, 50, 85, rot=-35, sw=SWD), E(70, -170, 50, 85, rot=35, sw=SWD),
          C(0, -45, 62),
          E(0, -140, 75, 90),
          Ln("M0,-225 L0,-60", sw=SWD),
          antenna(-20, -280, -60, -360, bend=-15), antenna(20, -280, 60, -360, bend=15),
          C(0, -240, 58), bug_face(0, -244, 0.72, eyes=eyes)]
    return G(p, x, y, s, rot=rot)


def hoverfly(x, y, s=1.0, flip=False, eyes="open"):
    """Slim striped hoverfly facing right, ~360 wide. Base ~ y=0."""
    p = [wing(-30, -205, 120, 34, -30), wing(40, -215, 110, 30, -60)]
    for lx in (-30, 10, 50):
        p.append(Ln(f"M{lx},-75 L{lx - 12},-30", sw=SWD))
    p += [E(-30, -115, 140, 58)]
    for x0 in (-120, -60, 0):
        p.append(band(-30, -115, 140, 58, x0, x0 + 30))
    p += [C(125, -128, 64), C(110, -175, 26, sw=SWD), C(152, -172, 24, sw=SWD),
          bug_face(132, -118, 0.75, eyes=eyes)]
    return G(p, x, y, s, flip=flip)


def damselfly(x, y, s=1.0, flip=False, eyes="open"):
    """Side-view damselfly, wings folded over its back, perched; feet at y=0."""
    p = [Ln("M-20,-30 L-36,0 M10,-30 L4,0 M36,-28 L46,0", sw=SWD),
         tube("M-30,-50 Q-200,-40 -380,-30", 24)]
    for i in range(7):
        sx = -80 - i * 42
        p.append(Ln(f"M{sx},-60 L{sx},-34", sw=SWD - 3))
    p += [E(-150, -118, 160, 22, rot=-10, sw=SWD), E(-140, -142, 158, 20, rot=-17, sw=SWD),
          E(0, -55, 48, 36), C(78, -78, 54), bug_face(84, -80, 0.72, eyes=eyes)]
    return G(p, x, y, s, flip=flip)


def cicada(x, y, s=1.0, eyes="open"):
    """Front-view cicada clinging on, ~430 tall, base ~ y=0."""
    p = [P("M-20,-300 Q-150,-250 -120,-60 Q-90,10 -10,-20 Z", sw=SWD),
         P("M20,-300 Q150,-250 120,-60 Q90,10 10,-20 Z", sw=SWD)]
    for side in (-1, 1):
        p.append(Ln(f"M{25*side},-270 Q{95*side},-200 {80*side},-60 M{40*side},-200 L{105*side},-170 "
                    f"M{40*side},-130 L{108*side},-110", sw=SWD - 3))
        p.append(Ln(f"M{70*side},-240 L{150*side},-230 M{70*side},-160 L{155*side},-150", sw=SWD))
    p += [E(0, -160, 46, 140),
          E(0, -310, 105, 62),
          C(-96, -322, 34), C(96, -322, 34),
          eye(-96, -322, 0.9), eye(96, -322, 0.9),
          cheek(-45, -285, 0.8), cheek(45, -285, 0.8),
          smile(0, -290, 16, sw=SWD - 1),
          C(-22, -345, 6, sw=SWD - 3), C(22, -345, 6, sw=SWD - 3)]
    return G(p, x, y, s)


def cricket(x, y, s=1.0, flip=False, eyes="open"):
    """Side-view cricket facing right, ~430 wide, feet at y=0."""
    p = [Ln("M135,-180 Q40,-360 -230,-330", sw=SWD), Ln("M160,-185 Q110,-390 -110,-400", sw=SWD),
         tube("M-105,-165 L-150,-6", 16),                                   # far hind shin
         tube("M40,-70 L60,-4", 16), tube("M95,-75 L125,-4", 16),           # front legs
         E(-5, -112, 140, 72),
         P("M-140,-120 Q-60,-200 95,-150 Q20,-125 -140,-120 Z", sw=SWD),   # wing cover
         Ln("M-110,-132 L60,-152 M-90,-122 L40,-138", sw=SWD - 3),
         E(-62, -150, 95, 34, rot=25),                                     # big hind thigh
         Ln("M-120,-170 L-20,-128", sw=SWD - 3),
         tube("M-146,-188 L-205,-6", 18),
         C(135, -132, 64), bug_face(143, -136, 0.78, eyes=eyes)]
    return G(p, x, y, s, flip=flip)


def stag_beetle(x, y, s=1.0, eyes="open"):
    """Front-view stag beetle flying upward with wing cases open, ~500 tall, base ~ y=0."""
    p = [wing(-140, -200, 120, 42, -35), wing(140, -200, 120, 42, 35),
         P("M-30,-250 Q-170,-300 -200,-170 Q-140,-170 -40,-200 Z", sw=SWD),
         P("M30,-250 Q170,-300 200,-170 Q140,-170 40,-200 Z", sw=SWD),
         Ln("M-50,-40 L-90,-5 M50,-40 L90,-5 M-60,-110 L-110,-90 M60,-110 L110,-90", sw=SWD),
         E(0, -130, 78, 112),
         Ln("M0,-240 L0,-25", sw=SWD - 3),
         tube("M-30,-330 Q-80,-400 -40,-460", 22), tube("M-60,-395 L-95,-410", 14),
         tube("M30,-330 Q80,-400 40,-460", 22), tube("M60,-395 L95,-410", 14),
         C(0, -290, 62), bug_face(0, -294, 0.75, eyes=eyes)]
    return G(p, x, y, s)


def beehive(x, y, s=1.0):
    """Traditional rounded hive (skep) on a little stand, base at (x, y)."""
    p = [R(-170, -40, 340, 40, rx=10),
         R(-140, 0, 30, 70, rx=6), R(110, 0, 30, 70, rx=6),
         P("M-160,-40 Q-175,-260 -60,-350 Q0,-385 60,-350 Q175,-260 160,-40 Z")]
    for yy, hw in ((-100, 160), (-170, 152), (-235, 130), (-295, 95)):
        p.append(Ln(f"M{-hw},{yy} Q0,{yy + 18} {hw},{yy}", sw=SWD))
    p.append(E(0, -70, 42, 30))
    return G(p, x, y, s)


def hexagon(cx, cy, r, sw=SWD):
    pts = " L".join(f"{cx + r*math.cos(math.radians(60*i)):.1f},{cy + r*math.sin(math.radians(60*i)):.1f}" for i in range(6))
    return P("M" + pts + " Z", sw=sw)


def honey_pot(x, y, s=1.0):
    p = [P("M-90,0 Q-130,-80 -90,-160 L90,-160 Q130,-80 90,0 Z"),
         R(-100, -190, 200, 40, rx=14),
         P("M-90,-160 Q-60,-120 -40,-150 Q-20,-100 0,-150 Q30,-115 50,-150 Q70,-125 90,-160 Z", sw=SWD),
         tube("M60,-200 L150,-300", 14), E(165, -318, 26, 34, rot=40, sw=SWD),
         heart(0, -70, 1.0)]
    return G(p, x, y, s)


def oak_leaf(x, y, s=1.0, rot=0):
    return G([P("M0,0 Q-30,-20 -40,-40 Q-70,-40 -50,-70 Q-80,-90 -45,-110 Q-60,-150 -15,-150 "
                "Q0,-190 15,-150 Q60,-150 45,-110 Q80,-90 50,-70 Q70,-40 40,-40 Q30,-20 0,0 Z", sw=SWD),
              Ln("M0,-5 L0,-160", sw=SWD - 3)], x, y, s, rot)


def acorn(x, y, s=1.0, rot=0):
    return G([E(0, 30, 34, 44, sw=SWD), P("M-44,0 Q0,-36 44,0 Q0,16 -44,0 Z", sw=SWD),
              Ln("M0,-18 L4,-40", sw=SWD)], x, y, s, rot)


# ------------------------------------------------------------------ pages

def bee_flowers():
    items = [sun(860, 140, 60), cloud(150, 170, 0.9),
             ground(1000, 40, 960, 12)]
    items += [daisy(170, 1010, 1.0, stem=330), daisy(820, 1010, 0.9, stem=380, petals=10),
              G(tulip(0, 0, 1.4), 400, 900), G(tulip(0, 0, 1.2), 620, 920),
              daisy(510, 1010, 0.7, stem=220, petals=7), grass_tufts(1010, [300, 700, 920], 1.0)]
    # dotted flight path
    for i in range(9):
        t = i / 8
        px, py = 200 + 330 * t, 520 - 140 * math.sin(t * math.pi)
        items.append(C(px, py, 7, sw=SWD - 3))
    items.append(bee(640, 560, 0.9))
    items.append(butterfly(860, 330, 0.9, rot=15))
    return page(items)


def bumblebee_nap():
    items = [cloud(180, 160, 0.9), cloud(780, 120, 0.7), heart(870, 320, 1.4), sparkle(120, 360, 26),
             ground(1030, 40, 960, 10)]
    # flower: back petals, bee, front cup, stem
    items += [tube("M500,1030 Q480,900 500,780", 26),
              big_leaf(470, 960, 0.9, rot=-60), big_leaf(530, 990, 0.8, rot=60)]
    for a in (-60, -25, 25, 60):
        items.append(G(E(0, -170, 95, 170), 500, 760, 1, rot=a))
    items.append(G(E(0, -190, 90, 175), 500, 760, 1))
    items.append(bumblebee(470, 560, 1.0))
    items.append(P("M300,600 Q300,800 500,800 Q700,800 700,600 Q600,680 500,640 Q400,680 300,600 Z"))
    items.append(Ln("M400,650 Q420,740 470,780 M600,650 Q580,740 530,780", sw=SWD - 2))
    items += [zz(700, 340, 1.0), zz(760, 270, 1.3), zz(840, 180, 1.6)]
    items += [G(flower(0, 0, 1.0, stem=80), 150, 900), G(flower(0, 0, 0.9, stem=70), 860, 920)]
    return page(items)


def dragonfly_pond():
    items = [sun(150, 140, 55), cloud(780, 140, 0.9)]
    items.append(E(500, 900, 450, 150))
    for rx in (180, 300):
        items.append(E(500, 905, rx, rx * 0.25, fill="none", sw=SWD - 3))
    items += [lily_pad(250, 900), lily_pad(720, 960, 120, 42), lily_pad(600, 840, 80, 28)]
    items.append(G([G(E(0, -30, 22, 40, sw=SWD), 0, 0, 1, rot=a) for a in (-50, -25, 0, 25, 50)], 730, 950))
    items += [cattail(90, 1000, 360, -20), cattail(130, 1010, 300, 25), reed_leaf(70, 1010, 300, -60),
              cattail(900, 1000, 380, 20), reed_leaf(930, 1010, 320, 60), cattail(870, 1010, 280, -25)]
    items.append(dragonfly(520, 470, 1.15, rot=-8))
    items.append(motion(150, 450, 3, 70))
    return page(items)


def firefly_night():
    items = [moon(820, 160, 70)]
    for sx, sy, r in ((150, 120, 26), (380, 200, 18), (600, 110, 22), (720, 330, 16), (100, 340, 16)):
        items.append(star(sx, sy, r))
    items += [G(tree(0, 0, 1.1), 130, 1000), G(tree(0, 0, 0.9), 880, 1000),
              ground(1000, 40, 960, 14),
              grass_tufts(1010, [260, 420, 600, 760], 1.2)]
    items.append(firefly(500, 760, 1.25))
    items.append(firefly(250, 500, 0.5, rot=-20))
    items.append(firefly(760, 560, 0.45, rot=18))
    items.append(firefly(560, 300, 0.38, rot=8))
    return page(items)


def hoverfly_daisy():
    items = [cloud(200, 150, 1.0), cloud(800, 230, 0.7)]
    items += [daisy(330, 1040, 1.7, stem=330, petals=12),
              daisy(820, 1040, 0.9, stem=280, petals=8),
              daisy(120, 1040, 0.7, stem=240, petals=7),
              ground(1040, 40, 960, 10), grass_tufts(1050, [480, 650, 940], 1.0)]
    items.append(hoverfly(690, 470, 0.95, flip=True))
    items += [Ln("M820,330 Q850,300 880,330", sw=SWD - 2), Ln("M840,370 Q880,330 920,370", sw=SWD - 2),
              Ln("M520,380 L470,380 M520,420 L460,420", sw=SWD - 1)]
    return page(items)


def damselfly_reed():
    items = [sun(840, 150, 55)]
    items.append(R(40, 860, 920, 250, rx=0, fill="none", sw=0))
    items.append(waves(900, 40, 960, amp=16, n=7))
    for yy in (980, 1060):
        items.append(waves(yy, 140 if yy == 980 else 80, 860 if yy == 980 else 920, amp=10, n=5, sw=SWD - 2))
    items += [reed_leaf(560, 940, 640, -40), reed_leaf(640, 940, 520, 70), reed_leaf(240, 940, 420, -70),
              cattail(320, 940, 520, 10), cattail(780, 940, 380, 30), reed_leaf(860, 940, 300, 50),
              cattail(150, 940, 330, -25)]
    items.append(lily_pad(450, 1010, 110, 36))
    items.append(tube("M470,940 Q440,700 505,425", 16))
    items.append(damselfly(505, 420, 1.05))
    items.append(butterfly(170, 230, 0.8, rot=-15))
    return page(items)


def beehive_honey():
    items = [sun(860, 130, 55), cloud(560, 120, 0.8)]
    # honeycomb panel on the left
    r = 46
    for row in range(6):
        for col in range(3):
            cx = 90 + col * r * 1.5 * 2 + (r * 1.5 if row % 2 else 0)
            cy = 200 + row * r * 0.87
            if cx < 380:
                items.append(hexagon(cx, cy, r))
    items.append(P("M60,450 Q120,500 160,470 Q180,540 210,480 Q260,520 300,470 L300,440 L60,440 Z", sw=SWD))
    items += [beehive(560, 930, 1.25), honey_pot(850, 1010, 0.8),
              ground(1010, 40, 960, 10), daisy(150, 1010, 0.8, stem=260), grass_tufts(1015, [300, 720], 1.0)]
    items += [bee(250, 640, 0.45), bee(820, 380, 0.4, flip=True), bee(850, 650, 0.35, flip=True)]
    for i in range(6):
        items.append(C(330 + i * 26, 600 - 30 * math.sin(i), 5, sw=SWD - 4))
    return page(items)


def cicada_tree():
    items = [cloud(180, 120, 0.8), cloud(760, 470, 0.6)]
    items.append(P("M300,1060 Q320,700 290,320 Q280,200 330,80 L520,80 Q560,200 540,360 "
                   "Q520,700 560,1060 Z"))
    items.append(P("M520,330 Q680,280 800,180 Q830,200 815,230 Q700,330 540,400 Z", sw=SWD))
    items += [Ln("M350,900 Q370,940 360,990 M480,700 Q500,760 490,800 M340,500 Q360,560 350,600", sw=SWD - 3),
              E(470, 900, 18, 30, fill="none", sw=SWD - 2)]
    for lx, ly, rt in ((800, 180, 40), (760, 240, 120), (700, 210, 10), (840, 250, 90)):
        items.append(big_leaf(lx, ly, 0.45, rot=rt))
    items.append(cicada(420, 760, 0.8))
    for k in range(3):
        rr = 60 + k * 40
        items.append(Ln(f"M{620 + k*10},{560 - rr*0.6} Q{620 + rr*0.7},560 {620 + k*10},{560 + rr*0.6}", sw=SWD - 1))
        items.append(Ln(f"M{220 - k*10},{560 - rr*0.6} Q{220 - rr*0.7},560 {220 - k*10},{560 + rr*0.6}", sw=SWD - 1))
    items += [ground(1060, 40, 960, 8), grass_tufts(1065, [150, 700, 880], 1.0), G(mushroom(0, 0, 1.0), 760, 1060)]
    return page(items)


def cricket_tune():
    items = [moon(160, 160, 60), star(400, 120, 22), star(860, 200, 26), star(700, 100, 16)]
    # big curved grass blade the cricket sits on
    items.append(P("M100,1060 Q300,760 760,700 Q860,700 920,740 Q840,730 760,745 Q360,800 160,1060 Z"))
    items += [reed_leaf(820, 1060, 380, 60), reed_leaf(880, 1060, 300, -50), reed_leaf(60, 1060, 320, 40)]
    items.append(cricket(520, 740, 1.0))
    items += [note(720, 420, 1.0), note(280, 470, 0.9, double=True), note(800, 260, 0.75)]
    items += [Ln("M680,560 Q700,530 690,500 M720,575 Q750,535 735,490", sw=SWD - 1)]
    items += [ground(1060, 40, 960, 8), grass_tufts(1065, [330, 520, 700], 1.1),
              G(flower(0, 0, 0.9, stem=80), 450, 980)]
    return page(items)


def stag_beetle_flight():
    items = [cloud(170, 180, 1.0), cloud(820, 120, 0.8), sun(840, 330, 45)]
    # oak branch top-left
    items.append(tube("M40,420 Q200,380 330,300", 26))
    items += [oak_leaf(150, 400, 0.8, rot=-20), oak_leaf(260, 340, 0.75, rot=40), oak_leaf(330, 300, 0.7, rot=80),
              acorn(210, 430, 0.9), acorn(300, 360, 0.8, rot=15)]
    # log at the bottom
    items.append(P("M120,1060 L120,950 Q120,900 170,900 L800,900 L800,1060 Z"))
    items.append(E(800, 980, 60, 80))
    items += [E(800, 980, 32, 46, fill="none", sw=SWD - 2), E(800, 980, 10, 16, fill="none", sw=SWD - 3),
              Ln("M220,940 L420,945 M480,1000 L700,1000 M300,1020 L420,1018", sw=SWD - 3),
              big_leaf(930, 1060, 0.6, rot=20), grass_tufts(1065, [80, 900], 1.0)]
    items.append(stag_beetle(560, 820, 1.0))
    items += [Ln("M480,860 L470,920 M560,860 L560,930 M640,860 L650,920", sw=SWD - 1)]
    return page(items)


ITEMS = [
    ("Bee Visits the Flowers", bee_flowers, "Bees carry pollen from flower to flower."),
    ("Bumblebee Naps in a Flower", bumblebee_nap, "Bumblebees are fluffy, round and very busy."),
    ("Dragonfly Over the Pond", dragonfly_pond, "Dragonflies can fly forwards, backwards and sideways."),
    ("Firefly Lights Up the Night", firefly_night, "Fireflies make their own light to talk to each other."),
    ("Hoverfly Hovers by a Daisy", hoverfly_daisy, "Hoverflies can stay still in the air like a tiny helicopter."),
    ("Damselfly on a Reed", damselfly_reed, "Damselflies fold their wings when they rest."),
    ("Beehive Full of Honey", beehive_honey, "Honeybees store honey in six-sided wax cells."),
    ("Cicada Sings in the Tree", cicada_tree, "Cicadas are some of the loudest insects in the world."),
    ("Cricket Plays a Tune", cricket_tune, "Crickets chirp by rubbing their wings together."),
    ("Stag Beetle Takes Flight", stag_beetle_flight, "Stag beetles have big jaws shaped like antlers."),
]

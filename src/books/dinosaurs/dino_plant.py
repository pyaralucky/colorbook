"""Plant-eating dinosaurs (10)."""
import math
from lib import *


# ------------------------------------------------------------ local helpers

def fern(x, y, s=1.0, rot=0, flip=False):
    items = []
    for i, yy in enumerate([-45, -80, -115, -148]):
        w = 30 - i * 4
        items.append(E(-w, yy, w, 11, rot=-28, sw=SWD))
        items.append(E(w, yy, w, 11, rot=28, sw=SWD))
    items.append(E(0, -176, 11, 22, sw=SWD))
    items.append(Ln("M0,0 Q8,-90 0,-165", sw=SWD))
    return G(items, x, y, s, rot, flip)


def ferns(x, y, s=1.0):
    return fern(x - 40*s, y, s*0.85, rot=-28) + fern(x + 40*s, y, s*0.85, rot=28) + fern(x, y, s)


def palm(x, y, s=1.0, flip=False):
    items = []
    for a in (-160, -120, -60, -20, 200):
        items.append(G(P("M0,0 Q70,-46 150,-14 Q70,-6 0,0 Z", sw=SWD), 30, -282, 1, rot=a + 180 if a > 180 else a))
    items.append(P("M-20,0 Q-12,-150 18,-282 L46,-276 Q22,-150 20,0 Z"))
    for yy in (-60, -120, -180, -235):
        items.append(Ln(f"M{-16 + (-yy)*0.08:.0f},{yy} Q{2 + (-yy)*0.08:.0f},{yy - 10} {20 + (-yy)*0.09:.0f},{yy}", sw=SWD - 2))
    items.append(C(22, -268, 16, sw=SWD))
    items.append(C(46, -262, 16, sw=SWD))
    return G(items, x, y, s, flip=flip)


def volcano(x, y, s=1.0):
    return G([cloud(10, -330, 0.55), cloud(-30, -400, 0.4),
              P("M-210,0 L-62,-250 Q-30,-232 0,-250 Q30,-232 62,-250 L210,0 Z"),
              Ln("M-62,-250 Q0,-275 62,-250", sw=SWD),
              P("M-50,-228 Q-60,-180 -40,-150 Q-25,-180 -18,-150 Q-6,-190 0,-232 Z", sw=SWD - 2),
              ], x, y, s)


def toes(cx, yb, w=22, n=3):
    out = []
    for i in range(n):
        xx = cx + (i - (n - 1) / 2) * w
        out.append(P(f"M{xx - 9},{yb} a9,9 0 0,1 18,0 Z", sw=SWD - 3))
    return "".join(out)


def leg(x, y, w, h):
    """Stubby leg: top-left at (x, y); toenails along the bottom."""
    return R(x, y, w, h, rx=w * 0.42) + toes(x + w / 2, y + h - 2, w * 0.28)


def note(x, y, s=1.0):
    return G([Ln("M20,0 L20,-70 Q40,-60 46,-40", sw=SWD), E(0, 0, 22, 16, rot=-20, sw=SWD)], x, y, s)


def scallop(cx, cy, r, n=14, bump=None, sw=SW, a0=0, a1=360):
    """Scalloped circle / arc (closed back to centre if partial)."""
    bump = bump or r * math.sin(math.pi / n) * 1.05
    full = (a1 - a0) >= 360
    pts = []
    k = n if full else n
    for i in range(k + 1):
        a = math.radians(a0 + (a1 - a0) * i / k)
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for p in pts[1:]:
        d += f" A{bump:.1f},{bump:.1f} 0 0,1 {p[0]:.1f},{p[1]:.1f}"
    d += " Z" if full else f" L{cx},{cy} Z"
    return P(d, sw=sw)


def lily(x, y, s=1.0):
    return G([P("M0,0 L-6,-30 A42,26 0 1,0 6,-30 Z", sw=SWD)], x, y, s)


def stage(items, gy, s=1.12, dy=90, ax=500):
    """Scale ground-standing items up around (ax, gy) and drop them by dy."""
    return G(items, ax - ax * s, gy - gy * s + dy, s)


def limb(x1, y1, x2, y2, w, sw=SW):
    """Rounded capsule from (x1, y1) to (x2, y2)."""
    L = math.hypot(x2 - x1, y2 - y1)
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return G(R(0, -w / 2, L, w, rx=w / 2, sw=sw), x1, y1, 1, rot=a)


def canopy(cx, cy, r, n=10):
    return scallop(cx, cy, r, n=n)


# ------------------------------------------------------------- the pages

def triceratops():
    scene = [sun(130, 140, 58), cloud(470, 110, 0.75),
             volcano(800, 560, 0.85),
             ground(950)]
    dino = [
        # tail + far legs
        P("M740,600 Q880,610 925,720 Q850,700 760,705 Z"),
        leg(470, 690, 74, 150), leg(700, 690, 74, 150),
        # body
        E(570, 640, 220, 140),
        E(610, 580, 42, 28, sw=SWD), E(690, 640, 30, 22, sw=SWD), E(520, 610, 24, 17, sw=SWD),
        Ln("M420,700 Q560,760 720,700", sw=SWD - 2),
        # near legs
        leg(410, 700, 84, 150), leg(640, 700, 84, 150),
        # frill
        scallop(380, 500, 140, n=13),
        C(380, 500, 92, fill="none", sw=SWD),
        C(330, 420, 14, sw=SWD - 2), C(410, 400, 14, sw=SWD - 2), C(460, 460, 14, sw=SWD - 2),
        # far brow horn (behind face)
        P("M325,480 Q315,400 300,345 Q340,395 365,478 Z"),
        # face + snout
        E(300, 560, 112, 96),
        # near brow horn (in front)
        P("M248,492 Q215,420 180,375 Q238,410 285,478 Q270,492 248,492 Z"),
        E(225, 608, 64, 50),
        P("M205,566 Q200,525 218,505 Q232,535 238,565 Z", sw=SWD),   # nose horn
        Dot(198, 600, 6),
        smile(232, 628, 26, 14),
        eye(300, 536, 1.25), cheek(335, 590),
        # front foot flower
    ]
    dino += [flower(130, 600, 1.15), tulip(80, 790, 0.9), ferns(890, 860, 0.9)]
    front = [flower(200, 1050, 0.8, stem=0), flower(540, 1070, 0.75, stem=0), flower(860, 1050, 0.8, stem=0),
             grass(370, 1060), grass(710, 1060), butterfly(140, 330, 0.9, rot=-10)]
    return page(scene + [stage(dino, 860, 1.1, 90, 520)] + front)


def stegosaurus():
    def plate(x, y, h, rot):
        return G(P(f"M-32,6 Q-40,{-h*0.55:.0f} 0,{-h} Q40,{-h*0.55:.0f} 32,6 Z"), x, y, 1, rot)
    scene = [sun(140, 150, 60), cloud(480, 120, 0.8), cloud(800, 210, 0.6),
             ground(940)]
    dino = [
        leg(400, 660, 80, 170), leg(650, 660, 70, 160),             # far legs
        plate(250, 560, 80, -45), plate(320, 505, 110, -28), plate(410, 465, 135, -12),
        plate(505, 455, 140, 4), plate(595, 475, 120, 20), plate(670, 515, 90, 38),
        # tail spikes
        P("M175,600 L105,545 L200,585 Z"), P("M140,620 L80,600 L150,640 Z"),
        P("M120,632 Q260,590 330,520 Q460,410 620,470 Q730,520 770,610 Q760,700 640,712 "
          "L360,712 Q240,700 120,632 Z"),
        Ln("M360,700 Q500,735 640,700", sw=SWD - 2),
        C(480, 560, 26, sw=SWD - 2), C(560, 600, 20, sw=SWD - 2), C(410, 610, 18, sw=SWD - 2),
        leg(360, 670, 92, 170), leg(610, 680, 80, 160),             # near legs
        # head
        P("M720,560 Q790,560 800,600 L770,660 Q730,650 715,620 Z"),
        E(830, 590, 92, 74),
        eye(845, 568, 1.15), cheek(812, 618), Dot(908, 588, 5),
        smile(868, 622, 26, 13),
    ]
    dino += [ferns(80, 840, 0.85), ferns(925, 840, 0.85)]
    front = [butterfly(860, 380, 0.9, rot=15),
             flower(220, 1050, 0.85, stem=0), flower(520, 1070, 0.8, stem=0), flower(790, 1050, 0.8, stem=0),
             grass(370, 1060), grass(660, 1060)]
    return page(scene + [stage(dino, 840, 1.08, 100, 510)] + front)


def brachiosaurus():
    scene = [sun(150, 140, 58), cloud(420, 110, 0.75),
             # tree trunk + canopy (right)
             P("M810,990 L830,380 L895,380 L915,990 Z"),
             canopy(860, 300, 125, 11), canopy(760, 420, 80, 8),
             Ln("M850,620 Q880,600 895,560", sw=SWD),
             ground(990)]
    dino = [
        P("M200,760 Q100,820 60,930 Q150,880 230,840 Z"),           # tail
        leg(280, 780, 78, 205), leg(520, 770, 82, 215),              # far legs
        P("M440,720 Q560,470 590,300 L700,320 Q640,500 590,760 Z"),  # neck
        E(390, 770, 225, 150),
        E(420, 720, 40, 28, sw=SWD), E(320, 790, 30, 22, sw=SWD), E(500, 800, 26, 18, sw=SWD),
        Ln("M240,840 Q390,900 560,840", sw=SWD - 2),
        leg(220, 800, 88, 195), leg(470, 790, 92, 205),              # near legs
        Ln("M560,560 Q600,560 630,540 M545,640 Q585,640 612,622", sw=SWD - 2),
        C(615, 222, 42),                                            # head crest bump
        E(650, 270, 92, 70),
        leaf(735, 300, 0.75, rot=110),
        eye(645, 250, 1.15), cheek(625, 298), Dot(722, 252, 5),
        smile(690, 300, 22, 11),
    ]
    front = [ferns(110, 990, 0.9), ferns(640, 990, 0.8),
             flower(300, 1060, 0.8, stem=0), flower(520, 1075, 0.7, stem=0), grass(420, 1060),
             butterfly(470, 380, 0.85, rot=-10)]
    return page(scene + dino + front)


def diplodocus():
    scene = [sun(860, 140, 58), cloud(560, 120, 0.8), cloud(130, 110, 0.55),
             palm(80, 860, 1.25),
             ground(860)]
    dino = [
        P("M720,630 Q880,590 955,450 Q920,620 760,720 Z"),          # tail
        leg(450, 690, 72, 165), leg(660, 690, 72, 165),
        P("M430,660 Q260,590 225,420 L310,395 Q330,540 470,600 Z"),  # neck
        E(570, 670, 200, 125),
        E(600, 620, 36, 24, sw=SWD), E(680, 680, 28, 20, sw=SWD), E(520, 690, 22, 16, sw=SWD),
        Ln("M420,740 Q570,790 720,740", sw=SWD - 2),
        leg(410, 700, 82, 160), leg(620, 700, 82, 160),
        E(250, 360, 82, 58, rot=-12),
        eye(260, 342, 1.1), cheek(240, 385), Dot(180, 365, 5),
        smile(205, 388, 22, 11),
    ]
    lake = [E(470, 975, 430, 95),
            Ln("M200,960 Q260,945 320,960 M560,1000 Q620,985 680,1000 M420,935 Q470,925 520,935", sw=SWD - 2),
            lily(250, 1010, 1.0), lily(700, 950, 0.85),
            flower(880, 1060, 0.8, stem=0), grass(940, 900), grass(60, 920),
            flower(820, 880, 0.6, stem=0)]
    return page(scene + dino + lake)


def ankylosaurus():
    scene = [sun(860, 140, 58), cloud(470, 130, 0.8), cloud(170, 200, 0.55),
             ground(930)]
    dino = [
        P("M780,640 Q880,620 915,570 L948,600 Q900,680 790,700 Z"),     # tail
        E(955, 560, 48, 38),                                             # club
        Ln("M935,538 Q955,560 935,584", sw=SWD - 2),
        leg(330, 660, 80, 150), leg(660, 660, 80, 150),                  # far legs
        # shell with side spikes
        P("M230,700 L200,665 L255,672 Z"), P("M800,700 L840,668 L782,672 Z"),
        P("M360,500 L340,455 L395,488 Z"), P("M520,470 L520,420 L555,472 Z"), P("M680,500 L710,455 L655,488 Z"),
        P("M220,710 Q230,480 515,470 Q800,480 815,710 Z"),
        Ln("M222,700 Q515,750 815,700", sw=SWD),
        C(360, 600, 30, sw=SWD), C(450, 560, 32, sw=SWD), C(560, 555, 32, sw=SWD), C(660, 590, 30, sw=SWD),
        C(410, 660, 24, sw=SWD), C(515, 640, 26, sw=SWD), C(615, 660, 24, sw=SWD),
        C(300, 670, 18, sw=SWD), C(730, 670, 18, sw=SWD),
        leg(270, 690, 90, 140), leg(610, 690, 90, 140),                 # near legs
        # head (looking up at butterfly)
        P("M230,580 L250,530 L270,585 Z"),
        E(175, 630, 100, 82, rot=-12),
        E(110, 660, 52, 40, rot=-12),
        eye(180, 600, 1.2), cheek(210, 650), Dot(80, 650, 6),
        smile(120, 690, 22, 12),
    ]
    dino += [butterfly(110, 430, 1.1, rot=-20), ferns(70, 820, 0.8)]
    front = [flower(260, 1040, 0.9, stem=0), flower(560, 1060, 0.8, stem=0), flower(830, 1030, 0.85, stem=0),
             tulip(430, 960, 0.8), grass(700, 1050), grass(140, 1050)]
    return page(scene + [stage(dino, 820, 1.08, 110, 520)] + front)


def parasaurolophus():
    scene = [sun(860, 160, 58), cloud(700, 300, 0.6),
             ground(880),
             ferns(880, 880, 1.0)]
    dino = [
        P("M380,700 Q210,790 70,870 Q240,840 430,800 Z"),                 # tail
        P("M520,500 Q600,440 640,360 L700,380 Q660,480 600,560 Z"),      # neck
        E(470, 640, 150, 195, rot=-28),                                    # body
        E(470, 690, 85, 125, rot=-28, fill="none", sw=SWD),               # belly
        R(585, 520, 34, 90, rx=16, rot=-35),                              # arm
        E(430, 760, 85, 100, rot=-15),                                     # thigh
        R(420, 820, 60, 60, rx=22),
        P("M380,880 Q380,845 420,845 L520,845 Q545,880 520,880 Z"),
        toes(495, 878, 20),
        # crest (behind head)
        P("M620,290 Q520,200 420,170 Q395,180 405,205 Q510,250 600,330 Z"),
        E(665, 330, 82, 64, rot=-10),
        E(745, 350, 50, 34, rot=-5),                                       # duck bill
        open_mouth(752, 360, 20, 14),
        eye(665, 310, 1.15), cheek(700, 360), Dot(782, 338, 5),
    ]
    notes = [note(330, 190, 1.0), note(250, 110, 0.8), note(380, 80, 0.75), note(840, 420, 0.8)]
    front = [flower(170, 980, 0.85, stem=0), flower(470, 1020, 0.8, stem=0), flower(770, 990, 0.85, stem=0),
             grass(320, 1000), grass(620, 1010), tulip(140, 790, 0.9)]
    return page(scene + dino + notes + front)


def iguanodon():
    scene = [sun(150, 150, 58), cloud(780, 120, 0.8), volcano(150, 620, 0.75),
             ground(930)]
    dino = [
        P("M370,820 Q200,840 120,760 Q130,820 210,880 Q300,900 400,880 Z"),   # tail
        leg(380, 780, 95, 150), leg(530, 780, 95, 150),
        E(500, 650, 170, 215),
        E(500, 700, 105, 150, fill="none", sw=SWD),
        Ln("M430,640 L570,640 M420,700 L580,700 M430,760 L570,760", sw=SWD - 3),
        # head
        E(500, 340, 140, 115),
        E(605, 385, 70, 52),
        Dot(650, 372, 6),
        smile(612, 415, 24, 12),
        eye(470, 320, 1.15), eye(560, 318, 1.15), cheek(440, 380), cheek(560, 375),
    ]
    # fern frond held across body, leaf at mouth
    frond = [G([Ln("M0,0 L0,-330", sw=SWD + 1)] +
               [E(-26, -70 - i * 50, 26, 12, rot=-30, sw=SWD) for i in range(5)] +
               [E(26, -70 - i * 50, 26, 12, rot=30, sw=SWD) for i in range(5)],
               420, 860, 1.0, rot=28),
             # arms over the stem
             R(380, 540, 48, 120, rx=22, rot=30), C(415, 650, 28),
             P("M402,630 L388,600 L420,625 Z", sw=SWD - 2),                # thumb spike
             R(560, 540, 48, 120, rx=22, rot=-30), C(560, 650, 28),
             P("M574,630 L590,600 L556,625 Z", sw=SWD - 2)]
    front = [ferns(860, 930, 1.0), ferns(120, 930, 0.8),
             flower(300, 1040, 0.8, stem=0), flower(700, 1040, 0.8, stem=0), grass(500, 1060),
             butterfly(820, 420, 0.9, rot=10)]
    return page(scene + dino + frond + front)


def protoceratops():
    scene = [sun(850, 150, 58), cloud(200, 140, 0.85), cloud(520, 210, 0.55),
             ground(950)]
    dino = [
        P("M760,760 Q860,700 900,620 Q930,700 820,800 Z"),                 # tail peeking
        E(500, 470, 200, 150),                                              # frill
        E(500, 470, 150, 105, fill="none", sw=SWD),
        C(390, 420, 15, sw=SWD - 2), C(500, 380, 15, sw=SWD - 2), C(610, 420, 15, sw=SWD - 2),
        E(500, 540, 125, 110),                                              # face
        P("M455,600 Q500,690 545,600 Q500,630 455,600 Z"),                  # beak
        Dot(480, 610, 5), Dot(520, 610, 5),
        eye(450, 520, 1.25), eye(550, 520, 1.25), cheek(420, 580), cheek(580, 580),
        smile(500, 640, 18, 9),
    ]
    boulder = [P("M150,960 Q130,760 300,690 Q500,630 720,690 Q880,760 860,960 Z"),
               Ln("M300,800 Q330,840 310,890 M640,780 Q610,830 650,870 M470,880 L520,900", sw=SWD - 2),
               # paws on the rock
               E(380, 680, 48, 34), E(620, 680, 48, 34),
               toes(380, 668, 22), toes(620, 668, 22)]
    front = [ferns(90, 950, 0.9), ferns(920, 950, 0.95),
             flower(260, 1040, 0.8, stem=0), flower(520, 1060, 0.8, stem=0), flower(760, 1040, 0.8, stem=0),
             butterfly(220, 420, 0.95, rot=-15), grass(400, 1060), grass(650, 1060)]
    return page(scene + dino + boulder + front)


def pachycephalosaurus():
    scene = [sun(150, 140, 58), cloud(450, 130, 0.75), cloud(780, 100, 0.55),
             ground(880)]
    dino = [
        P("M300,560 Q180,520 60,470 Q170,560 320,620 Z"),                  # tail
        # far leg
        R(360, 650, 64, 140, rx=28, rot=25), P("M410,790 Q420,765 455,768 L520,775 Q530,800 505,800 Z"),
        E(420, 580, 175, 125, rot=-12),                                     # body
        E(440, 615, 105, 70, rot=-12, fill="none", sw=SWD),
        # near leg (stepping forward)
        E(470, 680, 70, 85, rot=-20),
        R(470, 720, 58, 130, rx=26, rot=-18),
        P("M490,870 Q495,840 530,842 L610,850 Q625,875 600,878 Z"), toes(585, 876, 18),
        R(565, 560, 32, 80, rx=15, rot=-45),                                # arm
        P("M545,500 Q600,460 640,450 L660,520 Q610,540 575,560 Z"),        # neck
        # head: dome + face
        E(670, 470, 92, 74, rot=12),
        P("M600,440 Q610,330 700,330 Q780,340 765,450 Q690,420 600,440 Z"),  # dome
        C(605, 452, 12, sw=SWD - 2), C(615, 410, 12, sw=SWD - 2), C(640, 375, 12, sw=SWD - 2),
        E(740, 500, 46, 34, rot=10),
        eye(690, 470, 1.1), cheek(700, 510), Dot(775, 492, 5),
        smile(735, 525, 18, 10),
    ]
    ball = [C(855, 400, 100),
            P("M855,300 Q800,400 855,500 Q910,400 855,300 Z", sw=SWD),
            Ln("M755,400 Q855,430 955,400", sw=SWD),
            star(770, 300, 26, rot=15)]
    front = [Ln("M770,440 L740,445 M775,470 L745,485", sw=SWD - 2),
             ferns(120, 880, 0.9), ferns(900, 880, 0.9),
             flower(260, 990, 0.85, stem=0), flower(540, 1020, 0.8, stem=0), flower(800, 990, 0.85, stem=0),
             grass(400, 1000), grass(680, 1000)]
    return page(scene + dino + ball + front)


def styracosaurus():
    scene = [sun(860, 140, 58), cloud(150, 130, 0.8), volcano(840, 610, 0.65),
             ground(930)]
    spikes = []
    for a in (-160, -132, -106, -74, -48, -20):
        r = math.radians(a)
        cx, cy = 500, 400
        tip = (cx + math.cos(r) * 330, cy + math.sin(r) * 300)
        l = (cx + math.cos(r - 0.12) * 200, cy + math.sin(r - 0.12) * 160)
        rr = (cx + math.cos(r + 0.12) * 200, cy + math.sin(r + 0.12) * 160)
        spikes.append(P(f"M{l[0]:.0f},{l[1]:.0f} L{tip[0]:.0f},{tip[1]:.0f} L{rr[0]:.0f},{rr[1]:.0f} Z"))
    dino = spikes + [
        P("M330,820 Q170,860 100,800 Q120,880 230,910 L360,900 Z"),        # tail
        E(500, 390, 225, 165),                                              # frill
        E(500, 390, 170, 115, fill="none", sw=SWD),
        E(500, 720, 190, 200),                                              # body
        E(500, 770, 118, 140, fill="none", sw=SWD),
        E(395, 900, 72, 42), toes(395, 880, 24),                            # feet
        E(605, 900, 72, 42), toes(605, 880, 24),
        R(310, 640, 52, 140, rx=24, rot=20), C(300, 780, 30),              # resting arm
        R(650, 500, 52, 140, rx=24, rot=35), C(718, 488, 34),              # waving arm
        Ln("M700,455 L690,430 M720,452 L722,425 M740,460 L752,436", sw=SWD - 2),
        E(500, 440, 140, 118),                                              # face
        P("M476,380 Q490,300 500,250 Q512,300 524,380 Z"),                  # nose horn
        E(500, 505, 90, 58),                                                # snout
        Dot(470, 495, 6), Dot(530, 495, 6),
        smile(500, 525, 26, 14),
        eye(430, 420, 1.2), eye(570, 420, 1.2), cheek(400, 475), cheek(600, 475),
    ]
    front = [ferns(100, 930, 0.85), ferns(910, 930, 0.85),
             flower(250, 1030, 0.8, stem=0), flower(750, 1030, 0.8, stem=0), grass(500, 1060),
             butterfly(820, 470, 0.85, rot=15)]
    return page(scene + dino + front)


ITEMS = [
    ("Triceratops Picks Flowers", triceratops, "Triceratops had three horns on its face."),
    ("Stegosaurus Takes a Walk", stegosaurus, "Stegosaurus had big plates along its back."),
    ("Brachiosaurus Reaches the Treetops", brachiosaurus, "Brachiosaurus was as tall as a building."),
    ("Diplodocus by the Lake", diplodocus, "Diplodocus had a very long, whip-like tail."),
    ("Ankylosaurus and the Butterfly", ankylosaurus, "Ankylosaurus had a bony club on its tail."),
    ("Parasaurolophus Toots a Tune", parasaurolophus, "Its long head crest may have made loud calls."),
    ("Iguanodon Munches Ferns", iguanodon, "Iguanodon had a spiky thumb on each hand."),
    ("Protoceratops Plays Peekaboo", protoceratops, "Protoceratops was about the size of a sheep."),
    ("Pachycephalosaurus Bumps a Ball", pachycephalosaurus, "It had a thick, dome-shaped skull."),
    ("Styracosaurus Says Hello", styracosaurus, "Styracosaurus had long spikes on its frill."),
]

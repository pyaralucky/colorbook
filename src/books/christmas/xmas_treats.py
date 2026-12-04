"""Treats and Decorations (10) - Christmas book."""
import math
from lib import *
from xmas_common import *


# ================================================================ helpers

def face(x, y, s=1.0, closed=False):
    eyes = (closed_eye(x - 28*s, y, s) + closed_eye(x + 28*s, y, s)) if closed else \
        (eye(x - 28*s, y, 0.8*s) + eye(x + 28*s, y, 0.8*s))
    return eyes + cheek(x - 50*s, y + 26*s, 0.8*s) + cheek(x + 50*s, y + 26*s, 0.8*s) + \
        smile(x, y + 26*s, 16*s, sw=SWD - 1)


def merged(shapes):
    """Several thick round strokes that read as ONE outlined shape (no seams).
    shapes: list of (path d, width)."""
    blk = "".join(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>' for d, w in shapes)
    wht = "".join(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>' for d, w in shapes)
    return blk + wht


def holly(x, y, s=1.0, rot=0):
    lf = "M0,0 Q20,-18 40,-12 Q46,-30 66,-26 Q70,-44 92,-40 Q84,-20 96,-6 Q76,0 70,18 Q50,12 40,28 Q22,14 0,0 Z"
    return G([P(lf, sw=SWD), Ln("M6,0 Q50,-8 88,-30", sw=SWD - 3),
              G([P(lf, sw=SWD), Ln("M6,0 Q50,-8 88,-30", sw=SWD - 3)], 0, 0, 1, flip=True),
              C(-10, -14, 15, sw=SWD), C(12, -16, 15, sw=SWD), C(0, 4, 15, sw=SWD)], x, y, s, rot=rot)


def tier(cx, top, bot, w, n=6):
    """Fir-tree tier with a scalloped bottom edge."""
    d = f"M{cx},{top} L{cx + w},{bot}"
    step = 2 * w / n
    for i in range(n):
        x0 = cx + w - i * step
        x1 = x0 - step
        d += f" Q{(x0 + x1) / 2},{bot + 34} {x1},{bot}"
    return P(d + " Z")


def bauble_big(x, y, r=60, pattern="stripes", happy=False):
    """Patterned bauble, centre (x, y)."""
    p = [R(x - r*0.28, y - r - 22, r*0.56, 26, rx=6, sw=SWD), C(x, y - r - 30, 10, sw=SWD - 2), C(x, y, r)]
    if pattern == "stripes":
        p += [Ln(f"M{x - r*0.95},{y - r*0.3} Q{x},{y - r*0.05} {x + r*0.95},{y - r*0.3}", sw=SWD - 2),
              Ln(f"M{x - r*0.95},{y + r*0.3} Q{x},{y + r*0.55} {x + r*0.95},{y + r*0.3}", sw=SWD - 2)]
    elif pattern == "zigzag":
        pts = " ".join(f"L{x - r*0.95 + i * r*0.19:.1f},{y + (-r*0.12 if i % 2 else r*0.12):.1f}" for i in range(11))
        p.append(Ln(f"M{x - r*0.95},{y} " + pts, sw=SWD - 2))
    elif pattern == "dots":
        for dx, dy in ((-0.45, -0.35), (0.4, -0.4), (0, 0.05), (-0.5, 0.4), (0.45, 0.4)):
            p.append(C(x + dx*r, y + dy*r, r*0.14, sw=SWD - 2))
    elif pattern == "star":
        p.append(star(x, y, r*0.55, sw=SWD - 1))
    elif pattern == "heart":
        p.append(heart(x, y - r*0.05, r/52, sw=SWD - 1))
    elif pattern == "snowflake":
        p.append(snowflake(x, y, r*0.6, sw=SWD - 2))
    elif pattern == "bands":
        p += [Ln(f"M{x - r},{y - r*0.18} L{x + r},{y - r*0.18}", sw=SWD - 2),
              Ln(f"M{x - r},{y + r*0.18} L{x + r},{y + r*0.18}", sw=SWD - 2)]
        p += [C(x + dx*r, y, r*0.08, sw=SWD - 3) for dx in (-0.6, -0.2, 0.2, 0.6)]
    if happy:
        p.append(face(x, y - r*0.05, r/80))
    return "".join(p)


def lollipop(x, y, r=55, stick=140, rot=0):
    sw_ = "".join(f"{'M' if i == 0 else 'L'}{r*0.08*i*math.cos(i*0.6):.1f},{r*0.08*i*math.sin(i*0.6):.1f} "
                  for i in range(12))
    return G([R(-9, 0, 18, stick, rx=8, sw=SWD), C(0, 0, r), Ln(sw_, sw=SWD - 2)], x, y, 1, rot=rot)


def wrapped_sweet(x, y, s=1.0, rot=0):
    return G([P("M-40,0 L-80,-30 L-80,30 Z", sw=SWD), P("M40,0 L80,-30 L80,30 Z", sw=SWD),
              E(0, 0, 46, 34), Ln("M-20,-24 L-10,24 M8,-26 L18,24", sw=SWD - 3)], x, y, s, rot=rot)


def cane(x, y, s=1.0, rot=0, flip=False):
    return G(candy_cane(0, 0, 1.0), x, y, s, rot=rot, flip=flip)


def fairy_lights(y, x0=40, x1=960, n=7, sag=50):
    out = []
    step = (x1 - x0) / n
    d = f"M{x0},{y}"
    for i in range(n):
        a, b = x0 + i*step, x0 + (i + 1)*step
        d += f" Q{(a + b)/2},{y + sag} {b},{y}"
    out.append(Ln(d, sw=SWD))
    for i in range(n):
        cx = x0 + (i + 0.5)*step
        cy = y + sag/2 + 6
        out.append(R(cx - 9, cy, 18, 14, rx=3, sw=SWD - 3) +
                   P(f"M{cx},{cy + 54} Q{cx - 20},{cy + 30} {cx - 10},{cy + 14} L{cx + 10},{cy + 14} "
                     f"Q{cx + 20},{cy + 30} {cx},{cy + 54} Z", sw=SWD - 2))
    return "".join(out)


def window(x, y, w, h, curtains=True, night=False):
    p = [R(x, y, w, h, rx=10), Ln(f"M{x + w/2},{y} L{x + w/2},{y + h} M{x},{y + h/2} L{x + w},{y + h/2}", sw=SWD)]
    if night:
        p += [C(x + w*0.28, y + h*0.25, 20, sw=SWD - 2), star(x + w*0.75, y + h*0.2, 14, sw=SWD - 3),
              snowflake(x + w*0.25, y + h*0.75, 18, sw=SWD - 3), snowflake(x + w*0.75, y + h*0.72, 16, sw=SWD - 3)]
    else:
        p += [snowflake(x + w*0.25, y + h*0.25, 20, sw=SWD - 3), snowflake(x + w*0.75, y + h*0.28, 16, sw=SWD - 3),
              snowflake(x + w*0.28, y + h*0.75, 16, sw=SWD - 3), snowflake(x + w*0.72, y + h*0.74, 20, sw=SWD - 3)]
    p.append(R(x - 20, y + h, w + 40, 24, rx=8))
    if curtains:
        p += [P(f"M{x - 30},{y - 20} L{x + w*0.3},{y - 20} Q{x + w*0.18},{y + h*0.5} {x + w*0.05},{y + h + 10} "
                f"L{x - 30},{y + h + 10} Z"),
              P(f"M{x + w + 30},{y - 20} L{x + w*0.7},{y - 20} Q{x + w*0.82},{y + h*0.5} {x + w*0.95},{y + h + 10} "
                f"L{x + w + 30},{y + h + 10} Z"),
              R(x - 45, y - 32, w + 90, 20, rx=10)]
    return "".join(p)


# ================================================================ pages

def christmas_tree():
    cx = 500
    items = [
        window(70, 160, 200, 240, curtains=False),
        Ln("M30,1000 L970,1000", sw=SW),
        E(500, 1010, 400, 50),
        R(460, 900, 80, 100, rx=8),
        tier(cx, 600, 920, 340, 7),
        tier(cx, 460, 740, 270, 6),
        tier(cx, 330, 560, 200, 5),
        Ln("M300,650 Q500,720 690,640", sw=SWD), Ln("M230,830 Q480,910 780,820", sw=SWD),
        Ln("M360,500 Q500,550 640,490", sw=SWD),
    ]
    for (bx, by, r, pat) in ((410, 450, 26, "stripes"), (580, 510, 26, "dots"), (350, 640, 28, "dots"),
                              (520, 690, 30, "stripes"), (660, 670, 26, "star"), (270, 820, 30, "stripes"),
                              (430, 860, 30, "heart"), (610, 870, 30, "dots"), (740, 810, 28, "stripes"),
                              (470, 590, 24, "star")):
        items.append(bauble_big(bx, by, r, pat))
    items += [star(cx, 300, 62, sw=SW), face(cx, 300, 0.45),
              present(120, 1000, 170, 120), present(320, 1000, 110, 80),
              present(620, 1000, 140, 100), present(780, 1000, 120, 150)]
    return page(items)


def gingerbread_man():
    items = [
        window(610, 120, 260, 230, curtains=True),
        R(30, 910, 940, 44, rx=10),
        R(60, 954, 270, 150, rx=10), R(365, 954, 270, 150, rx=10), R(670, 954, 270, 150, rx=10),
        C(300, 1030, 10, sw=SWD - 2), C(400, 1030, 10, sw=SWD - 2), C(910, 1030, 10, sw=SWD - 2),
        # rolling pin
        R(70, 870, 190, 40, rx=20), R(30, 880, 46, 20, rx=10), R(254, 880, 46, 20, rx=10),
    ]
    gx = 450
    items.append(merged([
        (f"M{gx},300 L{gx + 0.1},300", 250),
        (f"M{gx},420 L{gx},640", 230),
        (f"M{gx - 100},470 L{gx - 230},370", 100),
        (f"M{gx + 100},480 L{gx + 240},540", 100),
        (f"M{gx - 60},650 L{gx - 110},850", 120),
        (f"M{gx + 60},650 L{gx + 110},850", 120),
    ]))
    # icing squiggles at wrists, ankles and head
    items += [
        Ln(f"M{gx - 255},405 Q{gx - 240},380 {gx - 222},392 Q{gx - 206},370 {gx - 190},350", sw=SWD - 1),
        Ln(f"M{gx + 222},500 Q{gx + 236},522 {gx + 250},515 Q{gx + 262},535 {gx + 268},570", sw=SWD - 1),
        Ln(f"M{gx - 165},830 Q{gx - 140},850 {gx - 115},830 Q{gx - 90},850 {gx - 62},832", sw=SWD - 1),
        Ln(f"M{gx + 62},832 Q{gx + 90},850 {gx + 115},830 Q{gx + 140},850 {gx + 165},830", sw=SWD - 1),
        Ln(f"M{gx - 95},215 Q{gx - 70},195 {gx - 45},215 Q{gx - 20},195 {gx},215 Q{gx + 20},195 {gx + 45},215 "
           f"Q{gx + 70},195 {gx + 95},215", sw=SWD - 1),
        C(gx, 500, 20, sw=SWD), C(gx, 560, 20, sw=SWD), C(gx, 620, 20, sw=SWD),
        P(f"M{gx},430 L{gx - 50},405 L{gx - 50},455 Z", sw=SWD - 1),
        P(f"M{gx},430 L{gx + 50},405 L{gx + 50},455 Z", sw=SWD - 1), C(gx, 430, 12, sw=SWD - 2),
        eye(gx - 42, 290, 1.1), eye(gx + 42, 290, 1.1), cheek(gx - 72, 330, 1.1), cheek(gx + 72, 330, 1.1),
        open_mouth(gx, 335, 34, 22),
    ]
    # plate of cookies
    items += [E(800, 895, 150, 26), E(800, 885, 120, 16, sw=SWD - 2)]
    items += [G([C(0, 0, 50), C(-18, -10, 7, sw=SWD - 3), C(16, 6, 7, sw=SWD - 3), C(-4, 22, 7, sw=SWD - 3)], 740, 845),
              G(star(0, 0, 58, sw=SW), 830, 830), heart(830, 832, 0.5, sw=SWD - 2),
              G([C(0, 0, 46), Ln("M-25,-5 Q0,10 25,-5", sw=SWD - 3)], 800, 770)]
    return page(items)


def candy_house():
    items = [
        cloud(170, 170, 0.8), C(830, 170, 55), snowflake(420, 120, 26), snowflake(600, 200, 22),
        snowflake(90, 360, 20), snowflake(920, 360, 24),
        # snowy ground
        P("M20,960 Q250,900 500,935 Q750,960 980,915 L980,1110 L20,1110 Z"),
        R(620, 270, 74, 170, rx=6),
        P(scallop(657, 270, 52, 22, 6, 0.3, 180, 360, close=False) + " Z"),
        R(250, 520, 500, 420, rx=10),
        P("M180,540 L500,240 L820,540 Q500,560 180,540 Z"),
        Ln("M225,505 Q260,535 285,500 Q315,530 340,470 Q370,495 395,435 Q425,455 450,395 Q480,405 500,345 "
           "Q520,405 550,395 Q575,455 605,435 Q630,495 660,470 Q685,530 715,500 Q740,535 775,505", sw=SWD),
        *[C(x_, y_, 16, sw=SWD - 2) for x_, y_ in ((330, 505), (420, 430), (500, 400), (580, 430), (670, 505))],
        *[P(f"M{x_ - 22},{y_} Q{x_},{y_ - 50} {x_ + 22},{y_} Z", sw=SWD - 1) for x_, y_ in
          ((380, 520), (500, 480), (620, 520))],
        # windows with icing sills
        R(290, 600, 120, 110, rx=8), Ln("M350,600 L350,710 M290,655 L410,655", sw=SWD),
        R(590, 600, 120, 110, rx=8), Ln("M650,600 L650,710 M590,655 L710,655", sw=SWD),
        Ln("M280,728 Q300,745 320,728 Q340,745 360,728 Q380,745 400,728 Q410,740 420,728", sw=SWD - 1),
        Ln("M580,728 Q600,745 620,728 Q640,745 660,728 Q680,745 700,728 Q710,740 720,728", sw=SWD - 1),
        # door with candy-cane frame
        P("M440,940 L440,800 Q500,730 560,800 L560,940 Z"), C(540, 870, 9, sw=SWD - 2),
        cane(410, 945, 0.9, flip=True), cane(590, 945, 0.9),
        # wall decorations
        *[heart(x_, 820, 0.55, sw=SWD - 2) for x_ in (320, 680)],
        Ln("M260,780 L420,780 M580,780 L740,780", sw=SWD - 3),
        # path + lollipops
        P("M450,940 L550,940 L620,1100 L380,1100 Z"),
        Ln("M430,990 L570,990 M410,1045 L590,1045", sw=SWD - 3),
        lollipop(130, 850, 58, 160), lollipop(870, 840, 58, 170), lollipop(220, 900, 40, 110),
        lollipop(790, 905, 40, 110),
    ]
    return page(items)


def stocking(x, y, pat, s=1.0):
    sock = "M-50,50 L-50,230 Q-50,300 20,300 L100,300 Q150,300 150,250 Q150,205 100,205 L50,205 L50,50 Z"
    p = [P(sock)]
    if pat == "stripes":
        p += [Ln("M-50,110 L50,110 M-50,160 L50,160 M-50,220 Q20,230 60,205", sw=SWD - 2)]
    elif pat == "hearts":
        p += [heart(0, 120, 0.5, sw=SWD - 2), heart(-5, 200, 0.45, sw=SWD - 2), heart(80, 260, 0.45, sw=SWD - 2)]
    else:
        p += [star(0, 120, 24, sw=SWD - 2), star(-10, 200, 20, sw=SWD - 2), star(85, 255, 20, sw=SWD - 2)]
    p += [R(-65, 0, 130, 56, rx=18), Ln("M0,-40 L0,0", sw=SWD), C(0, -44, 10, sw=SWD - 2)]
    return G(p, x, y, s)


def stockings_by_the_fireplace():
    items = [
        # picture frame + garland on the wall
        R(380, 120, 240, 170, rx=10), R(400, 140, 200, 130, rx=6, sw=SWD),
        P("M500,160 L560,245 L440,245 Z", sw=SWD - 1), R(490, 245, 20, 18, rx=3, sw=SWD - 3),
        Ln("M90,330 Q250,400 500,350 Q750,400 910,330", sw=SWD),
        bauble(250, 395, 22), bauble(500, 380, 22), bauble(750, 395, 22),
        # fireplace
        R(150, 470, 700, 520, rx=8),
        P("M300,990 L300,760 Q500,620 700,760 L700,990 Z"),
        Ln("M150,560 L300,560 M700,560 L850,560 M150,650 L300,650 M700,650 L850,650 M150,750 L300,750 "
           "M700,750 L850,750 M150,860 L300,860 M700,860 L850,860", sw=SWD - 3),
        Ln("M225,470 L225,560 M200,560 L200,650 M240,650 L240,750 M210,750 L210,860 M230,860 L230,990 "
           "M775,470 L775,560 M800,560 L800,650 M760,650 L760,750 M790,750 L790,860 M770,860 L770,990", sw=SWD - 3),
        # logs and flames
        R(380, 920, 240, 50, rx=25), R(410, 880, 180, 46, rx=23),
        P("M430,885 Q400,820 450,770 Q450,820 480,830 Q470,760 510,720 Q520,800 545,810 Q560,770 580,760 "
          "Q600,830 570,885 Z"),
        P("M470,885 Q460,850 490,820 Q500,850 515,855 Q520,830 540,820 Q550,860 530,885 Z", sw=SWD - 1),
        R(100, 980, 800, 40, rx=8),
        # mantel + candles
        R(110, 430, 780, 50, rx=10),
        R(150, 330, 40, 100, rx=6), P("M170,330 Q150,300 170,270 Q190,300 170,330 Z", sw=SWD - 1),
        R(810, 330, 40, 100, rx=6), P("M830,330 Q810,300 830,270 Q850,300 830,330 Z", sw=SWD - 1),
        holly(320, 440, 0.6), holly(680, 440, 0.6),
        stocking(260, 520, "stripes", 0.95), stocking(470, 520, "hearts", 0.95), stocking(680, 520, "stars", 0.95),
    ]
    return page(items)


def wreath_with_a_big_bow():
    cx, cy = 500, 470
    outer = scallop(cx, cy, 260, 260, 18, 0.12)
    inner = scallop(cx, cy, 130, 130, 12, -0.1)
    items = [
        # house wall, door, step
        Ln("M30,180 L970,180", sw=SWD - 2),
        Ln("M30,320 L200,320 M800,320 L970,320 M30,460 L200,460 M800,460 L970,460 M30,600 L200,600 "
           "M800,600 L970,600 M30,740 L200,740 M800,740 L970,740 M30,880 L200,880 M800,880 L970,880", sw=SWD - 4),
        R(200, 120, 600, 900, rx=12), R(230, 150, 540, 870, rx=8),
        R(270, 770, 200, 210, rx=10, sw=SWD), R(530, 770, 200, 210, rx=10, sw=SWD),
        C(720, 740, 22), R(160, 1020, 680, 60, rx=10),
        # bushes
        P(scallop(110, 1000, 90, 70, 8, 0.2, 180, 360, close=False) + " Z"),
        P(scallop(890, 1000, 90, 70, 8, 0.2, 180, 360, close=False) + " Z"),
        # hook ribbon
        Ln(f"M{cx},150 L{cx},{cy - 250}", sw=SWD), C(cx, 150, 12, sw=SWD - 2),
        f'<path d="{outer} {inner}" fill="#fff" fill-rule="evenodd" stroke="#000" stroke-width="{SW}" '
        f'stroke-linejoin="round"/>',
    ]
    for i in range(12):
        a = math.radians(i * 30 + 15)
        r_ = 195
        items.append(G([P("M0,0 Q30,-22 62,0 Q30,22 0,0 Z", sw=SWD - 1), Ln("M6,0 L56,0", sw=SWD - 4)],
                       cx + r_*math.cos(a), cy + r_*math.sin(a), 1, rot=i * 30 + 105))
    for i, a in enumerate((200, 250, 300, 340, 30)):
        aa = math.radians(a)
        items.append(bauble_big(cx + 195*math.cos(aa), cy + 195*math.sin(aa) + 10, 30,
                                ["stripes", "dots", "star", "stripes", "dots"][i]))
    items += [holly(cx - 150, cy - 160, 0.8, rot=-30), holly(cx + 150, cy - 160, 0.8, rot=30)]
    # big bow
    by = cy + 240
    items += [
        P(f"M{cx - 30},{by + 30} L{cx - 110},{by + 210} L{cx - 60},{by + 190} L{cx - 40},{by + 240} L{cx},{by + 50} Z"),
        P(f"M{cx + 30},{by + 30} L{cx + 110},{by + 210} L{cx + 60},{by + 190} L{cx + 40},{by + 240} L{cx},{by + 50} Z"),
        P(f"M{cx},{by} Q{cx - 150},{by - 110} {cx - 160},{by - 10} Q{cx - 150},{by + 70} {cx},{by} Z"),
        P(f"M{cx},{by} Q{cx + 150},{by - 110} {cx + 160},{by - 10} Q{cx + 150},{by + 70} {cx},{by} Z"),
        Ln(f"M{cx - 30},{by - 15} Q{cx - 90},{by - 50} {cx - 120},{by - 15}", sw=SWD - 3),
        Ln(f"M{cx + 30},{by - 15} Q{cx + 90},{by - 50} {cx + 120},{by - 15}", sw=SWD - 3),
        R(cx - 34, by - 34, 68, 68, rx=18),
    ]
    return page(items)


def bell(x, y, s=1.0, rot=0, happy=True):
    p = [C(0, 150, 34),
         P("M0,-210 Q-115,-200 -125,0 Q-130,60 -175,95 L175,95 Q130,60 125,0 Q115,-200 0,-210 Z"),
         R(-185, 85, 370, 44, rx=22),
         Ln("M-118,-20 Q0,10 118,-20", sw=SWD - 2), Ln("M-125,30 Q0,62 125,30", sw=SWD - 2),
         *[C(x_, 7, 9, sw=SWD - 3) for x_ in (-70, 0, 70)],
         R(-20, -240, 40, 36, rx=10)]
    if happy:
        p.append(face(0, -100, 1.1))
    return G(p, x, y, s, rot=rot)


def jingle_bells_ring_out():
    items = [
        # garland with fairy lights across the top
        fairy_lights(110, 40, 960, 6, 60),
        # ribbons from the garland
        Ln("M500,150 Q420,240 330,350", sw=SWD + 2), Ln("M500,150 Q580,240 670,370", sw=SWD + 2),
        bell(300, 580, 1.05, rot=12), bell(700, 600, 1.05, rot=-12),
        # bow + holly where the ribbons meet
        P("M500,300 Q380,200 360,290 Q380,370 500,300 Z"), P("M500,300 Q620,200 640,290 Q620,370 500,300 Z"),
        P("M485,320 L430,450 L470,435 L480,480 L500,330 Z"), P("M515,320 L570,450 L530,435 L520,480 L500,330 Z"),
        R(470, 270, 60, 60, rx=16),
        holly(500, 370, 0.9),
        # ringing lines + sparkles + music notes
        Ln("M110,560 Q85,600 110,640 M75,540 Q40,600 75,660", sw=SWD),
        Ln("M890,580 Q915,620 890,660 M925,560 Q960,620 925,680", sw=SWD),
        sparkle(140, 330, 28), sparkle(860, 330, 28), sparkle(200, 900, 30), sparkle(800, 920, 26),
        G([E(0, 0, 22, 16, rot=-20), Ln("M20,-4 L20,-80 Q42,-70 50,-48", sw=SWD)], 150, 820),
        G([E(0, 0, 22, 16, rot=-20), Ln("M20,-4 L20,-80 Q42,-70 50,-48", sw=SWD)], 860, 830),
        holly(500, 960, 1.0), star(380, 990, 28), star(620, 990, 28),
    ]
    return page(items)


def cookies_and_milk_for_santa():
    items = [
        window(330, 90, 340, 300, curtains=True, night=True),
        # table with scalloped cloth
        R(60, 700, 880, 30, rx=8),
        P("M60,730 L940,730 L940,820 " + "".join(f"Q{940 - 55 - i*110},{870} {940 - 110*(i + 1)},820 " for i in range(8)) + "Z"),
        R(110, 820, 40, 280, rx=8), R(850, 820, 40, 280, rx=8),
        Ln("M30,1100 L970,1100", sw=SW),
        present(250, 1100, 190, 140), present(500, 1100, 140, 110), present(680, 1100, 120, 160),
        # plate with cookies
        E(420, 690, 230, 34), E(420, 680, 190, 22, sw=SWD - 2),
        G([C(0, 0, 70), *[C(dx, dy, 9, sw=SWD - 3) for dx, dy in ((-30, -25), (25, -30), (-20, 25), (30, 18), (0, -2))]],
          280, 620),
        star(430, 600, 85, sw=SW), face(430, 605, 0.6),
        G([P("M0,-90 L70,20 L25,20 L25,50 L-25,50 L-25,20 L-70,20 Z"),
           Ln("M-40,-20 Q0,-5 40,-20 M-55,10 Q0,25 55,10", sw=SWD - 3)], 560, 620),
        heart(360, 680, 0.9),
        # glass of milk with straw
        Ln("M760,420 L800,330 L850,330", sw=SW),
        P("M690,700 L670,430 L830,430 L810,700 Z"),
        Ln("M675,500 Q750,520 825,500", sw=SWD - 2),
        # carrot for the reindeer
        G([P("M0,0 Q10,-30 40,-30 L200,-10 L40,20 Q10,20 0,0 Z"),
           Ln("M60,-25 L70,-5 M100,-20 L108,0 M140,-15 L146,0", sw=SWD - 3),
           P("M0,0 Q-50,-40 -60,-20 Q-40,0 0,0 Z", sw=SWD - 1), P("M0,0 Q-50,30 -70,10 Q-40,-5 0,0 Z", sw=SWD - 1)],
          150, 662, 0.75, rot=-4),
        # little card with a heart
        P("M840,700 L870,560 L960,580 L930,700 Z", sw=SWD), heart(900, 635, 0.55, sw=SWD - 2),
    ]
    return page(items)


def hot_cocoa_with_marshmallows():
    items = [
        fairy_lights(90, 40, 960, 6, 50),
        snowflake(120, 300, 30), snowflake(880, 280, 34), snowflake(190, 500, 22), snowflake(830, 520, 24),
        # table + saucer
        R(40, 960, 920, 40, rx=10),
        E(480, 945, 330, 36), E(480, 935, 260, 22, sw=SWD - 2),
        # mug handle, body
        P("M720,560 Q860,560 860,700 Q860,840 700,840 L700,790 Q805,790 805,700 Q805,610 720,610 Z"),
        P("M220,430 L740,430 L720,880 Q720,930 660,930 L300,930 Q240,930 240,880 Z"),
        Ln("M232,560 L734,560", sw=SWD - 2), Ln("M240,820 L722,820", sw=SWD - 2),
        *[heart(x_, 595, 0.5, sw=SWD - 2) for x_ in (320, 480, 640)],
        face(480, 690, 1.6),
        # cocoa top + marshmallows
        E(480, 432, 260, 36),
        R(300, 360, 100, 80, rx=24), R(420, 330, 110, 90, rx=24), R(550, 370, 100, 76, rx=24),
        R(360, 395, 90, 60, rx=22),
        # candy cane in the mug
        cane(610, 420, 1.0, rot=10),
        # steam swirls
        Ln("M360,300 Q320,250 360,200 Q400,150 360,100", sw=SWD + 1),
        Ln("M480,290 Q440,230 480,180 Q520,130 480,80", sw=SWD + 1),
        # cookies on the table
        G([C(0, 0, 50), *[C(dx, dy, 7, sw=SWD - 3) for dx, dy in ((-18, -15), (16, -12), (0, 18))]], 120, 900),
        G([C(0, 0, 42), *[C(dx, dy, 7, sw=SWD - 3) for dx, dy in ((-14, -10), (14, 10))]], 880, 910),
    ]
    return page(items)


def lollipops_and_candy_canes():
    items = [
        # candy-shop awning + shelf
        R(40, 60, 920, 40, rx=8),
        *[P(f"M{40 + i*115},100 L{155 + i*115},100 L{155 + i*115},170 Q{97 + i*115},215 {40 + i*115},170 Z")
          for i in range(8)],
        R(40, 990, 920, 36, rx=8), R(70, 1026, 40, 70, rx=6), R(890, 1026, 40, 70, rx=6),
        # big lollipops behind the jar
        lollipop(190, 420, 110, 560, rot=-12), lollipop(810, 420, 110, 560, rot=12),
        # jar
        R(350, 360, 300, 50, rx=14),
        R(330, 310, 340, 60, rx=20), C(500, 290, 26),
        P("M350,410 Q290,430 290,520 L290,900 Q290,990 380,990 L620,990 Q710,990 710,900 L710,520 "
          "Q710,430 650,410 Z"),
        # sweets inside the jar
        cane(380, 960, 0.9, rot=-10), cane(600, 950, 0.85, rot=12, flip=True),
        lollipop(500, 560, 60, 380), wrapped_sweet(390, 720, 0.9, rot=-15), wrapped_sweet(610, 760, 0.9, rot=20),
        wrapped_sweet(500, 880, 0.85, rot=5),
        G([C(0, 0, 38), Ln("M-27,-27 L27,27 M-27,27 L27,-27", sw=SWD - 3)], 380, 860),
        Ln("M320,500 Q312,600 320,700", sw=SWD - 2),
        # sweets on the shelf
        wrapped_sweet(130, 950, 0.7, rot=10), wrapped_sweet(870, 950, 0.7, rot=-10),
    ]
    return page(items)


def baubles_for_the_tree():
    items = [
        snowflake(110, 320, 26), snowflake(880, 330, 22), sparkle(500, 200, 26), sparkle(160, 1000, 30),
        sparkle(860, 1010, 26), snowflake(500, 1040, 28),
        # pine branch across the top
        Ln("M20,150 Q500,90 980,160", sw=SW + 4),
    ]
    for i in range(24):
        x_ = 40 + i * 40
        y_ = 150 - 60 * math.sin(math.pi * (x_ - 20) / 960) + 4
        items.append(Ln(f"M{x_},{y_} L{x_ - 22},{y_ + 40} M{x_},{y_} L{x_ + 18},{y_ - 38}", sw=SWD - 2))
    data = [(130, 330, 72, "stripes"), (300, 520, 86, "snowflake"), (480, 360, 76, "dots"),
            (650, 560, 92, "zigzag"), (840, 360, 72, "heart"), (180, 760, 80, "star"),
            (470, 800, 96, "bands"), (790, 820, 80, "dots")]
    for bx, by, r, pat in data:
        y_top = 150 - 60 * math.sin(math.pi * (bx - 20) / 960) + 10
        items.append(Ln(f"M{bx},{y_top} L{bx},{by - r - 30}", sw=SWD - 2))
    for k, (bx, by, r, pat) in enumerate(data):
        items.append(bauble_big(bx, by, r, pat, happy=(k == 6)))
    items += [holly(500, 150, 0.9)]
    return page(items)


ITEMS = [
    ("Christmas Tree With Ornaments", christmas_tree, "Let your light shine bright!"),
    ("Gingerbread Man Waves Hello", gingerbread_man, "Run, run, as fast as you can!"),
    ("Candy House in the Snow", candy_house, "Sweet dreams in a sweet house."),
    ("Stockings by the Fireplace", stockings_by_the_fireplace, "What will Santa bring?"),
    ("Wreath With a Big Bow", wreath_with_a_big_bow, "Welcome, friends!"),
    ("Jingle Bells Ring Out", jingle_bells_ring_out, "Jingle all the way!"),
    ("Cookies and Milk for Santa", cookies_and_milk_for_santa, "Don't forget a carrot for the reindeer!"),
    ("Hot Cocoa With Marshmallows", hot_cocoa_with_marshmallows, "Warm hands, warm heart."),
    ("Lollipops and Candy Canes", lollipops_and_candy_canes, "Life is sweet!"),
    ("Baubles for the Tree", baubles_for_the_tree, "Every bauble is special, just like you!"),
]

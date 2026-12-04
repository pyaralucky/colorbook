"""Fairies and Princesses (10) - built from mag_common.girl() + wings()/crown()."""
import math
from lib import *
from mag_common import *


# ------------------------------------------------------------ local helpers

def fairy(x, y, s=1.0, ws=0.9, **kw):
    """Standing fairy: wings correctly placed at the shoulders, then girl()."""
    return wings(x, y - 215 * s, s * ws) + girl(x, y, s, **kw)


def heart_dots(pts, s=0.7):
    return "".join(heart(x, y, s) for x, y in pts)


def sit_girl(x, y, s=1.0, hair="bob", eyes="open", arms="down", extra_head="", skirt_deco="", flip=False):
    """Girl sitting: skirt bottom rests on y=0, legs dangle below. Head centre (0,-330)."""
    hy = -330
    p = [tube("M-28,-10 Q-34,40 -40,80", 32), tube("M28,-10 Q34,40 40,80", 32),
         E(-46, 88, 28, 15), E(46, 88, 28, 15),
         P(f"M-55,{hy+105} L55,{hy+105} Q85,{hy+210} 150,{hy+300} Q90,{hy+340} 0,{hy+335} "
           f"Q-90,{hy+340} -150,{hy+300} Q-85,{hy+210} -55,{hy+105} Z"),
         skirt_deco,
         girl(0, 0, 1.0, hair=hair, eyes=eyes, body="none", arms=arms, extra_head=extra_head)]
    return G(p, x, y, s, flip=flip)


def gown(deco=""):
    """Ball-gown skirt + bodice in girl() coordinates (draw before girl(body='none'))."""
    hy = -330
    scallops = "".join(f"Q{-165 + i*55 + 27.5},{12} {-165 + (i+1)*55},{-8} " for i in range(6))
    return (P(f"M-55,{hy+105} L55,{hy+105} Q70,{hy+175} 60,{hy+190} Q150,{hy+270} 165,-8 "
              f"{scallops}L-165,-8 Q-150,{hy+270} -60,{hy+190} Q-70,{hy+175} -55,{hy+105} Z".replace(
                  f"L-165,-8 Q", "Q")) if False else
            P(f"M-55,{hy+105} L55,{hy+105} Q72,{hy+170} 58,{hy+190} Q150,{hy+260} 168,-8 "
              + "".join(f"Q{168 - i*56 - 28},{14} {168 - (i+1)*56},-8 " for i in range(6))
              + f"Q-150,{hy+260} -58,{hy+190} Q-72,{hy+170} -55,{hy+105} Z")
            + Ln(f"M-58,{hy+190} Q0,{hy+212} 58,{hy+190}", sw=SWD) + deco)


def wand(x, y, s=1.0, rot=-30):
    return G([Ln("M0,0 L0,-150", sw=SW + 4), Ln("M0,0 L0,-150", sw=4).replace('stroke="#000"', 'stroke="#fff"'),
              star(0, -175, 42, sw=SWD), sparkle(55, -230, 18), sparkle(-50, -215, 14)], x, y, s, rot=rot)


def teddy(x, y, s=1.0):
    """Sitting teddy bear, bottom at y=0."""
    return G([E(-60, -15, 38, 26), E(60, -15, 38, 26),          # feet
              E(0, -95, 95, 95), E(0, -80, 55, 55, sw=SWD),       # body + tummy
              tube("M-80,-130 Q-120,-100 -110,-70", 40), tube("M80,-130 Q120,-100 110,-70", 40),
              C(-60, -270, 32), C(60, -270, 32), C(-60, -270, 15, sw=SWD - 2), C(60, -270, 15, sw=SWD - 2),
              E(0, -215, 88, 78), E(0, -192, 34, 26, sw=SWD),
              eye(-32, -232, 0.8), eye(32, -232, 0.8), E(0, -202, 11, 8, fill=INK, sw=2),
              smile(0, -186, 14, sw=SWD - 2), cheek(-54, -196, 0.7), cheek(54, -196, 0.7),
              P("M-34,-150 L0,-135 L34,-150 L34,-122 L0,-137 L-34,-122 Z", sw=SWD - 2)], x, y, s)


def bunting(y=90, x0=60, x1=940, n=9):
    out = [Ln(f"M{x0},{y} Q{(x0+x1)/2},{y+70} {x1},{y}", sw=SWD)]
    for i in range(n):
        t = (i + 0.5) / n
        bx = x0 + (x1 - x0) * t
        byy = y + 70 * 4 * t * (1 - t) * 0.5 * 2 / 2 * 2 / 2 * 2
        byy = (1 - t)**2 * y + 2 * (1 - t) * t * (y + 70) + t**2 * y
        out.append(P(f"M{bx-34},{byy} L{bx+34},{byy} L{bx},{byy+62} Z", sw=SWD))
    return "".join(out)


def big_flower(x, y, s=1.0, petals=8):
    out = []
    for i in range(petals):
        a = 360 * i / petals
        out.append(G(E(0, -120, 62, 105), 0, 0, 1, rot=a))
    out.append(C(0, 0, 95))
    return G(out, x, y, s)


def leaf_l(x, y, s=1.0, rot=0, flip=False):
    return G([P("M0,0 Q60,-80 170,-60 Q110,20 0,0 Z"), Ln("M10,-4 Q80,-40 150,-55", sw=SWD - 2)],
             x, y, s, rot=rot, flip=flip)


def tooth(x, y, s=1.0):
    return G([P("M-70,-60 Q-75,-120 -20,-110 Q0,-100 20,-110 Q75,-120 70,-60 Q65,0 50,60 "
                "Q40,95 20,60 Q0,20 -20,60 Q-40,95 -50,60 Q-65,0 -70,-60 Z"),
              eye(-25, -55, 0.7), eye(25, -55, 0.7), smile(0, -28, 14, sw=SWD - 2),
              cheek(-45, -32, 0.6), cheek(45, -32, 0.6)], x, y, s)


def bfly_wings(x, y, s=1.0):
    """Large butterfly-shaped fairy wings, centre (x, y)."""
    return G([P("M0,0 Q-80,-230 -250,-200 Q-300,-80 0,0 Z"), P("M0,0 Q-220,20 -210,160 Q-90,180 0,0 Z"),
              P("M0,0 Q80,-230 250,-200 Q300,-80 0,0 Z"), P("M0,0 Q220,20 210,160 Q90,180 0,0 Z"),
              C(-180, -130, 34, sw=SWD), C(180, -130, 34, sw=SWD), C(-150, 90, 26, sw=SWD), C(150, 90, 26, sw=SWD),
              C(-105, -70, 16, sw=SWD - 2), C(105, -70, 16, sw=SWD - 2)], x, y, s)


def castle(x, y, s=1.0):
    """Castle, base centre (x, y), about 760 wide x 820 tall."""
    def tower(tx, w, h, flag=True):
        out = [R(tx - w/2, -h, w, h), P(f"M{tx - w/2 - 20},{-h} L{tx},{-h - 170} L{tx + w/2 + 20},{-h} Z")]
        if flag:
            out += [Ln(f"M{tx},{-h - 170} L{tx},{-h - 250}", sw=SWD), P(f"M{tx},{-h - 250} L{tx + 70},{-h - 228} L{tx},{-h - 206} Z", sw=SWD)]
        out.append(R(tx - 22, -h + 60, 44, 70, rx=22, sw=SWD))
        return out
    p = []
    p += tower(-300, 150, 560) + tower(300, 150, 560)
    # main wall with battlements
    bt = "".join(f"L{-225 + i*50},-440 L{-225 + i*50},-470 L{-225 + i*50 + 25},-470 L{-225 + i*50 + 25},-440 "
                 for i in range(9))
    p.append(P(f"M-225,0 L-225,-440 {bt} L225,-440 L225,0 Z"))
    p += tower(0, 170, 640)
    p.append(P("M-70,0 L-70,-150 Q0,-230 70,-150 L70,0 Z"))
    p.append(Ln("M0,-205 L0,0", sw=SWD - 2))
    p += [R(-170, -330, 60, 80, rx=30, sw=SWD), R(110, -330, 60, 80, rx=30, sw=SWD)]
    p.append(heart(0, -540, 1.1))
    return G(p, x, y, s)


def mushroom_house(x, y, s=1.0):
    return G([P("M-130,0 Q-150,-200 -110,-300 L110,-300 Q150,-200 130,0 Z"),
              P("M-50,0 L-50,-110 Q0,-170 50,-110 L50,0 Z"), C(30, -60, 7, sw=SWD - 2),
              C(-75, -210, 32, sw=SWD), Ln("M-107,-210 L-43,-210 M-75,-242 L-75,-178", sw=SWD - 3),
              C(80, -200, 28, sw=SWD),
              P("M-330,-260 Q-320,-560 0,-580 Q320,-560 330,-260 Q0,-210 -330,-260 Z"),
              C(-180, -400, 45, sw=SWD), C(30, -470, 55, sw=SWD), C(200, -380, 40, sw=SWD), C(-40, -330, 28, sw=SWD),
              C(240, -490, 22, sw=SWD)], x, y, s)


def crescent(x, y, s=1.0):
    return G([P("M60,-300 Q-280,-260 -260,40 Q-220,300 80,300 Q-120,220 -120,0 Q-120,-220 60,-300 Z")], x, y, s)


def smiley_sun(x, y, r=90):
    return (sun(x, y, r, rays=12) + eye(x - 30, y - 12, 0.8) + eye(x + 30, y - 12, 0.8) +
            smile(x, y + 22, 26) + cheek(x - 55, y + 18, 0.8) + cheek(x + 55, y + 18, 0.8))


def paintbrush(x, y, s=1.0, rot=0):
    return G([R(-14, 0, 28, 190, rx=12), R(-20, -40, 40, 44, rx=6, sw=SWD),
              P("M-20,-40 Q-26,-100 0,-130 Q26,-100 20,-40 Z")], x, y, s, rot=rot)


def grass_row(y, xs, s=1.0):
    return "".join(grass(x, y, s) for x in xs)


# ================================================================ pages

def petal_fairy():
    items = [
        sun(140, 140, 55), cloud(780, 150, 0.8), cloud(560, 90, 0.55),
        butterfly(170, 470, 0.9, rot=-15), butterfly(840, 420, 0.8, rot=15),
        # stem + leaves
        tube("M500,1110 Q480,950 500,760", 40),
        leaf_l(495, 960, 1.0, rot=-20), leaf_l(495, 900, 1.0, rot=20, flip=True),
        tulip(150, 1110, 1.1), tulip(860, 1110, 1.0),
        ground(1110, 40, 960, 10),
        big_flower(500, 690, 1.25),
        wings(500, 690 - 205*0.95, 0.9),
        sit_girl(500, 690, 0.95, hair="pigtails", arms="wave", extra_head=flower_crown(),
                 skirt_deco=heart_dots([(-60, -60), (60, -60), (0, -30)], 0.6)),
    ]
    return page(items)


def tooth_fairy():
    items = [
        # window with moon
        R(50, 100, 220, 260, rx=20), Ln("M160,100 L160,360 M50,230 L270,230", sw=SWD),
        moon(105, 165, 34), star(215, 170, 20), star(100, 300, 15), star(215, 300, 18),
        # bed
        R(170, 700, 60, 380, rx=22), R(930, 840, 44, 240, rx=18),
        P("M195,1060 L195,860 L955,860 L955,1060 Z"),
        P("M215,860 Q215,780 320,780 L470,792 Q520,805 505,860 Z"),                      # pillow
        G([R(-45, -40, 90, 50, rx=10, sw=SWD), P("M-52,-40 L52,-40 L46,-62 L-46,-62 Z", sw=SWD),
           heart(0, -18, 0.55)], 360, 792),                                               # tooth box
        P("M500,880 L960,880 L960,1030 Q730,1060 500,1030 Z"),                            # blanket
        Ln("M540,925 L925,925 M540,970 L925,970", sw=SWD - 3),
        heart(735, 1000, 0.8),
        Ln("M30,1100 L970,1100", sw=SW),
        # fairy flying above the bed with a tooth and a wand
        fairy(610, 770, 1.3, hair="bun", arms="up", extra_head=crown(0, -110, 0.8)),
        tooth(800, 300, 1.05),
        wand(430, 420, 0.9, rot=-25),
        sparkle(930, 180, 26), sparkle(940, 520, 20), sparkle(330, 600, 18), sparkle(110, 520, 22),
    ]
    return page(items)


def butterfly_fairy():
    items = [
        cloud(170, 130, 0.8), cloud(820, 170, 0.7), sun(860, 380, 45),
        bfly_wings(500, 440, 1.2),
        girl(500, 700, 1.0, hair="long", arms="up", extra_head=Ln("M-30,-105 Q-50,-170 -80,-185 M30,-105 Q50,-170 80,-185", sw=SWD) + C(-82, -188, 14, sw=SWD - 2) + C(82, -188, 14, sw=SWD - 2)),
        butterfly(150, 600, 0.9, rot=-20), butterfly(860, 640, 0.8, rot=20), butterfly(200, 300, 0.6, rot=10),
        ground(1040, 40, 960, 12),
        flower(150, 1040, 1.1), flower(860, 1040, 1.0), tulip(290, 1040, 0.9), tulip(720, 1040, 0.9),
    ]
    return page(items)


def princess_castle():
    items = [
        cloud(150, 160, 0.8), cloud(860, 120, 0.7),
        castle(500, 760, 0.95),
        ground(760, 30, 970, 10),
        P("M440,760 Q380,900 300,1110 L700,1110 Q620,900 560,760 Z", sw=SWD),   # path
        bush(110, 790, 1.1), bush(890, 790, 1.1),
        G([gown(heart_dots([(-90, -60), (0, -45), (90, -60), (-45, -110), (45, -110)], 0.65)),
           girl(0, 0, 1.0, hair="bob", body="none", arms="wave", extra_head=crown())], 500, 1110, 1.05),
    ]
    return page(items)


def mushroom_fairy():
    items = [
        cloud(170, 120, 0.7), sun(850, 130, 50),
        mushroom_house(420, 960, 1.15),
        P("M370,960 Q330,1040 300,1110 L480,1110 Q460,1040 470,960 Z", sw=SWD),
        ground(960, 30, 970, 8),
        flower(110, 960, 1.0), mushroom(860, 960, 1.0),
        fairy(790, 960, 0.9, hair="curly", arms="wave", extra_head=flower_crown()),
        grass_row(1080, [120, 620, 880]),
    ]
    return page(items)


def lantern(x, y, top, s=1.0):
    return (Ln(f"M{x},{top} L{x},{y - 70*s}", sw=SWD - 2) +
            G([R(-26, -78, 52, 16, rx=4, sw=SWD - 2), E(0, 0, 70, 66), Ln("M-35,-58 Q-50,0 -35,58 M35,-58 Q50,0 35,58", sw=SWD - 3),
               R(-26, 62, 52, 16, rx=4, sw=SWD - 2)], x, y, s))


def cup(x, y):
    return G([P("M-45,0 L-50,-60 L50,-60 L45,0 Z"), P("M50,-45 Q80,-45 75,-20 Q70,-5 46,-10", fill="none", sw=SWD),
              E(0, 2, 70, 12, sw=SWD)], x, y)


def cupcake(x, y, s=1.0):
    return G([P("M-38,0 L-46,-50 L46,-50 L38,0 Z", sw=SWD), Ln("M-20,-48 L-16,0 M0,-50 L0,0 M20,-48 L16,0", sw=SWD - 3),
              P("M-52,-50 Q-60,-95 -10,-98 Q0,-130 20,-98 Q62,-95 52,-50 Z", sw=SWD), C(8, -126, 10, sw=SWD - 2)], x, y, s)


def tea_party():
    T = 700   # table top
    items = [
        bunting(80),
        # window with curtains behind the table
        R(330, 200, 340, 330, rx=24), Ln(f"M500,200 L500,530 M330,365 L670,365", sw=SWD),
        sun(415, 280, 34, rays=8), cloud(590, 450, 0.45),
        P("M300,180 Q380,300 330,560 L285,560 L285,180 Z", sw=SWD), P("M700,180 Q620,300 670,560 L715,560 L715,180 Z", sw=SWD),
        R(275, 160, 450, 30, rx=15, sw=SWD),
        lantern(150, 290, 125, 0.9), lantern(850, 290, 125, 0.9),
        # chair + teddy
        R(735, 450, 32, 450, rx=12), R(925, 450, 32, 450, rx=12), R(725, 450, 245, 64, rx=22),
        teddy(845, 700, 1.05),
        # princess standing behind the left end of the table
        G([gown(heart_dots([(-80, -60), (80, -60), (0, -40)], 0.6)),
           girl(0, 0, 1.0, hair="pigtails", body="none", arms="down", extra_head=crown(0, -110, 0.9))],
          215, 1020, 1.2),
        # table
        R(330, T + 50, 28, 330, rx=10), R(850, T + 50, 28, 330, rx=10),
        P(f"M260,{T} L940,{T} L960,{T+120} " + "".join(f"Q{960 - i*70 - 35},{T+175} {960 - (i+1)*70},{T+120} " for i in range(10)) + f"L260,{T} Z"),
        # cake stand
        Ln(f"M640,{T} L640,{T-330}", sw=SW),
        E(640, T - 8, 120, 18), cupcake(590, T - 26, 0.9), cupcake(690, T - 26, 0.9),
        E(640, T - 180, 95, 16), cupcake(640, T - 196, 0.85),
        C(640, T - 345, 16, sw=SWD),
        # teapot + cups
        G([P("M-80,0 Q-100,-110 0,-115 Q100,-110 80,0 Z"), E(0, -125, 50, 14, sw=SWD), C(0, -148, 14, sw=SWD),
           P("M80,-70 Q150,-90 150,-130 L130,-130 Q125,-90 80,-90 Z", sw=SWD),
           P("M-80,-30 Q-140,-40 -125,-80 Q-110,-100 -82,-80", fill="none", sw=SWD + 4), heart(0, -55, 0.7)],
          460, T, 1.0),
        cup(340, T), cup(830, T),
        Ln("M30,1090 L970,1090", sw=SW),
    ]
    return page(items)


def magic_wand_fairy():
    items = [
        moon(140, 140, 55), star(330, 120, 26), star(880, 180, 30), star(700, 90, 20),
        tree(110, 1050, 1.3), tree(890, 1050, 1.3),
        ground(1050, 30, 970, 12),
        fairy(500, 760, 1.15, hair="long", arms="wave", extra_head=crown(0, -110, 0.8)),
        wand(655, 430, 1.1, rot=20),
        Ln("M760,230 Q850,300 800,380 Q760,440 830,500", sw=SWD),
        sparkle(830, 300, 28), sparkle(760, 470, 22), sparkle(870, 560, 18), sparkle(220, 420, 24), sparkle(280, 600, 18),
        heart(160, 600, 0.8), heart(830, 680, 0.7),
        flower(300, 1050, 0.9), flower(700, 1050, 0.9),
    ]
    return page(items)


def fairy_friends():
    hy = -330
    def pal(x, hair, deco, side):
        # side = +1 -> holding hand on the right, -1 -> on the left
        armd = (f"M{-50*side},{hy+125} Q{-90*side},{hy+175} {-88*side},{hy+205}")
        hold = f"M{50*side},{hy+125} Q{100*side},{hy+190} {125*side},{hy+215}"
        return G([wings(0, hy + 110, 0.8),
                  P(f"M-55,{hy+105} L55,{hy+105} Q80,{hy+220} 140,{hy+280} Q0,{hy+310} -140,{hy+280} "
                    f"Q-80,{hy+220} -55,{hy+105} Z") if False else "",
                  girl(0, 0, 1.0, hair=hair, arms="none"),
                  deco, tube(armd, 30), tube(hold, 30)], x, 1000, 0.95)
    items = [
        rainbow(500, 560, 430, bands=4, band=48),
        sun(880, 120, 45),
        ground(1000, 30, 970, 10),
        pal(340, "pigtails", heart_dots([(-60, -80), (60, -80), (0, -50)], 0.6), +1),
        pal(660, "bun", "".join(star(px, py, 16, sw=SWD - 2) for px, py in [(-60, -80), (60, -80), (0, -50)]), -1),
        C(500, 1000 + (hy + 215) * 0.95, 20),
        flower(110, 1000, 1.0), flower(890, 1000, 1.0), tulip(200, 1090, 0.8), tulip(800, 1090, 0.8),
    ]
    return page(items)


def moon_fairy():
    moon_boat = G([P("M-330,-90 Q-330,330 0,330 Q330,330 330,-90 Q240,150 0,150 Q-240,150 -330,-90 Z"),
                   sleepy_eye(-120, 245, 1.0), sleepy_eye(120, 245, 1.0), smile(0, 280, 24),
                   cheek(-185, 270, 0.8), cheek(185, 270, 0.8)], 500, 700, 1.25)
    items = [
        star(140, 150, 30), star(860, 160, 34), star(840, 470, 24), star(150, 470, 22), star(560, 100, 20),
        sparkle(880, 700, 24), sparkle(110, 720, 22), sparkle(330, 230, 18),
        cloud(130, 1090, 0.9), cloud(870, 1090, 0.9),
        wings(500, 700 + 150*1.25 - 215*0.9, 0.85),
        sit_girl(500, 700 + 150*1.25, 0.9, hair="long", eyes="closed", arms="up", extra_head=star(0, -118, 34, sw=SWD),
                 skirt_deco="".join(star(px, py, 15, sw=SWD - 2) for px, py in [(-70, -60), (70, -60), (0, -35)])),
    ]
    # moon drawn first so the fairy sits in it
    return page([moon_boat] + items)


def sunshine_fairy():
    items = [
        smiley_sun(840, 160, 80),
        rainbow(360, 640, 320, bands=4, band=46),
        cloud(150, 140, 0.7),
        ground(1070, 30, 970, 10),
        fairy(760, 1070, 1.05, hair="bob", arms="wave", flip=True, extra_head=flower_crown()),
        paintbrush(525, 632, 0.85, rot=-35),
        sparkle(560, 400, 22), sparkle(130, 780, 20), sparkle(480, 830, 18),
        flower(130, 1070, 1.0), tulip(300, 1070, 0.9), grass(450, 1070), grass(950, 1070),
    ]
    return page(items)


ITEMS = [
    ("Petal Fairy on a Flower", petal_fairy, "You have a beautiful heart!"),
    ("Tooth Fairy Comes to Visit", tooth_fairy, "Smile big and bright!"),
    ("Butterfly Fairy Flies Away", butterfly_fairy, "Spread your wings!"),
    ("Princess and Her Castle", princess_castle, "Be kind, be brave, be you!"),
    ("Mushroom Fairy at Home", mushroom_fairy, "Home is where love is!"),
    ("Tea Party Princess", tea_party, "Good manners make good friends!"),
    ("Magic Wand Fairy", magic_wand_fairy, "You have magic inside you!"),
    ("Fairy Friends Hold Hands", fairy_friends, "Friends stick together!"),
    ("Moon Fairy on a Crescent Moon", moon_fairy, "Shine bright, even in the dark!"),
    ("Sunshine Fairy Paints a Rainbow", sunshine_fairy, "You brighten everyone's day!"),
]

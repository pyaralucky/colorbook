"""Magical Friends (10): dragons, pegasus, '-corn' animals, narwhal, gnome, owl.

Same chibi style as mag_common.unicorn(): big round heads, small bodies,
simple dot eyes, thick outlines, white fills only.
"""
import math
from lib import *
from mag_common import *


# ================================================================ helpers

def fluffy(cx, cy, rx, ry, n=14, bump=0.16, sw=SW):
    """Closed scalloped (woolly / cloud-like) ellipse outline."""
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        pts.append(a)
    d = f"M{cx + rx:.1f},{cy:.1f}"
    for i in range(n):
        a0, a1 = pts[i], pts[i + 1]
        am = (a0 + a1) / 2
        x1, y1 = cx + rx * math.cos(a1), cy + ry * math.sin(a1)
        qx, qy = cx + rx * (1 + bump) * math.cos(am), cy + ry * (1 + bump) * math.sin(am)
        d += f" Q{qx:.1f},{qy:.1f} {x1:.1f},{y1:.1f}"
    return P(d + " Z", sw=sw)


def scallop_poly(pts, bump=14, sw=SW):
    """Closed woolly outline through pts (list of (x, y)), bumps pushed outward."""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    d = f"M{pts[0][0]},{pts[0][1]}"
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), (x1 - x0)
        L = math.hypot(nx, ny) or 1
        nx, ny = nx / L, ny / L
        if (mx - cx) * nx + (my - cy) * ny < 0:
            nx, ny = -nx, -ny
        d += f" Q{mx + nx*bump:.1f},{my + ny*bump:.1f} {x1},{y1}"
    return P(d + " Z", sw=sw)


def moon_c(x, y, r=60):
    """Round moon with craters (prints as outline, never solid black)."""
    return (C(x, y, r) + C(x - r*0.3, y - r*0.25, r*0.2, sw=SWD - 2) +
            C(x + r*0.35, y + r*0.1, r*0.14, sw=SWD - 2) + C(x - r*0.05, y + r*0.42, r*0.11, sw=SWD - 2))


def mane_tuft(x, y, s=1.0, rot=0):
    """Little swoosh of mane curls for the '-corn' animals."""
    return G([P("M0,0 Q-20,-55 20,-70 Q10,-40 35,-30 Q30,-60 65,-62 Q50,-30 60,0 Q30,15 0,0 Z"),
              Ln("M18,-10 Q22,-35 34,-44", sw=SWD - 3)], x, y, s, rot=rot)


def heart_puff(x, y, s=1.0):
    return heart(x, y, s)


def dragon_head(x, y, s=1.0, flip=False, mouth="smile", eyes="open"):
    """Round cute dragon head facing right, centre (x, y), ~300 wide at s=1."""
    p = [
        # back spikes (behind head)
        P("M-95,-70 L-150,-80 L-108,-35 Z"), P("M-110,-10 L-170,-5 L-115,30 Z"),
        P("M-60,-105 L-90,-155 L-30,-118 Z"),
        # horns
        P("M-30,-108 Q-40,-185 5,-200 Q-10,-150 15,-112 Z"),
        P("M30,-112 Q40,-180 85,-185 Q55,-140 70,-100 Z"),
        # head with snout
        P("M-112,0 Q-115,-112 0,-118 Q105,-118 118,-30 Q182,-22 190,35 Q192,98 118,104 "
          "Q35,112 -40,98 Q-114,82 -112,0 Z"),
        Dot(160, 30, 6), Dot(138, 34, 5),
        cheek(40, 52, 1.1),
    ]
    if eyes == "open":
        p.append(eye(45, 0, 1.2))
    else:
        p.append(closed_eye(45, 4, 1.15))
    if mouth == "smile":
        p.append(Ln("M95,70 Q130,92 165,72", sw=SWD))
    elif mouth == "open":
        p.append(P("M98,68 Q132,115 168,70 Z", sw=SWD))
    return G(p, x, y, s, flip=flip)


def bat_wing(x, y, s=1.0, flip=False, rot=0):
    """Small rounded dragon wing; base at (x, y), spreading up-left."""
    return G([P("M0,0 Q-30,-150 -170,-190 Q-150,-130 -175,-95 Q-130,-100 -135,-45 "
                "Q-90,-60 -80,-5 Q-40,-25 0,0 Z"),
              Ln("M-10,-15 Q-80,-110 -160,-178 M-12,-8 Q-90,-70 -150,-100 M-10,-4 Q-60,-35 -120,-50", sw=SWD - 3)],
             x, y, s, flip=flip, rot=rot)


def feather_wing(x, y, s=1.0, flip=False, rot=0):
    """Feathered pegasus / fairy-horse wing, base at (x, y), sweeping up-left."""
    return G([P("M0,0 Q-20,-120 -110,-190 Q-200,-240 -260,-220 Q-250,-180 -205,-170 "
                "Q-270,-150 -255,-115 Q-215,-120 -190,-110 Q-250,-80 -225,-50 Q-180,-60 -150,-55 "
                "Q-190,-20 -150,5 Q-100,-15 -80,-10 Q-80,25 -40,25 Q-15,20 0,0 Z"),
              Ln("M-30,-30 Q-100,-110 -200,-170 M-60,-10 Q-120,-60 -200,-115 M-60,5 Q-100,-25 -160,-55",
                 sw=SWD - 3)], x, y, s, flip=flip, rot=rot)


def mountains(y, x0=40, x1=960):
    w = x1 - x0
    return (P(f"M{x0},{y} L{x0 + w*0.22},{y - 300} L{x0 + w*0.42},{y} Z") +
            P(f"M{x0 + w*0.16},{y - 214} L{x0 + w*0.22},{y - 300} L{x0 + w*0.28},{y - 214} "
              f"L{x0 + w*0.25},{y - 228} L{x0 + w*0.22},{y - 205} L{x0 + w*0.19},{y - 228} Z", sw=SWD) +
            P(f"M{x0 + w*0.3},{y} L{x0 + w*0.62},{y - 380} L{x1 - w*0.05},{y} Z") +
            P(f"M{x0 + w*0.545},{y - 290} L{x0 + w*0.62},{y - 380} L{x0 + w*0.695},{y - 290} "
              f"L{x0 + w*0.66},{y - 305} L{x0 + w*0.62},{y - 280} L{x0 + w*0.58},{y - 305} Z", sw=SWD))


def hills(y, x0=40, x1=960, h=120):
    w = x1 - x0
    return Ln(f"M{x0},{y} Q{x0 + w*0.22},{y - h} {x0 + w*0.48},{y - h*0.35} "
              f"Q{x0 + w*0.8},{y - h*1.15} {x1},{y}", sw=SW)


def castle(x, y, s=1.0):
    """Small storybook castle outline, base centre (x, y)."""
    p = [R(-130, -220, 260, 220, sw=SW)]
    for tx in (-170, 110):
        p += [R(tx, -300, 60, 300), P(f"M{tx-12},-300 L{tx+30},-370 L{tx+72},-300 Z")]
    p += [R(-50, -330, 100, 110), P("M-62,-330 L0,-420 L62,-330 Z"),
          Ln("M0,-420 L0,-460", sw=SWD), P("M0,-460 L40,-448 L0,-436 Z", sw=SWD - 2),
          P("M-40,0 L-40,-80 Q0,-125 40,-80 L40,0 Z", sw=SWD),
          R(-14, -300, 28, 40, rx=14, sw=SWD - 2),
          R(-150, -260, 20, 34, rx=10, sw=SWD - 2), R(130, -260, 20, 34, rx=10, sw=SWD - 2)]
    for bx in range(-130, 131, 52):
        p.append(R(bx, -244, 26, 24, sw=SWD - 2))
    return G(p, x, y, s)


# ============================================================== 1. little dragon

def little_dragon():
    egg_rim = ("M250,640 L300,590 L345,645 L395,580 L445,640 L500,575 L555,640 L605,582 "
               "L650,645 L700,592 L750,640")
    items = [
        sun(830, 150, 55), cloud(220, 140, 0.9),
        mountains(560, 60, 940),
        # nest behind the egg
        E(500, 940, 330, 70),
        # wings behind
        bat_wing(390, 560, 0.95), bat_wing(610, 560, 0.95, flip=True),
        # dragon body inside egg
        E(500, 620, 170, 150),
        E(500, 650, 100, 100, sw=SWD), Ln("M415,615 Q500,635 585,615 M410,670 Q500,690 590,670", sw=SWD - 3),
        # egg (front half with zigzag rim)
        P(egg_rim + " Q790,900 500,960 Q210,900 250,640 Z"),
        E(380, 780, 40, 28, sw=SWD), E(600, 830, 55, 34, sw=SWD), E(500, 720, 30, 22, sw=SWD),
        E(650, 720, 26, 20, sw=SWD), E(350, 880, 26, 18, sw=SWD),
        # little arms resting on the rim
        tube("M380,620 Q330,610 315,640", 50), C(312, 645, 30),
        tube("M620,620 Q670,610 685,640", 50), C(688, 645, 30),
        # head
        dragon_head(500, 410, 1.05, mouth="open"),
        # egg-shell cap on head
        G([P("M-110,0 L-80,-40 L-40,0 L0,-45 L40,0 L80,-40 L110,0 Q100,-120 0,-130 Q-100,-120 -110,0 Z"),
           E(-40, -70, 20, 14, sw=SWD - 2), E(40, -90, 16, 12, sw=SWD - 2)], 470, 305, 0.85, rot=-14),
        # nest twigs in front
        P("M150,930 Q500,1050 850,930 Q860,990 800,1010 Q500,1080 200,1010 Q140,990 150,930 Z"),
        Ln("M220,975 L330,1000 M360,1015 L470,1022 M530,1022 L640,1015 M670,1000 L780,975", sw=SWD - 2),
        sparkle(160, 420, 30), sparkle(860, 420, 26), sparkle(800, 300, 18),
    ]
    return page(items)


# ============================================================== 2. pegasus

def pegasus_body(**kw):
    """unicorn() without its horn (a pegasus head)."""
    s = unicorn(**kw)
    return s.replace(horn(48, -108, 1.05, rot=16), "")


def pegasus():
    body = pegasus_body(pose="stand", eyes="open", mouth="smile")
    horse = G([feather_wing(30, -300, 0.95, rot=-10), body, feather_wing(-10, -280, 1.05)], 0, 0, 1.0)
    items = [
        # rainbow without its right-hand cloud (it peeked out under the muzzle)
        rainbow(440, 500, r=320, bands=4, band=44).replace(cloud(672.0, 510, 0.7), ""),
        sun(140, 130, 50),
        sparkle(870, 150, 30), sparkle(120, 760, 24), sparkle(900, 820, 22),
        # big fluffy cloud the pegasus stands on
        fluffy(500, 1000, 360, 80, n=14, bump=0.22),
        G(horse, 500, 975, 1.2, rot=-6),
    ]
    return page(items)


# ============================================================== 3. caticorn

def caticorn():
    items = [
        # window with curtains
        R(120, 110, 360, 330, rx=20), Ln("M300,110 L300,440 M120,275 L480,275", sw=SWD),
        moon_c(220, 190, 34), star(400, 200, 22), star(390, 360, 16),
        P("M90,90 Q110,250 90,470 Q150,460 170,430 Q150,250 190,90 Z"),
        P("M510,90 Q490,250 510,470 Q450,460 430,430 Q450,250 410,90 Z"),
        R(70, 70, 460, 34, rx=17),
        # potted plant
        P("M820,560 L880,560 L870,650 L830,650 Z"),
        leaf(835, 540, 1.1, rot=-30), leaf(865, 530, 1.1, rot=20), leaf(850, 500, 1.0, rot=-5),
        # rug
        E(500, 1000, 400, 80), E(500, 1000, 330, 55, sw=SWD),
        # tail
        tube("M650,920 Q800,900 780,760 Q770,690 720,700", 60),
        # body
        P("M390,600 Q290,800 330,960 Q500,1010 670,960 Q710,800 610,600 Z"),
        E(500, 850, 100, 110, sw=SWD),
        # back paw
        E(400, 965, 60, 32), E(600, 965, 60, 32),
        # raised paw batting the yarn
        tube("M600,700 Q690,690 720,760", 56), C(728, 770, 36),
        # front paw
        tube("M440,720 L430,940", 58), E(430, 955, 46, 28),
        # yarn ball
        Ln("M760,860 Q700,960 560,1010 Q420,1050 300,1020", sw=SWD),
        C(800, 840, 85),
        Ln("M730,800 Q800,760 870,820 M725,850 Q800,800 880,870 M745,905 Q810,860 860,910 M770,760 Q760,840 800,925",
           sw=SWD - 2),
        # ears
        P("M380,370 L360,230 L470,320 Z"), P("M390,345 L380,270 L440,320 Z", sw=SWD - 3),
        P("M620,370 L640,230 L530,320 Z"), P("M610,345 L620,270 L560,320 Z", sw=SWD - 3),
        # head
        E(500, 470, 165, 145),
        mane_tuft(432, 352, 0.8, rot=-15),
        horn(500, 330, 1.05, rot=0),
        eye(440, 470, 1.2), eye(560, 470, 1.2),
        P("M488,510 L512,510 L500,524 Z", sw=5), w_mouth(500, 530, 13),
        cheek(405, 525, 1.1), cheek(595, 525, 1.1),
        Ln("M390,510 L310,495 M390,530 L315,545 M610,510 L690,495 M610,530 L685,545", sw=SWD - 3),
    ]
    return page(items)


# ============================================================== 4. narwhal

def tusk(x, y, length=280, rot=55):
    d = f"M-24,0 L0,{-length} L24,0 Q0,10 -24,0 Z"
    lines = "".join(f"M{-20 + i*3.4:.1f},{-30 - i*38} Q0,{-22 - i*38} {20 - i*3.4:.1f},{-42 - i*38} "
                    for i in range(6))
    return G([P(d), Ln(lines, sw=SWD - 3)], x, y, 1.0, rot=rot)


def narwhal():
    items = [
        waves(110, 40, 960, amp=16, n=9),
        bubble(170, 260, 22), bubble(210, 200, 14), bubble(820, 760, 18), bubble(860, 700, 12),
        # sea floor
        P("M40,1000 Q250,960 450,990 Q700,1030 960,980 L960,1100 L40,1100 Z"),
        seaweed(110, 1000, 1.0, h=330), seaweed(170, 1000, 0.8, h=230),
        seaweed(880, 990, 1.0, h=300),
        shell(620, 1040, 1.1), star(780, 1040, 30, rot=10),
        rock(380, 1000, 1.0),
        # fish
        G([E(0, 0, 50, 32), P("M-45,0 L-90,-30 L-90,30 Z"), eye(22, -6, 0.6)], 820, 240, 1.0),
        G([E(0, 0, 40, 26), P("M-36,0 L-72,-24 L-72,24 Z"), eye(18, -5, 0.5)], 200, 860, 1.0, flip=True),
        # tail fluke
        P("M215,650 Q160,560 80,520 Q100,580 130,605 Q70,620 40,680 Q140,680 220,680 Z"),
        # tusk (behind head)
        tusk(760, 455, 300, rot=62),
        # body
        P("M190,660 Q200,470 450,440 Q720,410 820,540 Q870,640 780,720 Q640,800 430,780 "
          "Q280,770 190,660 Z"),
        Ln("M300,710 Q500,780 760,690", sw=SWD),
        # spots
        E(360, 520, 26, 18, sw=SWD), E(450, 490, 20, 14, sw=SWD), E(300, 580, 18, 13, sw=SWD),
        E(410, 570, 16, 12, sw=SWD),
        # near flipper
        P("M540,700 Q470,790 400,800 Q430,740 480,700 Z"),
        eye(690, 560, 1.3), Ln("M690,610 Q735,640 780,605", sw=SWD), cheek(650, 615, 1.1),
        sparkle(560, 300, 22),
    ]
    return page(items)


# ============================================================== 5. llamacorn

def llamacorn():
    items = [
        sun(850, 140, 55),
        mountains(640, 40, 960),
        # cactus
        P("M140,640 L140,440 Q140,400 170,400 Q200,400 200,440 L200,640 Z"),
        P("M140,540 L100,540 Q80,540 80,520 L80,470 Q80,450 100,450 Q115,450 115,470 L115,505 L140,505 Z"),
        P("M200,500 L235,500 L235,450 Q235,430 252,430 Q270,430 270,450 L270,520 Q270,540 250,540 L200,540 Z"),
        # ground
        Ln("M40,1000 Q300,980 500,995 Q750,1010 960,985", sw=SW),
        grass(150, 1000, 1.2), grass(860, 990, 1.2), flower(110, 1000, 0.7, stem=60), flower(900, 990, 0.6, stem=50),
        # far legs
        tube("M430,880 L430,970", 50), R(402, 960, 56, 34, rx=12),
        tube("M640,880 L645,970", 50), R(617, 960, 56, 34, rx=12),
        # tail
        fluffy(290, 760, 45, 55, n=8, bump=0.25),
        # woolly body
        fluffy(500, 790, 220, 125, n=16, bump=0.12),
        # blanket on the back
        P("M380,690 Q500,660 620,690 L610,800 L590,780 L570,805 L550,780 L530,805 L510,780 L490,805 "
          "L470,780 L450,805 L430,780 L410,805 L390,780 Z", sw=SWD),
        Ln("M390,720 Q500,695 612,720", sw=SWD - 3),
        # near legs
        tube("M390,880 L385,985", 54), R(355, 975, 62, 36, rx=12),
        tube("M600,880 L608,985", 54), R(578, 975, 62, 36, rx=12),
        # woolly neck (short and chunky)
        scallop_poly([(585, 760), (580, 690), (585, 620), (595, 550), (612, 480), (660, 460), (712, 480),
                      (722, 550), (722, 620), (718, 690), (712, 760)], bump=16),
        # ears
        P("M585,300 Q550,170 595,140 Q630,200 630,290 Z"), P("M596,280 Q584,195 600,172 Q614,215 616,280 Z", sw=SWD - 3),
        P("M745,300 Q780,170 735,140 Q700,200 700,290 Z"), P("M734,280 Q746,195 730,172 Q716,215 714,280 Z", sw=SWD - 3),
        # head
        E(665, 385, 140, 120),
        E(675, 445, 78, 52, sw=SWD),
        mane_tuft(565, 300, 1.0, rot=-15),
        horn(665, 272, 1.05, rot=0),
        eye(615, 370, 1.2), eye(720, 370, 1.2),
        Dot(655, 435, 6), Dot(695, 435, 6), Ln("M650,465 Q675,485 700,465", sw=SWD - 2),
        cheek(585, 425, 1.0), cheek(750, 425, 1.0),
    ]
    return page(items)


# ============================================================== 6. gnome

def gnome():
    items = [
        cloud(200, 130, 0.9), sun(830, 140, 55),
        # picket fence behind
        Ln("M40,640 L960,640 M40,720 L960,720", sw=SWD),
    ]
    for fx in range(60, 950, 90):
        items.append(P(f"M{fx},800 L{fx},600 L{fx+25},570 L{fx+50},600 L{fx+50},800 Z", sw=SWD))
    items += [
        Ln("M40,800 Q500,780 960,800", sw=SW),
        # big mushrooms
        G([R(-30, -120, 60, 120, rx=20), P("M-120,-110 Q-110,-230 0,-235 Q110,-230 120,-110 Z"),
           E(-50, -170, 20, 14, sw=SWD - 2), E(30, -195, 16, 12, sw=SWD - 2), E(60, -140, 18, 13, sw=SWD - 2)],
          150, 1000, 1.2),
        G([R(-22, -80, 44, 80, rx=16), P("M-85,-75 Q-80,-160 0,-165 Q80,-160 85,-75 Z"),
           E(-30, -115, 14, 10, sw=SWD - 2), E(30, -125, 12, 9, sw=SWD - 2)], 830, 1010, 1.15),
        tulip(270, 1020, 1.0), flower(740, 1020, 0.9, stem=80), flower(920, 1030, 0.7, stem=60),
        # boots
        P("M400,1010 Q400,960 440,950 L490,950 L490,1010 Z"), P("M600,1010 Q600,960 560,950 L510,950 L510,1010 Z"),
        # tunic body
        P("M380,760 Q360,900 390,960 L610,960 Q640,900 620,760 Z"),
        R(375, 880, 250, 34, rx=10, sw=SWD), R(480, 878, 40, 38, rx=6, sw=SWD - 2),
        # arms + watering can
        tube("M400,790 Q350,860 380,900", 50), C(383, 905, 28),
        tube("M600,790 Q680,820 700,770", 50),
        P("M680,700 L800,700 L790,820 L690,820 Z"),
        P("M790,740 L890,660 L905,680 L800,770 Z", sw=SWD), E(900, 668, 26, 14, rot=-40, sw=SWD),
        P("M700,700 Q740,640 780,700", sw=SWD).replace('fill="#fff"', 'fill="none"'),
        C(704, 765, 26),
        Ln("M925,700 L940,730 M950,690 L975,712 M935,740 L945,775", sw=SWD - 2),
        # beard
        P("M375,630 Q360,760 420,840 Q460,880 500,890 Q540,880 580,840 Q640,760 625,630 "
          "Q560,690 500,660 Q440,690 375,630 Z"),
        Ln("M450,720 Q460,790 485,840 M550,720 Q540,790 515,840", sw=SWD - 3),
        # face
        E(500, 600, 110, 80),
        eye(455, 590, 1.0), eye(545, 590, 1.0),
        cheek(425, 630, 0.9), cheek(575, 630, 0.9),
        # moustache + nose
        P("M500,650 Q460,690 410,665 Q440,630 500,640 Q560,630 590,665 Q540,690 500,650 Z", sw=SWD),
        C(500, 630, 34),
        # tall pointed hat with brim
        P("M375,580 Q400,330 520,170 Q600,100 660,140 Q590,180 580,330 Q580,460 625,580 Z"),
        R(365, 545, 270, 50, rx=25),
        star(520, 420, 28), star(570, 300, 20),
    ]
    return page(items)


# ============================================================== 7. wizard owl

def wizard_owl():
    items = [
        # arched window with moon and stars
        P("M180,760 L180,330 Q180,140 360,140 Q540,140 540,330 L540,760 Z"),
        Ln("M360,140 L360,760 M180,440 L540,440", sw=SWD),
        moon_c(270, 280, 50), star(450, 240, 24), star(450, 560, 18), star(260, 600, 22),
        # shelf with candle
        R(680, 560, 260, 26, rx=8),
        R(720, 470, 40, 90, rx=6), P("M740,470 Q720,440 740,410 Q760,440 740,470 Z", sw=SWD),
        R(800, 440, 40, 120, rx=6), R(845, 460, 40, 100, rx=6), R(890, 490, 35, 70, rx=6),
        sparkle(130, 860, 26), sparkle(880, 760, 30), sparkle(820, 330, 22),
        # stack of books to sit on
        R(300, 980, 400, 70, rx=12), Ln("M320,1015 L680,1015", sw=SWD - 3),
        R(330, 920, 340, 60, rx=12), Ln("M350,950 L650,950", sw=SWD - 3),
        # owl body
        E(500, 760, 190, 210),
        P("M430,630 Q500,600 570,630 L570,870 Q500,900 430,870 Z", sw=SWD),
        Ln("M450,690 Q470,710 490,690 Q510,710 530,690 Q550,710 570,690 M450,760 Q470,780 490,760 "
           "Q510,780 530,760 Q550,780 570,760 M450,830 Q470,850 490,830 Q510,850 530,830 Q550,850 570,830",
           sw=SWD - 3),
        # feet
        G([C(-25, 0, 18), C(0, 6, 18), C(25, 0, 18)], 440, 925),
        G([C(-25, 0, 18), C(0, 6, 18), C(25, 0, 18)], 560, 925),
        # open book held in wings
        P("M330,800 Q420,770 500,810 Q580,770 670,800 L670,900 Q580,870 500,910 Q420,870 330,900 Z"),
        Ln("M500,810 L500,910 M360,820 Q420,805 470,830 M360,850 Q420,835 470,860 M530,830 Q580,805 640,820 "
           "M530,860 Q580,835 640,850", sw=SWD - 3),
        # wings
        P("M330,700 Q270,820 330,900 Q370,860 360,790 Z"),
        P("M670,700 Q730,820 670,900 Q630,860 640,790 Z"),
        # face
        C(430, 560, 70), C(570, 560, 70),
        eye(435, 565, 1.25), eye(565, 565, 1.25),
        P("M480,600 L520,600 L500,640 Z", sw=SWD),
        cheek(390, 620, 0.8), cheek(610, 620, 0.8),
        # ear tufts
        P("M340,500 L320,420 L400,470 Z"), P("M660,500 L680,420 L600,470 Z"),
        # wizard hat
        P("M330,480 Q430,330 470,200 Q500,120 600,90 Q560,170 580,280 Q600,400 670,480 Z"),
        E(500, 485, 210, 38),
        star(470, 380, 24), star(560, 300, 18), moon_c(520, 420, 20),
    ]
    return page(items)


# ============================================================== 8. friendly dragon

def friendly_dragon():
    items = [
        cloud(170, 150, 0.9), cloud(820, 120, 0.7),
        castle(220, 650, 0.8),
        hills(700, 40, 960, h=110),
        tree(870, 700, 1.1),
        # tail with spade tip
        tube("M390,860 Q300,920 250,860", 56),
        P("M255,866 L215,800 L200,870 L170,915 L250,895 Z"),
        # wings
        bat_wing(430, 600, 1.0, rot=-10), bat_wing(580, 600, 0.9, flip=True, rot=10),
        # legs
        tube("M430,880 L425,960", 70), E(420, 975, 60, 30),
        tube("M570,880 L575,960", 70), E(580, 975, 60, 30),
        # body
        E(500, 790, 150, 170),
        E(520, 820, 95, 120, sw=SWD),
        Ln("M435,760 Q520,780 605,760 M430,820 Q520,840 610,820 M440,880 Q520,900 600,880", sw=SWD - 3),
        # back arm
        tube("M420,700 Q370,760 400,800", 46),
        # front arm holding out a flower
        tube("M590,700 Q660,740 700,700", 50), C(706, 695, 28),
        Ln("M710,690 Q730,600 720,520", sw=SWD), leaf(720, 610, 0.9, rot=30),
        G([C(0, -42, 30), C(40, -13, 30), C(25, 34, 30), C(-25, 34, 30), C(-40, -13, 30), C(0, 0, 24)],
          720, 490, 1.0),
        # head
        dragon_head(470, 480, 1.1, mouth="smile"),
        # hearts puffing from the nose
        heart(690, 380, 1.3), heart(640, 300, 1.0), heart(690, 230, 0.8),
        # ground line
        Ln("M40,1000 Q500,980 960,1000", sw=SW),
        flower(300, 1000, 0.7, stem=60), flower(700, 1000, 0.7, stem=60), grass(820, 1000, 1.1), grass(170, 1000, 1.1),
    ]
    return page(items)


# ============================================================== 9. bunnycorn

def bunnycorn():
    items = [
        sun(830, 140, 55), cloud(200, 140, 0.8),
        hills(720, 40, 960, h=140),
        tree(140, 720, 1.0),
        butterfly(800, 400, 1.1, rot=10),
        # tall meadow flowers
        flower(110, 1000, 0.9, stem=150), tulip(220, 1010, 1.1), flower(800, 1000, 1.0, stem=170),
        tulip(900, 1000, 1.0), flower(680, 1010, 0.7, stem=110),
        grass(320, 1010, 1.3), grass(600, 1015, 1.2),
        Ln("M40,1010 Q500,990 960,1010", sw=SW),
        # hop motion arcs
        Ln("M260,960 Q300,860 360,840 M220,940 Q250,880 290,860", sw=SWD),
        # tail
        fluffy(330, 720, 48, 48, n=9, bump=0.25),
        # back foot
        E(400, 860, 85, 38, rot=10),
        # body
        E(480, 730, 160, 135),
        E(520, 760, 85, 85, sw=SWD),
        # front paws
        E(600, 820, 34, 50, rot=-20), E(560, 840, 34, 50, rot=-10),
        # ears
        E(450, 300, 48, 125, rot=-12), E(450, 300, 22, 90, rot=-12, sw=SWD - 3),
        E(600, 290, 48, 125, rot=12), E(600, 290, 22, 90, rot=12, sw=SWD - 3),
        # head
        C(530, 500, 150),
        mane_tuft(410, 380, 1.1, rot=-25),
        horn(525, 365, 1.05, rot=4),
        eye(475, 500, 1.2), eye(590, 500, 1.2),
        P("M520,545 L544,545 L532,560 Z", sw=5), w_mouth(532, 565, 13),
        cheek(445, 560, 1.1), cheek(625, 555, 1.1),
        Ln("M450,550 L370,540 M455,570 L375,590 M615,550 L700,540 M612,570 L695,590", sw=SWD - 3),
    ]
    return page(items)


# ============================================================== 10. puppycorn

def puppycorn():
    items = [
        moon_c(500, 150, 60),
        star(160, 160, 26), star(320, 110, 18), star(640, 110, 22), star(760, 150, 16), star(930, 330, 18),
        # shooting-star trail to the star in its mouth
        Ln("M120,330 Q400,250 620,430", sw=SWD).replace('stroke-linecap', 'stroke-dasharray="4 26" stroke-linecap'),
        # doghouse (smaller, at the left)
        G([P("M80,980 L80,760 L190,660 L300,760 L300,980 Z"), P("M60,775 L190,645 L320,775 L300,790 L190,690 L80,790 Z"),
           P("M140,980 L140,870 Q190,820 240,870 L240,980 Z", sw=SWD), heart(190, 745, 1.0)], 10, 245, 0.75),
        Ln("M40,980 Q500,960 960,985", sw=SW),
        grass(260, 985, 1.2), grass(880, 985, 1.2), flower(940, 990, 0.6, stem=50),
        # the puppy, scaled up around its feet
        G([
            tube("M380,720 Q320,650 350,590", 44),
            Ln("M310,590 Q300,560 315,540 M280,620 Q265,595 275,570", sw=SWD - 2),
            tube("M640,800 Q690,820 705,870", 54), C(712, 884, 34),
            tube("M420,800 Q380,825 372,875", 54), C(366, 890, 34),
            E(520, 755, 175, 115),
            E(560, 790, 95, 55, sw=SWD),
            tube("M600,820 Q615,875 650,900", 58), C(664, 910, 36),
            tube("M450,820 Q435,875 410,905", 58), C(398, 915, 36),
            C(720, 560, 135),
            E(825, 612, 74, 52),
            Dot(888, 594, 14),
            Ln("M800,642 Q832,657 868,642", sw=SWD),
            star(860, 712, 72, sw=SW, rot=8),
            E(648, 578, 44, 90, rot=12),
            mane_tuft(638, 442, 0.95, rot=-15),
            horn(720, 428, 1.0, rot=8),
            eye(752, 535, 1.25),
            cheek(745, 600, 1.0),
        ], -120, -186, 1.2),
    ]
    return page(items)


ITEMS = [
    ("Little Dragon Hatches From an Egg", little_dragon, "Everyone starts small!"),
    ("Pegasus Flies Over the Clouds", pegasus, "Spread your wings and soar!"),
    ("Caticorn Plays With Yarn", caticorn, "Be playful and curious!"),
    ("Narwhal Swims in the Sea", narwhal, "It's great to be different!"),
    ("Llamacorn Smiles", llamacorn, "Stay calm and smile!"),
    ("Gnome in the Garden", gnome, "Small things bring big joy!"),
    ("Wizard Owl Reads a Spellbook", wizard_owl, "Keep learning every day!"),
    ("Friendly Dragon Gives a Flower", friendly_dragon, "A kind word warms the heart!"),
    ("Bunnycorn Hops in the Meadow", bunnycorn, "Hop into happiness!"),
    ("Puppycorn Fetches a Star", puppycorn, "You are a good friend!"),
]

"""Winter Animals (10): original chibi animals in winter gear."""
import math
from lib import *
from xmas_common import *


# ----------------------------------------------------------------- helpers
def snow_ground(y, x0=30, x1=970, wav=22):
    """Soft snowdrift line across the scene."""
    d = f"M{x0},{y}"
    n = 5
    step = (x1 - x0) / n
    for i in range(n):
        xa, xb = x0 + step * (i + 0.5), x0 + step * (i + 1)
        d += f" Q{xa},{y - wav if i % 2 == 0 else y + wav * 0.4} {xb},{y}"
    return Ln(d, sw=SW)


def pine(x, y, s=1.0):
    """Snowy pine: three tiers with wavy snow caps, base centre at (x, y)."""
    p = [R(-22, -50, 44, 52, rx=6)]
    for w, top, bot in [(150, -230, -40), (120, -340, -170), (85, -440, -280)]:
        p.append(P(f"M{-w},{bot} L0,{top} L{w},{bot} Q0,{bot + 24} {-w},{bot} Z"))
        p.append(Ln(f"M{-w*0.55},{top + (bot-top)*0.55} Q{-w*0.25},{top + (bot-top)*0.7} 0,{top + (bot-top)*0.55} "
                    f"Q{w*0.25},{top + (bot-top)*0.7} {w*0.55},{top + (bot-top)*0.55}", sw=SWD - 2))
    return G(p, x, y, s)


def beanie(x, y, r=100, s=1.0, rot=0):
    """Woolly hat sitting on a head of radius r centred at (x, y)."""
    return G([P(f"M{-r*0.95},{-r*0.35} Q{-r*0.9},{-r*1.45} 0,{-r*1.5} Q{r*0.9},{-r*1.45} {r*0.95},{-r*0.35} Z"),
              Ln(f"M{-r*0.35},{-r*0.45} L{-r*0.3},{-r*1.3} M{r*0.35},{-r*0.45} L{r*0.3},{-r*1.3} M0,{-r*0.45} L0,{-r*1.45}",
                 sw=SWD - 3),
              R(-r * 1.02, -r * 0.55, r * 2.04, r * 0.38, rx=r * 0.19),
              pompom(0, -r * 1.55, r * 0.3)], x, y, s, rot=rot)


def scarf(x, y, w=150, s=1.0, tail=1):
    """Scarf band centred at (x, y) with a hanging tail on one side."""
    p = [P(f"M{-w},-22 Q0,18 {w},-22 L{w+4},22 Q0,62 {-w-4},22 Z")]
    tx = w * 0.45 * tail
    p.append(P(f"M{tx-28},25 L{tx+30},25 L{tx+40},150 L{tx-18},150 Z"))
    p.append(Ln(f"M{tx-16},130 L{tx+38},130", sw=SWD - 3))
    p.append(Ln(f"M{tx-18},150 L{tx-22},168 M{tx},150 L{tx},170 M{tx+20},150 L{tx+22},168 M{tx+40},150 L{tx+44},166",
                sw=SWD - 3))
    return G(p, x, y, s)


def mitten(x, y, s=1.0, rot=0):
    return G([P("M-26,20 L-28,-30 Q-26,-62 4,-62 Q32,-60 30,-30 L28,20 Z"),
              E(-30, -20, 14, 22, rot=-20), R(-34, 10, 68, 22, rx=8, sw=SWD - 2)], x, y, s, rot=rot)


def moon_c(x, y, r=55):
    return C(x, y, r) + C(x - r*0.3, y - r*0.2, r*0.18, sw=SWD - 3) + C(x + r*0.3, y + r*0.25, r*0.13, sw=SWD - 3)


def flakes(pts, r=24):
    return "".join(snowflake(x, y, r) for x, y in pts)


def face(x, y, s=1.0, eyes="open", mouth="smile", gap=42):
    p = []
    if eyes == "open":
        p += [eye(-gap, 0, s), eye(gap, 0, s)]
    elif eyes == "closed":
        p += [closed_eye(-gap, 2, s), closed_eye(gap, 2, s)]
    else:
        p += [sleepy_eye(-gap, 2, s), sleepy_eye(gap, 2, s)]
    p += [cheek(-gap - 26 * s, 34 * s, s), cheek(gap + 26 * s, 34 * s, s)]
    return G(p, x, y)


# ------------------------------------------------------------------ pages
def penguin():
    p = [
        # icy shore: icebergs behind, water line
        P("M40,620 L120,470 L190,540 L260,420 L360,620 Z"),
        Ln("M120,470 L150,560 M260,420 L270,520", sw=SWD - 2),
        P("M690,640 L760,520 L820,560 L880,470 L960,640 Z"),
        Ln("M880,470 L870,560", sw=SWD - 2),
        Ln("M30,640 L970,640", sw=SW),
        Ln("M80,700 Q130,685 180,700 M760,690 Q810,675 860,690", sw=SWD - 2),
        snow_ground(1060), moon_c(860, 170, 55),
        flakes([(120, 160), (300, 260), (650, 140), (180, 360), (760, 330)]),
    ]
    pen = [
        E(-150, 360, 70, 30), E(150, 360, 70, 30),                                # feet
        P("M-205,120 Q-300,240 -250,330 Q-205,280 -175,220 Z"),                    # flippers
        P("M205,120 Q300,240 250,330 Q205,280 175,220 Z"),
        E(0, 180, 220, 200),                                                      # body
        P("M-140,120 Q-150,330 0,365 Q150,330 140,120 Q80,40 0,60 Q-80,40 -140,120 Z"),  # belly
        C(0, -120, 175),                                                          # head
        P("M-120,-110 Q-135,0 -60,30 Q0,10 0,-30 Q0,10 60,30 Q135,0 120,-110 Q60,-150 0,-110 Q-60,-150 -120,-110 Z"),
        face(0, -80, 1.25, gap=55),
        P("M-30,-25 L30,-25 L0,15 Z", sw=SWD),                                     # beak
        beanie(0, -120, 175),
        scarf(0, 55, 165, tail=-1),
    ]
    p.append(G(pen, 500, 640, 0.95))
    return page(p)


def polar_bear():
    p = [
        # igloo behind
        P("M560,640 Q560,380 760,380 Q960,380 960,640 Z"),
        Ln("M575,560 L945,560 M590,480 L930,480 M640,410 L880,410", sw=SWD - 2),
        Ln("M680,640 L680,560 M820,640 L820,560 M760,560 L760,480 M640,480 L640,410 M880,480 L880,410 M700,480 L700,560 M860,560 L860,480", sw=SWD - 2),
        P("M820,640 L820,560 Q870,520 920,560 L920,640 Z"),
        pine(130, 640, 0.9),
        snow_ground(640, 30, 970, 18),
        flakes([(400, 160), (600, 230), (880, 180), (260, 300)]),
        star(720, 120, 30), star(150, 180, 22),
    ]
    bear = [
        E(-150, 330, 95, 60), E(150, 330, 95, 60),                                 # feet
        E(-150, 340, 50, 34, sw=SWD - 2), E(150, 340, 50, 34, sw=SWD - 2),
        E(0, 180, 230, 190),                                                      # body
        C(-130, -230, 55), C(130, -230, 55), C(-130, -230, 28, sw=SWD - 3), C(130, -230, 28, sw=SWD - 3),
        C(0, -100, 175),                                                          # head
        E(0, -30, 80, 60),                                                        # muzzle
        E(0, -55, 26, 18, fill=INK, sw=2),
        smile(0, -18, 24),
        face(0, -110, 1.2, gap=62),
        present(-110, 300, 220, 170),                                             # hugged present
        tube("M-190,80 Q-220,190 -120,230", 70), tube("M190,80 Q220,190 120,230", 70),   # arms
        scarf(0, 70, 150),
    ]
    p.append(G(bear, 390, 680, 1.0))
    return page(p)


def owl():
    p = [
        moon_c(830, 180, 70),
        pine(140, 1000, 1.0), pine(870, 1000, 0.85),
        star(560, 120, 26), star(260, 200, 20), star(700, 330, 18),
        flakes([(380, 260), (620, 250), (120, 420), (900, 470)]),
        # branch with snow on top
        P("M40,760 Q500,700 960,740 L960,800 Q500,770 40,830 Z"),
        P("M60,762 Q120,730 200,748 Q260,722 330,742 Q420,715 500,735 Q600,710 700,730 Q800,712 900,730 Q940,725 960,740 "
          "Q500,700 40,760 Z", sw=SWD),
        P("M760,735 Q820,650 900,620 Q840,680 820,730 Z"),
        E(890, 610, 30, 18, rot=-30),
        snow_ground(1000),
    ]
    o = [
        P("M-130,-200 L-170,-330 L-60,-240 Z"), P("M130,-200 L170,-330 L60,-240 Z"),     # ear tufts
        E(0, 0, 200, 230),                                                          # body
        P("M-120,60 Q-130,200 0,215 Q130,200 120,60 Q60,20 0,40 Q-60,20 -120,60 Z", sw=SWD),
        Ln("M-60,100 Q-40,120 -20,100 M20,100 Q40,120 60,100 M-40,150 Q-20,170 0,150 Q20,170 40,150", sw=SWD - 3),
        P("M-190,-20 Q-260,100 -170,190 Q-150,90 -130,40 Z"),                         # wings
        P("M190,-20 Q260,100 170,190 Q150,90 130,40 Z"),
        C(-75, -95, 65), C(75, -95, 65),
        eye(-75, -95, 1.2), eye(75, -95, 1.2),
        P("M-20,-55 L20,-55 L0,-15 Z", sw=SWD),
        cheek(-120, -40), cheek(120, -40),
        # earmuffs
        Ln("M-195,-110 Q-200,-300 0,-305 Q200,-300 195,-110", sw=SW + 4),
        C(-195, -100, 48), C(195, -100, 48),
        C(-195, -100, 24, sw=SWD - 3), C(195, -100, 24, sw=SWD - 3),
        # feet gripping branch
        Ln("M-60,215 L-70,250 M-40,215 L-40,252 M-20,215 L-10,250 M20,215 L10,250 M40,215 L40,252 M60,215 L70,250", sw=SWD),
    ]
    p.append(G(o, 470, 500, 1.0))
    return page(p)


def fox():
    p = [
        pine(810, 760, 1.25),
        pine(150, 700, 0.8),
        moon_c(170, 170, 60),
        star(420, 140, 26), star(650, 210, 20), star(900, 150, 22),
        flakes([(300, 300), (560, 360), (900, 420)]),
        # snow mound bed
        P("M60,930 Q200,760 500,760 Q800,760 940,930 Z"),
        snow_ground(930, 30, 970, 14),
    ]
    f = [
        # big tail curled round the front
        P("M180,40 Q330,-20 330,120 Q320,250 120,260 Q-120,270 -260,200 Q-160,190 -60,195 Q120,200 190,140 Q230,90 180,40 Z"),
        P("M-260,200 Q-200,170 -140,193 Q-200,215 -260,200 Z", sw=SWD - 2),
        # body
        E(40, 80, 270, 150),
        P("M120,40 Q330,-20 330,120 Q320,250 120,260 Q-120,270 -260,200 Q-160,190 -60,195 Q120,200 190,140 Q230,90 120,40 Z"),
        P("M-260,200 Q-205,165 -150,192 Q-205,222 -260,200 Z", sw=SWD - 2),
        # head resting
        P("M-330,-60 L-290,-200 L-220,-110 Z"), P("M-120,-110 L-80,-200 L-30,-80 Z"),
        P("M-300,-150 L-285,-175 L-255,-130 Z", sw=SWD - 3), P("M-95,-150 L-85,-172 L-60,-120 Z", sw=SWD - 3),
        P("M-360,10 Q-370,-130 -200,-130 Q-40,-130 -40,0 Q-60,70 -150,90 Q-200,140 -260,90 Q-350,70 -360,10 Z"),
        P("M-360,10 Q-300,0 -270,60 Q-230,0 -150,60 Q-120,0 -60,20 Q-80,70 -150,90 Q-200,140 -260,90 Q-350,70 -360,10 Z", sw=SWD),
        E(-205, 70, 18, 13, fill=INK, sw=2),
        sleepy_eye(-275, -20, 1.1), sleepy_eye(-140, -20, 1.1),
        cheek(-310, 20), cheek(-100, 20),
        scarf(-200, 105, 110, tail=1),
    ]
    p.append(G(f, 560, 720, 0.95))
    # Zzz as drawn shapes
    for zx, zy, zs in ((260, 470, 1.0), (320, 400, 0.8), (370, 345, 0.6)):
        p.append(G(P("M-25,-25 L25,-25 L25,-12 L-5,15 L25,15 L25,28 L-25,28 L-25,15 L5,-12 L-25,-12 Z", sw=SWD - 2),
                   zx, zy, zs))
    return page(p)


def bunny():
    p = [
        pine(140, 760, 1.0), pine(860, 720, 0.9), pine(700, 640, 0.6),
        snow_ground(760, 30, 970, 16),
        flakes([(320, 150), (560, 230), (820, 160), (130, 300), (460, 380)]),
        cloud(250, 180, 0.8),
    ]
    # footprints in snow
    for i, (fx, fy) in enumerate([(130, 1040), (200, 980), (280, 1060), (350, 1000)]):
        p.append(E(fx, fy, 18, 26, sw=SWD - 2) + E(fx + 30, fy - 8, 14, 20, sw=SWD - 2))
    b = [
        Ln("M-330,150 Q-300,140 -270,150 M-350,100 Q-320,90 -290,100", sw=SWD),       # hop lines
        E(-210, 120, 80, 70),                                                         # tail pompom
        P("M-200,120 L-160,195 L-90,240 L-150,250 L-220,190 Z"),
        E(-40, 100, 210, 150),                                                        # body
        E(-150, 210, 95, 45),                                                         # back foot
        tube("M100,150 Q140,200 190,215", 54), mitten(200, 210, 1.0, rot=-80),
        tube("M30,170 Q50,230 100,250", 54), mitten(110, 245, 1.0, rot=-80),
        # ears
        E(60, -360, 48, 135, rot=-15), E(60, -360, 22, 100, rot=-15, sw=SWD - 3),
        E(190, -330, 48, 135, rot=20), E(190, -330, 22, 100, rot=20, sw=SWD - 3),
        C(130, -110, 165),                                                            # head
        face(130, -120, 1.15, gap=55),
        P("M118,-75 L142,-75 L130,-60 Z", sw=4), w_mouth(130, -50, 12, sw=SWD - 2),
        Ln("M60,-60 L-10,-70 M60,-45 L-10,-40 M200,-60 L270,-70 M200,-45 L270,-40", sw=SWD - 4),
        # earmuffs
        Ln("M-25,-150 Q-10,-300 130,-300 Q270,-300 285,-150", sw=SW + 4),
        C(-25, -130, 48), C(285, -130, 48), C(-25, -130, 24, sw=SWD - 3), C(285, -130, 24, sw=SWD - 3),
        scarf(110, 40, 130, tail=-1),
    ]
    p.append(G(b, 520, 640, 1.0))
    return page(p)


def puppy():
    p = []
    # fireplace
    p += [R(110, 380, 780, 70, rx=10),                                             # mantel
          R(150, 450, 700, 560),
          P("M290,1010 L290,700 Q500,560 710,700 L710,1010 Z"),
          R(80, 1000, 840, 50, rx=8)]
    for row in range(5):
        y0 = 470 + row * 46
        if y0 > 690:
            break
        off = 0 if row % 2 == 0 else 50
        for xb in range(170 + off, 830, 100):
            if 270 < xb < 730 and y0 > 620:
                continue
            p.append(R(xb, y0, 80, 30, rx=6, sw=SWD - 4))
    # fire logs and flames (outlined)
    p += [R(360, 945, 280, 40, rx=20), R(390, 905, 220, 40, rx=20),
          P("M400,905 Q380,820 440,780 Q440,840 470,850 Q470,760 520,720 Q520,800 560,820 Q600,770 590,720 "
            "Q650,790 600,905 Z"),
          P("M450,905 Q440,860 480,840 Q490,870 510,875 Q520,830 550,810 Q560,860 550,905 Z", sw=SWD - 2)]
    # garland on mantel
    p.append(Ln("M120,450 Q230,500 340,450 Q450,500 560,450 Q670,500 780,450 Q840,480 880,450", sw=SWD))
    for bx, by in ((230, 478), (450, 478), (670, 478)):
        p.append(bauble(bx, by + 40, 22))
    # stocking with puppy
    st = [
        Ln("M0,-370 L0,-330", sw=SWD),
        P("M-150,-330 L130,-330 L130,40 Q130,160 40,180 L-180,185 Q-280,180 -270,100 Q-260,30 -150,20 Z"),
        Ln("M-130,-150 Q0,-120 120,-150 M-140,-60 Q0,-30 125,-60", sw=SWD - 3),
        star(-60, 80, 32),
        R(-175, -390, 330, 90, rx=40),
        # puppy peeking out
        E(-140, -470, 55, 105, rot=25), E(140, -470, 55, 105, rot=-25),
        C(0, -520, 155),
        E(0, -455, 70, 50),
        E(0, -480, 26, 18, fill=INK, sw=2),
        smile(0, -440, 20),
        P("M-15,-432 Q0,-395 15,-432 Z", sw=SWD - 2),
        face(0, -540, 1.15, gap=58),
        # Santa-style hat
        P("M-140,-610 Q-120,-760 30,-770 Q170,-760 230,-630 Q170,-690 120,-680 Q150,-640 140,-610 Z"),
        pompom(232, -615, 32),
        R(-160, -640, 320, 60, rx=30),
        C(-60, -380, 32), C(60, -380, 32),                          # paws over the cuff
        Ln("M-70,-370 L-70,-355 M-50,-370 L-50,-355 M50,-370 L50,-355 M70,-370 L70,-355", sw=SWD - 3),
    ]
    p.append(G(st, 520, 760, 0.8))
    return page(p)


def kitten():
    p = [
        xmas_tree(260, 1000, 1.45),
        present(560, 1000, 150, 120), present(760, 1000, 120, 160),
        snow_ground(1000, 30, 970, 0),
        # window behind
        R(640, 140, 300, 300, rx=14), Ln("M790,140 L790,440 M640,290 L940,290", sw=SWD),
        flakes([(700, 210), (870, 360), (720, 380), (870, 200)], 20),
    ]
    for bx, by in ((150, 760), (360, 760), (200, 610), (330, 600), (260, 470)):
        p.append(bauble(bx, by, 26))
    # bauble hanging from the tree branch being batted
    p += [Ln("M390,720 L470,720 L470,770", sw=SWD - 2), bauble(470, 830, 46)]
    k = [
        P("M150,190 Q300,170 290,50 Q280,-20 230,0 Q260,60 230,110 Q190,150 120,150 Z"),   # tail
        E(0, 130, 170, 140),                                                          # body
        E(-80, 260, 60, 34), E(80, 260, 60, 34),
        tube("M-60,60 Q-130,-10 -200,-40", 52), C(-215, -45, 34),                       # paw up batting
        P("M-155,-260 L-120,-400 L-40,-290 Z"), P("M155,-260 L120,-400 L40,-290 Z"),
        P("M-130,-290 L-115,-360 L-75,-300 Z", sw=SWD - 3), P("M130,-290 L115,-360 L75,-300 Z", sw=SWD - 3),
        C(0, -170, 160),
        face(0, -180, 1.15, gap=55),
        P("M-12,-135 L12,-135 L0,-120 Z", sw=4), w_mouth(0, -112, 12, sw=SWD - 2),
        Ln("M-70,-125 L-150,-140 M-70,-108 L-150,-100 M70,-125 L150,-140 M70,-108 L150,-100", sw=SWD - 4),
        scarf(0, 10, 115, tail=1),
    ]
    p.append(G(k, 770, 760, 0.9))
    return page(p)


def moose():
    p = [
        pine(120, 1000, 1.1), pine(880, 1000, 1.0), pine(250, 900, 0.6), pine(760, 880, 0.6),
        snow_ground(1000, 30, 970, 18),
        moon_c(860, 160, 55),
        flakes([(160, 180), (400, 120), (650, 200), (120, 440), (880, 450)]),
    ]

    def palm_antler(flip):
        a = [P("M0,0 Q-40,-60 -40,-120 L-80,-150 L-60,-190 L-30,-160 L-20,-230 L20,-240 L25,-170 L60,-210 L95,-185 "
               "L70,-140 L110,-130 L100,-80 Q50,-50 40,0 Z")]
        return G(a, 0, 0, 1.0, flip=flip)
    m = [
        G(palm_antler(True), -150, -200, 1.4, flip=False),
        G(palm_antler(False), 150, -200, 1.4, flip=True),
        E(0, 280, 240, 150),                                                          # chest/body top
        E(-200, -150, 70, 34, rot=-25), E(200, -150, 70, 34, rot=25),                 # ears
        P("M-150,-200 Q-170,-300 0,-300 Q170,-300 150,-200 Q175,0 120,110 Q80,190 0,195 Q-80,190 -120,110 Q-175,0 -150,-200 Z"),
        E(0, 120, 125, 90),                                                           # big muzzle
        E(-45, 110, 18, 22, fill=INK, sw=2), E(45, 110, 18, 22, fill=INK, sw=2),
        smile(0, 160, 34),
        face(0, -120, 1.25, gap=65),
        # wreath round the neck
    ]
    wr = []
    for i in range(14):
        a = math.radians(i * 360 / 14)
        wr.append(G(P("M0,-30 Q22,0 0,30 Q-22,0 0,-30 Z", sw=SWD - 2), 210 * math.cos(a), 60 * math.sin(a), 1.0,
                    rot=math.degrees(a) + 90))
    m += [G(wr, 0, 270)]
    for i in range(0, 14, 3):
        a = math.radians(i * 360 / 14 + 10)
        m.append(C(205 * math.cos(a), 270 + 60 * math.sin(a), 13, sw=SWD - 2))
    m += [P("M0,320 Q-80,260 -110,300 Q-80,340 0,320 Z", sw=SWD), P("M0,320 Q80,260 110,300 Q80,340 0,320 Z", sw=SWD),
          P("M-10,325 L-50,420 L-20,410 L0,330 Z", sw=SWD - 2), P("M10,325 L50,420 L20,410 L0,330 Z", sw=SWD - 2),
          C(0, 320, 22, sw=SWD)]
    p.append(G(m, 500, 610, 1.0))
    return page(p)


def squirrel():
    p = [
        # big tree trunk with a hole
        P("M700,1000 L720,140 L940,140 L960,1000 Z"),
        E(830, 440, 55, 75), Ln("M760,260 Q780,300 770,340 M900,700 Q910,760 890,800", sw=SWD - 2),
        P("M720,150 Q830,110 940,150 L940,190 Q830,160 720,195 Z", sw=SWD),
        snow_ground(1000, 30, 970, 14),
        flakes([(160, 180), (420, 140), (600, 260), (300, 330)]),
        # snowy log
        R(60, 820, 560, 140, rx=70),
        E(600, 890, 46, 70), E(600, 890, 22, 38, sw=SWD - 2),
        P("M70,830 Q120,780 200,800 Q280,770 360,795 Q450,765 540,790 Q600,780 620,830 Q340,800 70,830 Z", sw=SWD),
        Ln("M150,880 L280,880 M330,920 L480,920", sw=SWD - 3),
        # little bird friend on the log
    ]
    bird = [E(0, 0, 55, 45), P("M-50,-5 L-95,-30 L-80,10 Z", sw=SWD), C(35, -45, 34),
            eye(42, -50, 0.6), P("M66,-46 L88,-40 L66,-34 Z", sw=SWD - 3), Ln("M-10,45 L-12,62 M10,45 L12,62", sw=SWD - 3),
            P("M-20,-5 Q10,20 30,0", sw=SWD - 2)]
    p.append(G(bird, 520, 750, 1.0))
    s = [
        # bushy tail behind
        P("M-120,150 Q-330,140 -330,-120 Q-330,-330 -170,-340 Q-60,-340 -60,-250 Q-150,-280 -200,-200 "
          "Q-240,-100 -170,-20 Q-110,40 -60,90 Z"),
        Ln("M-250,-240 Q-280,-120 -220,-20 M-200,-290 Q-200,-260 -170,-250", sw=SWD - 3),
        E(0, 80, 130, 120),                                                          # body
        E(0, 110, 75, 80, sw=SWD),                                                   # tummy
        E(-60, 190, 60, 26), E(70, 190, 60, 26),                                     # feet
        P("M-115,-240 L-100,-330 L-40,-260 Z"), P("M115,-240 L100,-330 L40,-260 Z"),
        C(0, -140, 130),
        E(0, -85, 55, 38, sw=SWD),
        E(0, -100, 16, 11, fill=INK, sw=2), smile(0, -78, 16, sw=SWD - 2),
        face(0, -160, 1.05, gap=48),
        # acorn held out in paws
        tube("M-50,40 Q10,70 60,40", 44), tube("M50,40 Q100,30 120,10", 44),
        E(140, 20, 42, 50), P("M95,-5 Q140,-50 185,-5 Q140,15 95,-5 Z", sw=SWD), Ln("M140,-30 L148,-55", sw=SWD),
        beanie(0, -140, 130),
        scarf(0, -20, 100, tail=-1),
    ]
    p.append(G(s, 330, 650, 1.0))
    return page(p)


def robin():
    p = [
        snow_ground(1040, 30, 970, 14),
        flakes([(150, 200), (380, 140), (880, 240), (750, 120), (130, 480)]),
        # fence post with snow cap and holly
        R(620, 520, 150, 520, rx=8), P("M620,520 L695,450 L770,520 Z"),
        P("M610,525 Q640,480 695,445 Q750,480 780,525 Q700,505 610,525 Z", sw=SWD),
        R(30, 680, 590, 50, rx=8), R(770, 680, 200, 50, rx=8),
        R(30, 860, 590, 50, rx=8), R(770, 860, 200, 50, rx=8),
        R(120, 640, 80, 400, rx=8), R(400, 640, 80, 400, rx=8),
        P("M120,640 L160,600 L200,640 Z"), P("M400,640 L440,600 L480,640 Z"),
    ]
    # holly sprig on the post
    def holly(x, y, rot):
        return G(P("M0,0 Q20,-18 40,-10 Q50,-30 70,-20 Q80,-40 100,-26 Q90,-5 100,10 Q80,8 70,22 Q55,8 40,20 Q25,8 0,0 Z",
                   sw=SWD - 2), x, y, 1.2, rot=rot)
    p += [holly(700, 640, 20), holly(690, 640, 160), C(680, 630, 16, sw=SWD - 2), C(705, 622, 16, sw=SWD - 2),
          C(700, 648, 16, sw=SWD - 2)]
    # music notes
    for nx, ny, ns in ((250, 330, 1.2), (360, 220, 1.0), (180, 450, 0.9)):
        p.append(G([E(0, 0, 24, 18, rot=-20), Ln("M22,-4 L22,-90 Q46,-80 54,-56", sw=SWD)], nx, ny, ns))
    r_ = [
        Ln("M-30,190 L-40,250 M-60,250 L-20,250 M30,190 L40,250 M20,250 L60,250", sw=SWD),
        P("M150,40 L330,-10 L300,60 L340,110 L170,110 Z"),                             # tail
        E(0, 30, 200, 170),                                                          # body
        E(-40, 70, 125, 110, sw=SWD),                                                # breast patch
        P("M60,-40 Q200,-20 220,80 Q170,130 80,100 Q40,40 60,-40 Z"),                 # wing
        Ln("M100,10 Q160,30 180,80 M90,50 Q140,70 150,100", sw=SWD - 3),
        C(-70, -150, 120),                                                           # head
        P("M-185,-160 L-250,-130 L-185,-115 Z", sw=SWD),                             # open beak (singing)
        P("M-185,-125 L-235,-112 L-185,-105 Z", sw=SWD - 2),
        eye(-110, -175, 1.0), cheek(-140, -120),
        eye(-30, -175, 1.0),
        beanie(-70, -150, 120, rot=-10),
        scarf(-60, -40, 105, tail=1),
    ]
    p.append(G(r_, 695, 280, 0.95))
    return page(p)


ITEMS = [
    ("Penguin in a Woolly Hat", penguin, "Stay cosy and warm!"),
    ("Polar Bear Hugs a Present", polar_bear, "Hugs are the warmest gift."),
    ("Owl on a Snowy Branch", owl, "Whoo loves Christmas? You do!"),
    ("Fox Curled Up in the Snow", fox, "Rest and dream sweet dreams."),
    ("Bunny Hops Through the Snow", bunny, "Hop into the holidays!"),
    ("Puppy in a Christmas Stocking", puppy, "The best gifts have four paws!"),
    ("Kitten Plays With a Bauble", kitten, "Be playful this Christmas!"),
    ("Moose Wears a Wreath", moose, "Wear your smile all season!"),
    ("Squirrel Shares an Acorn", squirrel, "Sharing makes hearts happy."),
    ("Robin Sings a Christmas Song", robin, "Sing a happy song!"),
]

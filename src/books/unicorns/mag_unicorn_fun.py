"""Unicorn Fun (10): one happy activity per page, all built from mag_common.unicorn()."""
import math
from lib import *
from mag_common import *


# ================================================================ helpers

def ground_line(y, x0=40, x1=960):
    return Ln(f"M{x0},{y} L{x1},{y}", sw=SW)


def pine(x, y, s=1.0):
    """Simple pine tree, base of trunk at (x, y)."""
    return G([R(-18, -60, 36, 60, rx=6),
              P("M-110,-50 L0,-190 L110,-50 Z"),
              P("M-90,-140 L0,-260 L90,-140 Z"),
              P("M-65,-225 L0,-320 L65,-225 Z")], x, y, s)


def big_tree(x, y, s=1.0):
    """Leafy tree with a cloud-shaped canopy; base of trunk at (x, y)."""
    canopy = [C(-110, -430, 95), C(0, -500, 115), C(110, -430, 95), C(-60, -360, 90), C(70, -360, 90)]
    return G([P("M-45,0 Q-30,-150 -35,-320 L35,-320 Q30,-150 45,0 Z"),
              Ln("M-10,-60 Q0,-120 -8,-180", sw=SWD - 2),
              *canopy,
              f'<ellipse cx="0" cy="-420" rx="150" ry="95" fill="#fff"/>',
              Ln("M-120,-450 Q-110,-470 -90,-470 M60,-480 Q80,-500 100,-490", sw=SWD - 2)], x, y, s)


def kitten(x, y, s=1.0, flip=False):
    """Small sitting kitten, base at (x, y), about 160 tall."""
    return G([P("M40,-20 Q100,-30 95,-90 Q90,-120 70,-110", sw=SWD),          # tail
              E(0, -50, 55, 50),                                             # body
              E(-20, -8, 20, 12, sw=SWD), E(20, -8, 20, 12, sw=SWD),          # paws
              P("M-48,-120 L-44,-175 L-12,-140 Z"), P("M48,-120 L44,-175 L12,-140 Z"),
              E(0, -120, 55, 46),
              eye(-20, -125, 0.7), eye(20, -125, 0.7),
              P("M-5,-110 L5,-110 L0,-104 Z", sw=4), w_mouth(0, -100, 7, sw=SWD - 3),
              cheek(-34, -104, 0.6), cheek(34, -104, 0.6)], x, y, s, flip=flip)


def bunny(x, y, s=1.0, flip=False):
    """Sitting bunny friend, base at (x, y), about 300 tall."""
    return G([C(-55, -30, 28),                                                 # tail
              E(0, -80, 75, 80),                                             # body
              E(-30, -10, 32, 16, sw=SWD), E(30, -10, 32, 16, sw=SWD),
              E(-30, -275, 22, 65, rot=-10), E(30, -275, 22, 65, rot=10),
              E(-30, -270, 9, 42, rot=-10, sw=SWD - 3), E(30, -270, 9, 42, rot=10, sw=SWD - 3),
              E(0, -185, 72, 64),
              eye(-26, -192, 0.85), eye(26, -192, 0.85),
              P("M-7,-172 L7,-172 L0,-164 Z", sw=4), w_mouth(0, -160, 9, sw=SWD - 3),
              cheek(-46, -166, 0.8), cheek(46, -166, 0.8)], x, y, s, flip=flip)


def teddy(x, y, s=1.0):
    """Sitting teddy bear, base at (x, y), about 260 tall."""
    return G([E(-55, -20, 34, 24), E(55, -20, 34, 24),                         # feet
              E(0, -80, 70, 72),
              E(0, -70, 38, 40, sw=SWD - 2),
              tube("M-55,-110 Q-95,-80 -90,-50", 34), tube("M55,-110 Q95,-80 90,-50", 34),
              C(-50, -225, 26), C(50, -225, 26), C(-50, -225, 12, sw=SWD - 3), C(50, -225, 12, sw=SWD - 3),
              C(0, -180, 64),
              E(0, -158, 28, 21, sw=SWD - 2), E(0, -166, 9, 6, fill=INK, sw=2),
              eye(-24, -192, 0.7), eye(24, -192, 0.7),
              smile(0, -150, 9, sw=SWD - 3)], x, y, s)


def balloon(x, y, s=1.0, tie_x=None, tie_y=None):
    """Balloon centre (x, y) with a curly string ending at (tie_x, tie_y)."""
    tx = x if tie_x is None else tie_x
    ty = y + 300 * s if tie_y is None else tie_y
    by = y + 85 * s
    mid = (by + ty) / 2
    return (Ln(f"M{x},{by + 14*s} Q{x - 40*s},{mid} {(x + tx)/2},{mid} T{tx},{ty}", sw=SWD - 2) +
            E(x, y, 62 * s, 80 * s) + P(f"M{x - 12*s},{by + 16*s} L{x},{by} L{x + 12*s},{by + 16*s} Z", sw=SWD - 3) +
            Ln(f"M{x - 32*s},{y - 40*s} Q{x - 40*s},{y - 10*s} {x - 30*s},{y + 15*s}", sw=SWD - 3))


def bunting(x0, x1, y, sag=60, n=7):
    out = [Ln(f"M{x0},{y} Q{(x0 + x1)/2},{y + 2*sag} {x1},{y}", sw=SWD)]
    for i in range(n):
        t = (i + 0.5) / n
        px = x0 + (x1 - x0) * t
        py = y + 4 * sag * t * (1 - t)
        out.append(P(f"M{px - 34},{py - 2} L{px + 34},{py - 2} L{px},{py + 62} Z", sw=SWD))
    return "".join(out)


def mini_flower(x, y, s=1.0):
    return G(["".join(C(16 * math.cos(math.radians(k * 72)), 16 * math.sin(math.radians(k * 72)), 13, sw=SWD - 2)
                      for k in range(5)), C(0, 0, 9, sw=SWD - 2)], x, y, s)


def heart_s(x, y, s=1.0):
    return heart(x, y, s)


# ================================================================ pages

def birthday():
    hat = G([P("M-60,0 L-10,-150 L40,0 Q-10,14 -60,0 Z"),
             Ln("M-48,-30 L22,-45 M-34,-72 L13,-82", sw=SWD - 2),
             C(-10, -156, 20)], -40, -108, 1.0, rot=-18)
    cake = G([
        R(-150, -190, 300, 190, rx=20),
        P("M-150,-150 Q-125,-115 -100,-150 Q-75,-115 -50,-150 Q-25,-115 0,-150 Q25,-115 50,-150 "
          "Q75,-115 100,-150 Q125,-115 150,-150 L150,-170 Q150,-190 130,-190 L-130,-190 Q-150,-190 -150,-170 Z", sw=SWD),
        R(-110, -330, 220, 140, rx=18),
        P("M-110,-295 Q-88,-265 -66,-295 Q-44,-265 -22,-295 Q0,-265 22,-295 Q44,-265 66,-295 "
          "Q88,-265 110,-295 L110,-312 Q110,-330 92,-330 L-92,-330 Q-110,-330 -110,-312 Z", sw=SWD),
        *[heart(x, -80, 0.7) for x in (-90, 0, 90)],
        *[C(x, -245, 12, sw=SWD - 2) for x in (-60, 0, 60)],
        *[R(cx - 11, -420, 22, 90, rx=6, sw=SWD) for cx in (-55, 0, 55)],
        *[P(f"M{cx},-470 Q{cx + 20},-440 {cx},-425 Q{cx - 20},-440 {cx},-470 Z", sw=SWD - 2) for cx in (-55, 0, 55)],
        E(0, 6, 175, 18),
    ], 790, 960)
    confetti = "".join([star(120, 1020, 18), C(300, 1040, 9, sw=SWD - 2), star(560, 1030, 16),
                        C(470, 1010, 8, sw=SWD - 2), C(650, 1040, 9, sw=SWD - 2), star(930, 1035, 15)])
    return page([
        bunting(40, 960, 120, 55, 8),
        balloon(110, 300, 0.9, 150, 965), balloon(230, 240, 0.9, 170, 965),
        ground_line(965),
        unicorn("stand", eyes="open", mouth="open", s=0.9, x=380, y=965, extra_head=hat),
        cake,
        confetti,
    ])


def ballet():
    curtain_l = P("M20,60 L230,60 Q200,260 170,420 Q150,600 200,780 Q120,790 20,800 Z")
    curtain_r = P("M980,60 L770,60 Q800,260 830,420 Q850,600 800,780 Q880,790 980,800 Z")
    valance = P("M20,40 L980,40 L980,140 Q920,190 860,140 Q800,190 740,140 Q680,190 620,140 Q560,190 500,140 "
                "Q440,190 380,140 Q320,190 260,140 Q200,190 140,140 Q80,190 20,140 Z")
    stage = [P("M20,900 L980,900 L980,1040 L20,1040 Z"), Ln("M20,940 L980,940", sw=SWD - 2),
             Ln("M180,940 L120,1040 M400,940 L380,1040 M600,940 L620,1040 M820,940 L880,1040", sw=SWD - 3)]
    def ruffle(y_top, y_bot, x0, x1, n):
        w = (x1 - x0) / n
        d = f"M{x0 + 10},{y_top} Q{(x0 + x1)/2},{y_top - 22} {x1 - 10},{y_top} L{x1},{y_bot} "
        for k in range(n):
            xa = x1 - k * w
            d += f"Q{xa - w/2},{y_bot + 34} {xa - w},{y_bot} "
        return P(d + "Z")
    tutu = ruffle(-190, -120, -215, 220, 8) + ruffle(-180, -150, -195, 200, 7)
    tutu2 = Ln("M-185,-176 Q0,-196 192,-176", sw=SWD - 3)
    bow = G([P("M0,0 L-40,-26 L-40,26 Z", sw=SWD), P("M0,0 L40,-26 L40,26 Z", sw=SWD), C(0, 0, 11, sw=SWD - 2)],
            -50, -112, 1.0, rot=-20)
    uni = G([unicorn("stand", eyes="closed", mouth="smile", extra_head=bow), tutu, tutu2], 470, 900, 0.95)
    notes = "".join([G([E(0, 0, 18, 13, rot=-20), Ln("M16,-4 L16,-62 Q34,-54 40,-36", sw=SWD)], 300, 360),
                     G([E(0, 0, 18, 13, rot=-20), Ln("M16,-4 L16,-62 Q34,-54 40,-36", sw=SWD)], 790, 330)])
    return page([
        curtain_l, curtain_r,
        Ln("M90,140 Q110,450 80,790 M910,140 Q890,450 920,790", sw=SWD - 2),
        valance,
        *stage,
        sparkle(330, 250, 26), sparkle(700, 230, 22), notes,
        uni,
    ])


def painter():
    beret = G([E(0, 0, 80, 32, rot=-12), C(-6, -32, 10, sw=SWD - 2)], -40, -112)
    easel = G([
        Ln("M0,-520 L-120,0 M0,-520 L120,0 M0,-520 L0,40", sw=SW),
        R(-210, -480, 420, 330, rx=10),
        # rainbow + heart on canvas
        P("M-140,-200 A140,140 0 0 1 140,-200 L105,-200 A105,105 0 0 0 -105,-200 Z", sw=SWD),
        P("M-105,-200 A105,105 0 0 1 105,-200 L70,-200 A70,70 0 0 0 -70,-200 Z", sw=SWD),
        heart(0, -360, 1.6),
        R(-230, -150, 460, 34, rx=8),
    ], 760, 960)
    brush = G([Ln("M0,0 L120,-70", sw=14), R(110, -95, 40, 26, rx=6, sw=SWD, rot=-30),
               P("M140,-100 Q175,-125 185,-110 Q170,-90 152,-82 Z", sw=SWD - 2)], 0, 0)
    palette = G([P("M-120,0 Q-130,-70 -40,-80 Q60,-90 110,-40 Q130,-10 90,10 Q60,20 70,40 Q40,70 -60,60 Q-120,50 -120,0 Z"),
                 C(-70, -30, 18, sw=SWD - 2), C(-15, -45, 18, sw=SWD - 2), C(40, -35, 18, sw=SWD - 2),
                 E(50, 25, 22, 14, sw=SWD - 2)], 260, 1020)
    cans = [R(400, 960, 70, 70, rx=10), E(435, 962, 35, 10, sw=SWD - 2), R(490, 975, 60, 55, rx=10)]
    uni = unicorn("stand", eyes="open", mouth="smile", s=0.85, x=300, y=960, extra_head=beret)
    brush_g = G(brush, 300 + 0.85 * (190 + 140), 960 + 0.85 * (-190 - 245 + 80), 0.85)
    return page([
        sun(140, 140, 50),
        cloud(480, 150, 0.8),
        ground_line(960),
        easel,
        uni, brush_g,
        palette, *cans,
        heart(600, 1060, 0.7),
    ])


def skating():
    pond = E(500, 1000, 470, 110)
    shine = Ln("M200,980 L300,960 M650,1040 L780,1015 M420,1050 L470,1040", sw=SWD - 2)
    hills = Ln("M30,720 Q250,610 480,700 Q700,600 970,690", sw=SW)
    trees = [pine(120, 820, 0.9), pine(860, 820, 1.0), pine(250, 760, 0.6)]
    scarf = G([P("M100,-345 Q160,-375 230,-355 L238,-318 Q165,-338 108,-308 Z"),
               P("M120,-320 L95,-215 L140,-210 L150,-318 Z"),
               Ln("M100,-230 L135,-227 M104,-255 L138,-251", sw=SWD - 3)], 0, 0)
    blades = "".join(Ln(f"M{x0},{14} L{x0 + 80},{14} Q{x0 + 100},{14} {x0 + 96},{-6}", sw=SWD)
                     + Ln(f"M{x0 + 20},0 L{x0 + 20},14 M{x0 + 56},0 L{x0 + 56},14", sw=SWD - 3)
                     for x0 in (-165, 68))
    uni = G([unicorn("stand", eyes="open", mouth="smile"), scarf, blades], 450, 960, 0.82, rot=-4)
    flakes = "".join(sparkle(x, y, r) for x, y, r in [(160, 240, 20), (420, 150, 18), (720, 220, 22), (900, 400, 18),
                                                      (330, 420, 16)])
    return page([
        hills, *trees,
        cloud(640, 150, 0.8),
        pond, shine,
        uni,
        flakes,
    ])


def sundae():
    awning = [P("M30,60 L970,60 L970,170 L30,170 Z")]
    for i in range(8):
        x = 30 + i * 117.5
        awning.append(P(f"M{x},170 Q{x + 58},235 {x + 117.5},170 Z", sw=SWD))
        if i:
            awning.append(Ln(f"M{x},60 L{x},170", sw=SWD))
    table = [P("M500,880 L960,880 L960,910 L500,910 Z"), R(710, 910, 40, 160, rx=8), E(730, 1075, 120, 18)]
    glass = G([P("M-120,-200 Q-110,-60 -30,-30 L-20,40 L-90,60 L90,60 L20,40 L30,-30 Q110,-60 120,-200 Z"),
               Ln("M-110,-150 Q0,-130 110,-150", sw=SWD - 2),
               C(-70, -260, 70), C(70, -260, 70), C(0, -330, 75),
               P("M-130,-225 Q-110,-190 -90,-215 Q-70,-185 -50,-212 L-50,-235 L-130,-235 Z", sw=SWD - 2),
               P("M50,-212 Q70,-185 90,-215 Q110,-190 130,-225 L130,-235 L50,-235 Z", sw=SWD - 2),
               P("M-60,-400 Q-70,-450 -20,-450 Q-10,-500 30,-480 Q75,-470 55,-420 Q80,-400 60,-390 Q0,-375 -60,-400 Z"),
               C(10, -510, 26), Ln("M15,-534 Q30,-575 55,-585", sw=SWD),
               R(-140, -470, 40, 140, rx=8, rot=-20, sw=SWD), Ln("M-155,-440 L-118,-438 M-150,-400 L-112,-398", sw=SWD - 3),
               *[sparkle(x, y, 10, sw=4) for x, y in [(-30, -320), (40, -340), (-80, -250), (80, -260)]],
               ], 0, 0)
    spoon = Ln("M0,0 L-80,40", sw=12) + E(-100, 52, 28, 16, rot=-28)
    return page([
        *awning,
        *table,
        G(glass, 690, 840, 0.8),
        unicorn("stand", eyes="open", mouth="open", s=0.92, x=210, y=1075),
        bunny(895, 880, 0.85, flip=True),
        G(spoon, 850, 790, 0.9),
    ])


def bookworm():
    glasses = (C(58, 8, 34, fill="none", sw=SWD - 1) + Ln("M24,4 Q0,-10 -20,-6", sw=SWD - 2) +
               Ln("M92,4 Q115,0 128,6", sw=SWD - 2))
    book = G([P("M0,0 Q-90,-40 -180,-10 L-170,-150 Q-90,-180 0,-140 Z"),
              P("M0,0 Q90,-40 180,-10 L170,-150 Q90,-180 0,-140 Z"),
              Ln("M0,0 L0,-140", sw=SWD),
              Ln("M-150,-120 Q-90,-140 -30,-115 M-150,-90 Q-90,-110 -30,-85 M-150,-60 Q-90,-80 -30,-55 "
                 "M30,-115 Q90,-140 150,-120 M30,-85 Q90,-110 150,-90 M30,-55 Q90,-80 150,-60", sw=SWD - 4)], 0, 0)
    stack = [R(760, 930, 200, 50, rx=8), R(775, 880, 170, 50, rx=8), R(765, 830, 185, 50, rx=8),
             Ln("M790,930 L790,980 M800,880 L800,930 M790,830 L790,880", sw=SWD - 3),
             heart(855, 905, 0.5), star(860, 955, 14), C(860, 855, 10, sw=SWD - 3)]
    return page([
        big_tree(200, 980, 1.25),
        cloud(780, 170, 0.9), sun(560, 140, 45),
        Ln("M30,980 Q500,960 970,980", sw=SW),
        unicorn("lie", eyes="open", mouth="smile", s=0.95, x=360, y=980, extra_head=glasses),
        G(book, 640, 955, 0.95),
        *stack,
        butterfly(860, 580, 0.9), mini_flower(110, 1050), mini_flower(520, 1060), grass(300, 1060), grass(700, 1055),
    ])


def gardener():
    hat = G([E(0, 0, 135, 24, rot=-10), P("M-50,-8 Q-48,-62 0,-64 Q48,-62 50,-12 Z"),
             Ln("M-50,-22 Q0,-34 50,-26", sw=SWD + 2), mini_flower(38, -30, 0.7)], -70, -96)
    fence = []
    for x in range(40, 960, 92):
        fence.append(P(f"M{x},760 L{x},560 L{x + 30},525 L{x + 60},560 L{x + 60},760 Z", sw=SWD))
    fence.insert(0, R(30, 590, 940, 30, rx=6, sw=SWD))
    fence.insert(0, R(30, 690, 940, 30, rx=6, sw=SWD))
    bed = [R(560, 880, 400, 90, rx=14), Ln("M560,915 L960,915", sw=SWD - 3)]
    flowers = [tulip(620, 880, 1.0), flower(720, 880, 0.9, stem=110), tulip(820, 880, 1.1), flower(910, 880, 0.85, stem=90)]
    can = G([P("M-70,-60 L70,-60 L60,60 L-60,60 Z"),
             P("M60,-30 L170,-90 L180,-72 L70,0 Z", sw=SWD),
             E(184, -88, 22, 12, rot=-30, sw=SWD),
             P("M-60,-60 Q0,-150 60,-60", fill="none", sw=SW),
             heart(0, 0, 0.8)], 0, 0, 1.0, rot=20)
    drops = "".join(P(f"M{x},{y - 18} Q{x + 12},{y} {x},{y + 8} Q{x - 12},{y} {x},{y - 18} Z", sw=SWD - 3)
                    for x, y in [(710, 690), (745, 730), (690, 760), (770, 790)])
    return page([
        sun(860, 150, 55), cloud(300, 170, 0.9),
        *fence,
        Ln("M30,970 L970,970", sw=SW),
        unicorn("stand", eyes="open", mouth="smile", s=0.82, x=260, y=970, extra_head=hat),
        *bed, *flowers,
        G(can, 600, 640, 0.75), drops,
        mini_flower(80, 1050), grass(200, 1050), mini_flower(450, 1055),
    ])


def pool_party():
    deck = [Ln("M30,560 L970,560", sw=SW)]
    for x in range(30, 970, 94):
        deck.append(R(x, 560, 94, 50, sw=SWD - 2))
    ladder = [Ln("M820,470 L820,690 M880,470 L880,690", sw=SW), Ln("M820,540 L880,540 M820,640 L880,640", sw=SWD),
              f'<rect x="805" y="600" width="90" height="120" fill="#fff"/>']
    parasol = [Ln("M190,560 L205,190", sw=SW + 4),
               P("M20,240 Q200,60 390,225 Q345,245 297,233 Q250,255 203,233 Q155,255 108,233 Q65,255 20,240 Z"),
               Ln("M205,152 Q160,180 108,233 M205,152 Q250,180 297,233", sw=SWD - 2)]
    ball = G([C(0, 0, 66), Ln("M0,-66 Q-38,0 0,66 M0,-66 Q38,0 0,66 M-66,0 Q0,-20 66,0", sw=SWD - 2)], 820, 820)
    ring_back = P("M-270,-110 Q-270,-185 0,-185 Q270,-185 270,-110 L205,-110 Q205,-140 0,-140 Q-205,-140 -205,-110 Z")
    water_fill = '<rect x="-400" y="-110" width="800" height="300" fill="#fff"/>'
    ring_front = [P("M-270,-110 Q-270,-35 0,-35 Q270,-35 270,-110 L205,-110 Q205,-80 0,-80 Q-205,-80 -205,-110 Z"),
                  Ln("M-175,-74 L-160,-42 M-60,-80 L-55,-36 M60,-80 L64,-37 M175,-76 L190,-46", sw=SWD - 1)]
    ripples = Ln("M-390,-60 Q-360,-80 -330,-60 Q-300,-40 -275,-60 M275,-60 Q300,-80 330,-60 Q360,-40 390,-60 "
                 "M-220,10 Q-180,-10 -140,10 Q-100,30 -60,10 M40,10 Q80,-10 120,10 Q160,30 200,10", sw=SWD - 1)
    floaty = G([ring_back, G(unicorn("sit", eyes="open", mouth="open"), 20, 40), water_fill, *ring_front, ripples],
               460, 900, 1.0)
    waves_in = Ln("M80,700 Q110,685 140,700 Q170,715 200,700 M540,690 Q570,675 600,690 Q630,705 660,690 "
                  "M120,1040 Q150,1025 180,1040 Q210,1055 240,1040 M700,1050 Q730,1035 760,1050 Q790,1065 820,1050",
                  sw=SWD - 2)
    return page([
        sun(820, 150, 55), cloud(560, 170, 0.8),
        *parasol, *deck,
        waves_in,
        floaty,
        ball,
    ])


def picnic():
    hill = Ln("M30,640 Q300,540 560,620 Q760,560 970,620", sw=SW)
    blanket = [P("M120,900 L880,900 L960,1080 L40,1080 Z")]
    for i in range(1, 6):
        x0 = 120 + i * 760 / 6
        x1 = 40 + i * 920 / 6
        blanket.append(Ln(f"M{x0:.0f},900 L{x1:.0f},1080", sw=SWD - 3))
    for y, (xa, xb) in [(960, (93, 907)), (1020, (67, 933))]:
        blanket.append(Ln(f"M{xa},{y} L{xb},{y}", sw=SWD - 3))
    basket = G([P("M-90,-40 Q0,-150 90,-40", fill="none", sw=SW + 2),
                P("M-100,-40 L100,-40 L85,60 L-85,60 Z"),
                Ln("M-95,-5 L95,-5 M-90,28 L90,28 M-40,-40 L-36,60 M10,-40 L10,60 M60,-40 L56,60", sw=SWD - 3)], 0, 0)
    apple = G([C(0, 0, 30), Ln("M0,-28 L4,-46", sw=SWD), P("M4,-40 Q24,-56 34,-40 Q20,-30 4,-40 Z", sw=SWD - 3)], 0, 0)
    sandwich = P("M-50,20 L50,20 L0,-50 Z") + Ln("M-38,8 L38,8", sw=SWD - 3)
    return page([
        sun(140, 150, 50), cloud(620, 160, 0.85),
        hill,
        big_tree(860, 650, 0.9),
        *blanket,
        unicorn("sit", eyes="open", mouth="smile", s=0.8, x=280, y=990),
        G(basket, 560, 970, 0.95),
        teddy(720, 1000, 0.75),
        kitten(870, 1020, 1.0, flip=True),
        G(apple, 450, 1040), G(sandwich, 640, 1050, 0.8),
    ])


def hero():
    # mask with eye hole (evenodd) over the eye at head coords (58, 8)
    mask = (f'<path d="M0,-12 Q50,-30 112,-14 Q120,12 104,32 Q55,40 6,30 Q-6,10 0,-12 Z '
            f'M58,-12 Q78,-12 78,8 Q78,28 58,28 Q38,28 38,8 Q38,-12 58,-12 Z" fill="#fff" fill-rule="evenodd" '
            f'stroke="#000" stroke-width="{SWD}" stroke-linejoin="round"/>'
            + P("M2,0 Q-30,-14 -42,6 Q-30,18 2,12 Z", sw=SWD - 2) + eye(58, 8, 1.2))
    cape = P("M120,-330 Q0,-360 -120,-300 Q-260,-260 -330,-120 Q-300,-110 -280,-130 Q-260,-100 -230,-125 "
             "Q-200,-95 -170,-120 Q-110,-200 60,-250 Z")
    tree = G([P("M-50,0 Q-35,-200 -40,-380 L40,-380 Q35,-200 50,0 Z"),
              P("M-30,-300 Q-120,-330 -230,-310 L-235,-280 Q-120,-295 -30,-260 Z"),
              C(-90, -520, 100), C(30, -580, 120), C(120, -480, 95), C(-20, -430, 90),
              f'<ellipse cx="20" cy="-500" rx="140" ry="90" fill="#fff"/>',
              Ln("M-60,-540 Q-40,-560 -20,-555 M60,-510 Q80,-530 100,-520", sw=SWD - 2)], 0, 0)
    return page([
        cloud(220, 170, 0.85), sun(480, 130, 45),
        G(tree, 840, 980, 1.0),
        kitten(650, 690, 0.9, flip=True),
        Ln("M30,980 L970,980", sw=SW),
        G([cape, unicorn("stand", eyes="open", mouth="open", extra_head=mask)], 300, 980, 0.85),
        sparkle(500, 380, 24), sparkle(120, 420, 20), heart(560, 560, 0.9),
        mini_flower(90, 1050), grass(560, 1050), mini_flower(780, 1055),
    ])


ITEMS = [
    ("Birthday Unicorn and the Cake", birthday, "Every day is worth celebrating!"),
    ("Ballet Unicorn Twirls", ballet, "Keep dancing and smiling!"),
    ("Painter Unicorn Makes Art", painter, "Your ideas are wonderful!"),
    ("Skating Unicorn on the Ice", skating, "Try new things and have fun!"),
    ("Sundae Unicorn Shares a Treat", sundae, "Sharing is caring!"),
    ("Bookworm Unicorn Reads a Story", bookworm, "Reading takes you anywhere!"),
    ("Gardener Unicorn Grows Flowers", gardener, "Little by little, you grow too!"),
    ("Pool Party Unicorn", pool_party, "Keep going, you can do it!"),
    ("Picnic Unicorn and Friends", picnic, "Friends make everything better!"),
    ("Hero Unicorn Saves the Day", hero, "Being kind makes you a hero!"),
]

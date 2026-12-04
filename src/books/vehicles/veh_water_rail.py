"""Boats and Trains (10): side-view vehicles with friendly animal drivers.

House rules (see veh_common): no faces on vehicles (above all no face on a
train front), animal drivers in windows/cabs, big easy shapes, no text.
"""
from lib import *
from veh_common import *


# ================================================================ helpers

def water(y, x0=30, x1=970, depth=200, amp=16, n=8):
    """Filled water band (covers boat bottoms) with a wavy top line and a few
    little wave marks underneath."""
    step = (x1 - x0) / n
    d = f"M{x0},{y}"
    for i in range(n):
        d += f" q{step/4:.1f},{-amp} {step/2:.1f},0 q{step/4:.1f},{amp} {step/2:.1f},0"
    fill = d + f" L{x1},{y + depth} L{x0},{y + depth} Z"
    out = [f'<path d="{fill}" fill="#fff" stroke="none"/>', Ln(d, sw=SW)]
    return "".join(out)


def ripple(x, y, s=1.0):
    return G(Ln("M-50,0 q12,-14 25,0 q12,14 25,0 q12,-14 25,0 q12,14 25,0", sw=SWD), x, y, s)


def fish(x, y, s=1.0, flip=False):
    return G([P("M40,0 L80,-30 L76,30 Z", sw=SWD),
              E(0, 0, 55, 36, sw=SWD),
              Ln("M18,-30 Q30,0 18,30", sw=SWD - 3),
              eye(-28, -6, 0.6), smile(-42, 12, 8, sw=SWD - 4)], x, y, s, flip=flip)


def gull(x, y, s=1.0):
    return G(Ln("M-40,0 Q-20,-24 0,0 Q20,-24 40,0", sw=SWD), x, y, s)


def tube(d, w):
    """Outlined tube along a path (arms, paddle shaft)."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, r=17):
    return C(x, y, r, sw=SWD)


def lighthouse(x, y, s=1.0):
    """Striped lighthouse on a rock; (x, y) = base of the rock."""
    return G([
        Ln("M-34,-395 L-90,-430 M34,-395 L90,-430 M-38,-365 L-100,-365 M38,-365 L100,-365", sw=SWD),
        P("M-50,-40 L-34,-300 L34,-300 L50,-40 Z"),
        Ln("M-45,-120 L45,-120 M-41,-185 L41,-185 M-38,-240 L38,-240", sw=SWD),
        R(-30, -380, 60, 70, rx=8, sw=SWD), R(-14, -366, 28, 40, rx=6, sw=SWD - 3),
        R(-58, -318, 116, 24, rx=8, sw=SWD),
        P("M-44,-378 L0,-430 L44,-378 Z", sw=SWD),
        P("M-130,10 Q-125,-45 -60,-45 Q-10,-80 50,-50 Q120,-55 130,10 Z"),
        R(-14, -96, 28, 56, rx=12, sw=SWD - 2),
    ], x, y, s)


def buoy(x, y, s=1.0):
    """Floating marker buoy with a light cage; (x, y) = water line."""
    return G([
        Ln("M-26,-110 L-12,-168 M26,-110 L12,-168 M-16,-168 L16,-168", sw=SWD),
        C(0, -182, 15, sw=SWD),
        Ln("M-30,-196 L-48,-212 M30,-196 L48,-212 M0,-204 L0,-226", sw=SWD - 2),
        P("M-58,0 L-36,-112 L36,-112 L58,0 Z"),
        Ln("M-47,-56 L47,-56", sw=SWD),
        E(0, 0, 72, 20),
        Ln("M-120,16 q14,-14 28,0 q14,14 28,0 M92,16 q14,-14 28,0 q14,14 28,0", sw=SWD),
    ], x, y, s)


def palm_island(x, y, s=1.0):
    """Small sandy island with one palm tree; (x, y) = water line, centre."""
    fronds = []
    for rot in (-150, -110, -60, -20, 15):
        fronds.append(G(P("M0,0 Q50,-42 120,-12 Q96,-6 84,8 Q60,-6 46,10 Q24,-4 0,0 Z", sw=SWD),
                        28, -232, 1, rot=rot + 90 - 90))
    return G([
        P("M-14,-40 Q-10,-140 18,-230 L40,-226 Q16,-140 16,-40 Z", sw=SWD),
        Ln("M-8,-90 L14,-86 M-2,-140 L22,-136 M8,-185 L30,-182", sw=SWD - 3),
    ] + fronds + [
        C(20, -222, 13, sw=SWD - 2), C(42, -216, 13, sw=SWD - 2),
        P("M-150,0 Q-90,-62 0,-58 Q90,-62 150,0 Z"),
        Ln("M-90,-18 q8,-8 16,0 M40,-26 q8,-8 16,0", sw=SWD - 3),
    ], x, y, s)


def pier(x, y, w=340):
    """Wooden harbour pier from the left: plank deck on posts; (x, y) = deck top-left."""
    out = []
    for px in range(int(x + 30), int(x + w - 20), 105):
        out.append(R(px, y + 30, 30, 150, rx=6))
        out.append(Ln(f"M{px - 26},{y + 150} q10,-10 20,0 M{px + 36},{y + 150} q10,-10 20,0", sw=SWD - 2))
    out.append(R(x, y, w, 36, rx=8))
    for pxl in range(int(x + 60), int(x + w), 60):
        out.append(Ln(f"M{pxl},{y + 6} L{pxl},{y + 30}", sw=SWD - 3))
    bx = x + w - 60
    out += [R(bx, y - 44, 34, 46, rx=8, sw=SWD), E(bx + 17, y - 46, 26, 10, sw=SWD),
            Ln(f"M{bx + 34},{y - 28} Q{bx + 120},{y - 10} {bx + 170},{y - 100}", sw=SWD)]
    return "".join(out)


def jumping_fish(x, y, s=1.0):
    """Fish leaping out of the water in an arc with a splash; (x, y) = splash point."""
    return G([
        Ln("M-140,0 Q-120,-150 -40,-190", sw=SWD - 3),
        Ln("M-150,-30 Q-140,-120 -90,-170", sw=0.1),
        G(fish(0, 0, 0.95), -20, -190, 1, rot=-30),
        drop(-150, -20, 0.7, -40), drop(-110, -50, 0.55, -10), drop(-185, -40, 0.5, -60),
        E(-150, 6, 70, 16, sw=SWD),
    ], x, y, s)


def drop(x, y, s=1.0, rot=0):
    """Round water droplet with its tip at the top (rotate to aim it)."""
    return G(P("M0,-46 C14,-22 26,-6 26,10 A26,26 0 0,1 -26,10 C-26,-6 -14,-22 0,-46 Z", sw=SWD),
             x, y, s, rot)


def small_car(x, y, s=1.0, flip=False):
    """Tiny car for the ferry deck; (x, y) = road level, centre."""
    return G([P("M-80,-22 Q-82,-50 -50,-52 L-30,-52 Q-15,-82 15,-82 Q40,-82 52,-52 Q80,-50 82,-22 Z", sw=SWD),
              P("M-22,-55 Q-12,-74 4,-74 L4,-55 Z", sw=SWD - 3),
              P("M14,-55 L14,-74 Q32,-74 40,-55 Z", sw=SWD - 3),
              wheel(-46, -18, 20), wheel(46, -18, 20)], x, y, s, flip=flip)


# ============================================================ illustrations

def sailboat():
    """Sailboat with two big triangle sails; bunny sailor on deck."""
    return page([
        sun(140, 200, 55), cloud(760, 210, 0.85),
        lighthouse(890, 800, 0.62),
        G([
        # sails and mast
        P("M520,170 Q640,380 820,650 L520,650 Z"),
        Ln("M520,400 Q600,470 650,520", sw=0.1),
        star(640, 540, 36),
        P("M478,220 Q380,420 230,650 L478,650 Z"),
        heart(410, 520, 1.3),
        R(487, 150, 26, 530, rx=10),
        P("M500,105 L590,128 L500,152 Z", sw=SWD),
        Ln("M500,100 L500,152", sw=SWD),
        # sailor
        driver("bunny", 320, 630, 1.05, hat="cap"),
        # hull
        P("M110,672 L890,672 Q860,770 770,830 L240,830 Q150,770 110,672 Z"),
        Ln("M128,715 L872,715", sw=SWD),
        C(320, 770, 22, sw=SWD), C(500, 770, 22, sw=SWD), C(680, 770, 22, sw=SWD),
        ], -70, 0),
        water(800, depth=240),
        ripple(200, 900), ripple(520, 960, 1.2), ripple(820, 900),
    ])


def tugboat():
    """Little tugboat pulling a big ship with a rope; dog captain."""
    ship = [
        # big ship behind on the left
        R(120, 300, 70, 110, rx=10), R(112, 300, 86, 26, rx=8),
        R(70, 400, 260, 170, rx=16),
        window(95, 430, 60, 50, rx=12), window(175, 430, 60, 50, rx=12), window(255, 430, 50, 50, rx=12),
        P("M30,560 L560,560 Q560,660 500,740 L80,740 Q40,660 30,560 Z"),
        Ln("M40,600 L555,600", sw=SWD),
        C(140, 660, 20, sw=SWD), C(240, 660, 20, sw=SWD), C(340, 660, 20, sw=SWD), C(440, 660, 20, sw=SWD),
    ]
    tug = [
        puff(640, 430, 1.0), puff(700, 370, 0.8),
        R(630, 470, 56, 150, rx=10), Ln("M630,505 L686,505 M630,530 L686,530", sw=SWD),
        R(705, 470, 190, 170, rx=18),
        window(725, 495, 150, 110, rx=18),
        driver("dog", 800, 560, 0.62, hat="cap"),
        R(692, 450, 216, 32, rx=12),
        P("M600,630 L965,630 Q955,720 890,780 L650,780 Q600,720 600,630 Z"),
        Ln("M612,668 L958,668", sw=SWD),
        # tyre fenders
        C(700, 712, 26, sw=SWD), C(700, 712, 11, sw=SWD - 3),
        C(790, 716, 26, sw=SWD), C(790, 716, 11, sw=SWD - 3),
        C(880, 712, 26, sw=SWD), C(880, 712, 11, sw=SWD - 3),
    ]
    rope = [tube("M552,590 Q650,690 742,652", 14),
            Ln("M590,622 l10,10 M625,648 l10,10 M662,662 l10,10 M700,664 l10,10", sw=4),
            C(552, 590, 14, sw=SWD), C(742, 652, 14, sw=SWD)]
    return page([G([cloud(830, 230, 0.8), sun(470, 210, 45)] + ship + rope + [G(tug, 130, 0)] +
                   [water(745, x1=1100, depth=260), buoy(330, 900, 0.85),
                    ripple(640, 870), ripple(880, 930, 1.2), ripple(120, 960)], 14, 60, 0.88)])


def submarine():
    """Submarine with periscope and portholes; cat captain at the big window."""
    return page([
        waves(130, amp=16, sw=SWD),
        # sea floor
        Ln("M30,960 Q250,930 500,955 Q760,980 970,950", sw=SW),
        seaweed(110, 955, 1.1, 260), seaweed(170, 950, 0.9, 200), seaweed(880, 955, 1.0, 240),
        rock(320, 958, 1.0), shell(620, 960, 0.9), shell(760, 965, 0.7, 15),
        # periscope and tower (behind body)
        R(452, 210, 26, 160, rx=8), R(452, 200, 92, 34, rx=12), C(530, 217, 9, sw=SWD - 3),
        P("M390,450 L410,330 Q414,312 432,312 L560,312 Q578,312 582,330 L602,450 Z"),
        # tail fins and propeller
        P("M190,460 L120,390 L160,390 L250,470 Z"), P("M190,650 L120,720 L160,720 L250,640 Z"),
        E(115, 555, 22, 70, sw=SWD), C(140, 555, 18, sw=SWD),
        # body
        R(150, 430, 700, 250, rx=125),
        Ln("M210,500 Q500,470 790,500", sw=SWD),
        # portholes
        C(305, 570, 40), C(305, 570, 24, sw=SWD - 3),
        C(690, 570, 40), C(690, 570, 24, sw=SWD - 3),
        C(497, 568, 82),
        driver("cat", 497, 580, 0.68),
        headlight(830, 560, 20),
        Ln("M858,540 L920,510 M862,565 L935,565 M858,590 L920,620", sw=SWD),
        # bubbles and fish
        bubble(80, 470, 16), bubble(60, 400, 22), bubble(90, 320, 14),
        fish(830, 790, 0.85, flip=False), fish(250, 820, 0.7, flip=True),
        bubble(770, 760, 12), bubble(745, 720, 9),
    ])


def cargo_ship():
    """Cargo ship carrying stacks of containers; panda captain on the bridge."""
    items = [sun(870, 170, 50), gull(430, 170, 1.4), gull(560, 230, 1.1), gull(680, 150, 1.25),
             gull(330, 260, 0.9), gull(760, 900, 1.2), gull(420, 960, 1.0)]
    # funnel and bridge
    items += [R(125, 290, 64, 90, rx=10), Ln("M125,320 L189,320", sw=SWD), puff(150, 250, 0.7)]
    items += [R(80, 370, 170, 240, rx=16), window(100, 395, 130, 95, rx=18),
              driver("panda", 165, 455, 0.58, hat="cap"),
              window(100, 515, 55, 50, rx=10), window(175, 515, 55, 50, rx=10)]
    # containers: (x, levels)
    cols = [(275, 2), (405, 3), (535, 3), (665, 2), (795, 1)]
    for x, lv in cols:
        for i in range(lv):
            y = 520 - i * 85
            items.append(R(x, y, 122, 82, rx=8, sw=SWD + 1))
            items.append(Ln(f"M{x+30},{y+14} L{x+30},{y+68} M{x+61},{y+14} L{x+61},{y+68} "
                            f"M{x+92},{y+14} L{x+92},{y+68}", sw=SWD - 3))
    items += [
        P("M40,600 L880,600 L960,560 Q945,700 890,790 L110,790 Q60,700 40,600 Z"),
        Ln("M55,640 L935,640", sw=SWD),
        C(830, 700, 24, sw=SWD), C(830, 700, 10, sw=SWD - 3),
        water(765, depth=220), ripple(230, 880), ripple(560, 930, 1.2), ripple(850, 880),
    ]
    return page(items)


def canoe():
    """Bear paddling a canoe down a river between grassy banks."""
    return page([
        cloud(250, 220, 0.8), sun(560, 190, 48),
        # far bank
        Ln("M30,520 Q250,480 500,515 Q750,550 970,505", sw=SW),
        tree(130, 515, 0.7), tree(850, 520, 0.8), bush(380, 512, 0.6),
        # bear (behind canoe)
        E(470, 610, 80, 82),
        E(470, 630, 46, 44, sw=SWD - 2),
        driver("bear", 465, 505, 0.85),
        # canoe
        P("M120,640 Q140,690 180,715 Q500,790 820,715 Q860,690 880,640 Q500,700 120,640 Z"),
        Ln("M190,690 Q500,750 810,690", sw=SWD),
        # paddle and arms
        tube("M600,430 L688,760", 10),
        tube("M520,575 Q570,560 610,470", 26), tube("M525,620 Q590,640 640,608", 26),
        hand(612, 470, 20), hand(642, 605, 20),
        water(740, depth=260, amp=14),
        E(700, 790, 28, 62, rot=-17, sw=SWD),
        ripple(640, 820, 0.8), ripple(780, 820, 0.8),
        # reeds and a duck
        Ln("M90,1000 L90,850 M120,1000 L130,870 M60,1000 L50,880", sw=SWD),
        E(90, 840, 12, 34, sw=SWD), E(130, 862, 11, 30, sw=SWD, rot=10),
        G([P("M-50,0 Q-50,-40 0,-36 Q10,-80 40,-70 Q60,-64 58,-46 L80,-40 L56,-32 Q50,-10 50,0 Q0,22 -50,0 Z", sw=SWD),
           eye(35, -56, 0.5), Ln("M-20,-14 Q0,-2 20,-14", sw=SWD - 3)], 850, 960, 1.0),
        jumping_fish(610, 1010, 1.2)
    ])


def speedboat():
    """Speedboat zooming past a palm island, with spray and a curling wake; fox driver."""
    return page([G([
        cloud(250, 250, 0.8), sun(470, 220, 45),
        Ln("M30,420 L980,420", sw=SWD),
        palm_island(720, 420, 0.95),
        driver("fox", 430, 548, 0.92, hat="helmet"),
        # outboard motor
        R(115, 500, 75, 220, rx=18), Ln("M115,550 L190,550", sw=SWD),
        # hull
        P("M170,570 L700,570 Q840,568 920,490 Q910,680 820,765 L230,765 Q170,735 170,570 Z"),
        Ln("M190,640 L900,610", sw=SWD),
        star(340, 705, 28), star(600, 705, 28),
        # windscreen
        P("M555,570 L630,455 L675,455 L620,570 Z", sw=SWD),
        water(750, x0=-60, x1=1040, depth=260, amp=14),
        # curling wake wave behind the boat
        P("M180,760 L-50,760 Q-62,712 -20,700 Q-18,652 30,650 Q50,610 95,625 "
          "Q140,618 150,665 Q185,680 180,760 Z"),
        Ln("M20,700 Q10,670 40,666 Q62,666 58,686", sw=SWD - 2),
        Ln("M90,690 Q84,660 110,658 Q128,660 124,676", sw=SWD - 2),
        # spray droplets flying up and away
        drop(-10, 560, 1.15, -40), drop(55, 520, 0.95, -20), drop(-60, 620, 0.85, -60),
        P("M800,760 Q915,740 955,650 Q985,750 905,795 Z", sw=SWD),
        drop(985, 600, 1.1, 40), drop(950, 520, 0.9, 20), drop(1030, 660, 0.8, 60),
        ripple(250, 850), ripple(460, 870, 0.9), ripple(780, 880), ripple(600, 960, 1.2), ripple(300, 960),
    ], 70, 40, 0.85)])


def ferry():
    """Ferry with cars on its open deck; mouse captain on the bridge."""
    return page([
        cloud(170, 220, 0.8), cloud(850, 200, 0.7),
        # funnel and bridge
        R(300, 290, 76, 110, rx=12), Ln("M300,325 L376,325", sw=SWD), puff(325, 250, 0.7),
        R(560, 300, 210, 120, rx=18), window(580, 318, 170, 84, rx=16),
        driver("mouse", 665, 368, 0.5, hat="cap"),
        # passenger deck
        R(130, 410, 700, 150, rx=24),
        C(220, 485, 28, sw=SWD), C(320, 485, 28, sw=SWD), C(420, 485, 28, sw=SWD),
        C(520, 485, 28, sw=SWD), C(620, 485, 28, sw=SWD), C(720, 485, 28, sw=SWD),
        # hull with open car deck
        P("M50,560 L950,560 L890,800 L110,800 Z"),
        R(120, 595, 690, 130, rx=20),
        small_car(250, 718, 1.0), small_car(450, 718, 1.0, flip=True), small_car(650, 718, 1.0),
        Ln("M100,760 L900,760", sw=SWD),
        water(780, depth=260), pier(20, 870, 380), ripple(560, 920), ripple(820, 980, 1.2), ripple(880, 880)
    ])


def steam_train():
    """Steam train puffing smoke, with cab and coal tender; pig driver. No face!"""
    rl = 880
    return page([
        sun(830, 170, 50),
        Ln("M30,700 Q250,640 500,690 Q760,740 970,680", sw=SWD),
        # smoke
        puff(625, 345, 0.9), puff(500, 280, 1.15), puff(340, 225, 1.3), cloud(160, 300, 0.6),
        # tender
        P("M30,440 Q45,395 85,410 Q110,370 145,400 Q175,375 200,412 Q215,420 215,440 Z", sw=SWD),
        C(80, 420, 9, sw=SWD - 3), C(140, 410, 9, sw=SWD - 3), C(175, 424, 8, sw=SWD - 3),
        R(15, 430, 210, 262, rx=16),
        R(40, 470, 160, 180, rx=14, sw=SWD),
        R(5, 690, 230, 44, rx=12),
        R(222, 700, 30, 20, rx=6, sw=SWD),
        wheel(70, rl - 52, 52, 6), wheel(175, rl - 52, 52, 6),
        # cab
        R(235, 400, 190, 320, rx=16),
        window(258, 430, 140, 110, rx=18),
        driver("pig", 328, 495, 0.62, hat="cap"),
        R(220, 380, 220, 34, rx=12),
        # boiler, dome and chimney
        R(640, 440, 60, 100, rx=8), R(622, 410, 96, 36, rx=12),
        P("M520,520 Q520,470 555,470 Q590,470 590,520 Z"),
        R(420, 510, 330, 180, rx=40),
        Ln("M500,512 L500,688 M590,512 L590,688 M680,512 L680,688", sw=SWD - 2),
        headlight(762, 480, 20), R(740, 495, 20, 30, rx=6, sw=SWD - 2),
        # chassis
        R(225, 690, 560, 48, rx=14),
        P("M785,700 L870,800 L785,800 Z", sw=SWD),
        # wheels and rod
        wheel(310, rl - 60, 60, 8), wheel(480, rl - 75, 75, 8), wheel(650, rl - 75, 75, 8),
        Ln(f"M310,{rl-60} L480,{rl-75} L650,{rl-75}", sw=SW + 2),
        C(310, rl - 60, 9, sw=SWD - 2), C(480, rl - 75, 9, sw=SWD - 2), C(650, rl - 75, 9, sw=SWD - 2),
        rails(rl, 20, 980),
    ])


def bullet_train():
    """Bullet train with a long pointed nose speeding past a snowy mountain."""
    y0, yb = 470, 720
    return page([
        P("M380,470 L600,190 L820,470 Z"),
        P("M545,260 L600,190 L655,260 Q630,280 610,255 Q590,285 570,255 Q555,275 545,260 Z", sw=SWD),
        cloud(220, 240, 0.8),
        # overhead pantograph
        Ln("M420,470 L470,420 L520,470 M445,420 L495,420", sw=SWD),
        # body: rear carriage + front carriage
        R(30, y0, 210, yb - y0, rx=20),
        Ln(f"M30,{y0+175} L240,{y0+175}", sw=SWD),
        window(60, 510, 70, 60, rx=14), window(150, 510, 70, 60, rx=14),
        R(240, 560, 22, 90, rx=6, sw=SWD),
        P(f"M262,{y0} L650,{y0} Q860,{y0} 965,{yb-20} Q965,{yb} 935,{yb} L262,{yb} Z"),
        P("M720,500 Q800,505 850,560 Q865,580 860,600 L740,600 Q720,600 720,580 Z", sw=SWD),
        driver("cat", 790, 565, 0.42, hat="cap"),
        window(300, 510, 80, 60, rx=14), window(410, 510, 80, 60, rx=14), window(520, 510, 80, 60, rx=14),
        R(620, 505, 60, 140, rx=12, sw=SWD),
        Ln(f"M262,{y0+175} L940,{y0+175}", sw=SWD),
        Ln(f"M262,{y0+150} L905,{y0+150}", sw=SWD - 3),
        headlight(905, 670, 14),
        # wheels peeking below skirt
        wheel(100, yb + 20, 28), wheel(330, yb + 20, 28), wheel(560, yb + 20, 28), wheel(800, yb + 20, 28),
        R(20, yb - 2, 950, 24, rx=10, sw=SWD),
        rails(yb + 48, 20, 980),
    ])


def tram():
    """City tram with its pole touching the overhead wire; monkey driver."""
    city = [
        R(40, 330, 150, 400, rx=6, sw=SWD), R(190, 250, 140, 480, rx=6, sw=SWD),
        R(660, 300, 150, 430, rx=6, sw=SWD), R(810, 380, 140, 350, rx=6, sw=SWD),
    ]
    for bx, top, w in [(40, 330, 150), (190, 250, 140), (660, 300, 150), (810, 380, 140)]:
        for wy in range(top + 40, 700, 90):
            city.append(R(bx + 25, wy, 36, 44, rx=6, sw=SWD - 3))
            city.append(R(bx + w - 61, wy, 36, 44, rx=6, sw=SWD - 3))
    return page(city + [
        Ln("M20,190 L980,190", sw=SWD),
        Ln("M470,380 L560,190", sw=SWD + 1), C(560, 192, 12, sw=SWD - 2),
        R(445, 365, 60, 22, rx=6, sw=SWD),
        # tram body
        R(220, 390, 560, 34, rx=14),
        R(190, 420, 620, 310, rx=44),
        window(220, 450, 110, 110, rx=18), window(355, 450, 100, 110, rx=18),
        window(560, 450, 100, 110, rx=18), window(685, 450, 100, 110, rx=18),
        driver("monkey", 735, 512, 0.5, hat="cap"),
        R(470, 450, 70, 250, rx=14, sw=SWD), Ln("M505,455 L505,695", sw=SWD - 2),
        Ln("M190,600 L470,600 M540,600 L810,600", sw=SWD),
        headlight(780, 660, 16), headlight(222, 660, 16),
        wheel(300, 755, 38), wheel(700, 755, 38),
        R(180, 720, 640, 26, rx=12, sw=SWD),
        Ln("M20,795 L980,795", sw=SW),
        Ln("M20,830 L980,830", sw=SWD - 2),
        tree(90, 795, 0.5), tree(920, 795, 0.5),
    ])


ITEMS = [
    ("Sailboat Catches the Wind", sailboat, "Sailboats use the wind to move."),
    ("Tugboat Pulls a Big Ship", tugboat, "Little tugboats can pull giant ships."),
    ("Submarine Explores the Deep", submarine, "Submarines can travel deep under the sea."),
    ("Cargo Ship Carries the Boxes", cargo_ship, "Cargo ships carry big metal boxes called containers."),
    ("Canoe Paddles Down the River", canoe, "You move a canoe with a paddle."),
    ("Speedboat Splashes Along", speedboat, "Speedboats zoom fast across the water."),
    ("Ferry Crosses the Bay", ferry, "Ferries carry people and cars across the water."),
    ("Steam Train Puffs Along", steam_train, "Steam trains burn coal to make steam."),
    ("Bullet Train Whooshes By", bullet_train, "Bullet trains are some of the fastest trains."),
    ("Tram Rides Through the City", tram, "Trams run on rails along city streets."),
]

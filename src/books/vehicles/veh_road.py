"""On the Road (10): cars, buses and bikes, each with a friendly animal driver.

Vehicles face right and are drawn side-on around a road at y = ROAD.
"""
from lib import *
from veh_common import *

ROAD = 860
_clip_n = [0]


def tube(d, w):
    """Outlined white tube along a path (arms, legs, frames)."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def rod(d, w=14):
    """Thin outlined rod (handlebars, poles)."""
    return tube(d, w)


def win_driver(d, kind, cx, cy, s=0.8, hat=None, shoulders=True):
    """Window shaped by path d with an animal peeking out, clipped to the glass."""
    _clip_n[0] += 1
    cid = f"wr{_clip_n[0]}"
    inner = []
    if shoulders:
        inner.append(E(cx, cy + 92 * s, 82 * s, 48 * s))
    inner.append(driver(kind, cx, cy, s, hat=hat))
    return (P(d, sw=SWD) +
            f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{"".join(inner)}</g>' +
            P(d, fill="none", sw=SWD))


def arch_wheel(x, y, r=78, gap=14, spokes=0):
    """Wheel sitting in a wheel arch cut into the body."""
    R2 = r + gap
    return P(f"M{x - R2},{y} A{R2},{R2} 0 0 1 {x + R2},{y} Z", sw=SWD) + wheel(x, y, r, spokes)


def bumper(x, y, w, h=30):
    return R(x, y, w, h, rx=h / 2, sw=SWD)


def note(x, y, s=1.0):
    return G([E(0, 0, 20, 15, rot=-20, sw=SWD), Ln("M18,-4 L18,-70 Q40,-60 46,-40", sw=SWD)], x, y, s)


def house(x, y, s=1.0):
    """Simple house outline; (x, y) = bottom-left."""
    return G([P("M0,0 L0,-170 L170,-170 L170,0 Z"), P("M-25,-165 L85,-260 L195,-165 Z"),
              R(65, -90, 45, 90, rx=6, sw=SWD), R(18, -140, 38, 36, rx=4, sw=SWD),
              R(118, -140, 38, 36, rx=4, sw=SWD)], x, y, s)


def building(x, y, w, h, cols=2, rows=3):
    out = [R(x, y - h, w, h, rx=8)]
    ww, wh = 36, 40
    gx = (w - cols * ww) / (cols + 1)
    gy = (h - 40 - rows * wh) / (rows + 1)
    for i in range(cols):
        for j in range(rows):
            out.append(R(x + gx + i * (ww + gx), y - h + 20 + gy + j * (wh + gy), ww, wh, rx=5, sw=SWD - 2))
    return "".join(out)


def pine(x, y, s=1.0):
    return G([R(-16, -50, 32, 50, sw=SWD), P("M-80,-40 L0,-150 L80,-40 Z"),
              P("M-62,-110 L0,-210 L62,-110 Z")], x, y, s)


# ================================================================ vehicles

def family_car():
    body = ("M140,720 Q130,630 210,615 L300,605 Q350,470 440,460 L630,460 "
            "Q700,465 755,600 L835,618 Q885,632 880,720 Q876,780 835,780 L180,780 Q140,780 140,720 Z")
    front = "M610,485 L640,485 Q690,490 725,600 L610,600 Z"
    back = "M330,600 Q365,495 440,485 L585,485 L585,600 Z"
    return page([
        sun(820, 170, 62), cloud(300, 180, 0.9), cloud(560, 290, 0.6),
        tree(110, ROAD - 10, 0.9), bush(930, ROAD - 6, 0.7),
        road(ROAD, 20, 980),
        P(body),
        win_driver(front, "bear", 668, 548, 0.62),
        win_driver(back, "bunny", 480, 552, 0.58),
        Ln("M597,610 L597,770 M360,615 Q350,700 362,770", sw=SWD),
        R(530, 640, 46, 16, rx=8, sw=SWD - 2), R(300, 640, 46, 16, rx=8, sw=SWD - 2),
        headlight(850, 670, 22), R(146, 650, 26, 42, rx=10, sw=SWD),
        bumper(830, 735, 64), bumper(122, 735, 64),
        arch_wheel(300, 780), arch_wheel(705, 780),
    ])


def school_bus():
    body = ("M110,760 L110,420 Q110,370 160,370 L760,370 Q800,370 805,420 L812,560 "
            "L880,580 Q905,588 905,620 L905,760 Q905,790 875,790 L140,790 Q110,790 110,760 Z")
    parts = [
        sun(160, 170, 55), cloud(520, 170, 0.8), cloud(820, 230, 0.6),
        road(ROAD, 20, 980),
        # bus stop
        rod("M960,860 L960,470", 16), C(960, 430, 52), C(960, 430, 30, sw=SWD - 2),
        P(body),
        Ln("M110,600 L905,600 M110,640 L905,640", sw=SWD),
    ]
    kinds = [("cat", None), ("pig", None), ("panda", None), ("mouse", None)]
    for i, (k, h) in enumerate(kinds):
        x0 = 140 + i * 140
        d = f"M{x0+12},410 L{x0+113},410 Q{x0+125},410 {x0+125},422 L{x0+125},530 L{x0},530 L{x0},422 Q{x0},410 {x0+12},410 Z"
        parts.append(win_driver(d, k, x0 + 62, 478, 0.55))
    # door
    parts += [R(705, 410, 85, 340, rx=12, sw=SWD), Ln("M747,420 L747,740", sw=SWD - 2)]
    parts += [
        win_driver("M712,420 L782,420 L782,540 L712,540 Z", "dog", 747, 480, 0.42),
        headlight(885, 680, 20), R(890, 610, 18, 34, rx=6, sw=SWD - 2),
        R(116, 670, 22, 42, rx=8, sw=SWD), bumper(860, 760, 70), bumper(90, 760, 60),
        # stop paddle on the side
        R(640, 470, 14, 50, rx=4, sw=SWD - 3),
        arch_wheel(260, 790, 74), arch_wheel(720, 790, 74),
    ]
    return page(parts)


def taxi():
    body = ("M150,720 Q140,640 210,625 L310,612 Q360,480 450,470 L640,470 "
            "Q710,475 760,610 L840,628 Q885,640 880,720 Q876,780 838,780 L188,780 Q150,780 150,720 Z")
    front = "M620,495 L650,495 Q700,500 732,610 L620,610 Z"
    back = "M340,610 Q372,505 450,495 L592,495 L592,610 Z"
    sq = []
    for i in range(14):
        x = 205 + i * 46
        sq.append(R(x, 660, 46, 34, sw=SWD - 3))
        if i % 2 == 0:
            sq.append(R(x + 13, 670, 20, 14, rx=3, sw=SWD - 4))
    return page([
        building(40, ROAD - 10, 200, 520, 2, 4), building(760, ROAD - 10, 210, 430, 2, 3),
        cloud(500, 170, 0.8),
        # lamp post
        rod("M300,850 L300,330 Q300,280 350,280 L390,280", 16), P("M370,280 Q400,250 430,280 Z", sw=SWD),
        road(ROAD, 20, 980),
        P(body),
        # roof sign
        R(455, 418, 130, 52, rx=16), Ln("M480,444 L560,444", sw=SWD - 3),
        win_driver(front, "fox", 676, 556, 0.6, hat="cap"),
        win_driver(back, "cat", 488, 562, 0.56),
        "".join(sq),
        Ln("M605,620 L605,770", sw=SWD),
        headlight(853, 668, 22), R(156, 650, 26, 42, rx=10, sw=SWD),
        bumper(835, 735, 62), bumper(132, 735, 62),
        arch_wheel(310, 780), arch_wheel(712, 780),
    ])


def double_decker():
    body = ("M150,780 L150,250 Q150,190 215,190 L800,190 Q860,190 860,250 L860,780 "
            "Q860,810 830,810 L180,810 Q150,810 150,780 Z")
    parts = [
        building(20, ROAD - 10, 150, 600, 2, 5), building(870, ROAD - 10, 120, 470, 1, 4),
        cloud(500, 110, 0.7),
        road(ROAD, 20, 980),
        P(body),
        Ln("M150,480 L860,480 M150,520 L860,520", sw=SWD),
    ]
    up = ["bunny", "panda", "monkey", "pig"]
    for i, k in enumerate(up):
        x0 = 185 + i * 165
        d = f"M{x0+14},235 L{x0+126},235 Q{x0+140},235 {x0+140},249 L{x0+140},420 L{x0},420 L{x0},249 Q{x0},235 {x0+14},235 Z"
        parts.append(win_driver(d, k, x0 + 70, 345, 0.62))
    low = ["cat", "mouse"]
    for i, k in enumerate(low):
        x0 = 185 + i * 165
        d = f"M{x0+14},560 L{x0+126},560 Q{x0+140},560 {x0+140},574 L{x0+140},670 L{x0},670 L{x0},574 Q{x0},560 {x0+14},560 Z"
        parts.append(win_driver(d, k, x0 + 70, 625, 0.5))
    parts += [
        # door
        R(530, 560, 110, 220, rx=12, sw=SWD), Ln("M585,570 L585,770", sw=SWD - 2),
        # driver window
        win_driver("M680,560 L825,560 L825,690 L680,690 Z", "dog", 752, 630, 0.55, hat="cap"),
        headlight(838, 735, 18), R(156, 720, 22, 44, rx=8, sw=SWD),
        bumper(830, 785, 50), bumper(130, 785, 50),
        arch_wheel(300, 810, 72), arch_wheel(720, 810, 72),
    ]
    return page(parts)


def rider(kind, hx, hy, body_d, arm_d, leg_d, s=1.0, hat="helmet"):
    """A seated animal rider: body + arm + leg tubes, head with helmet."""
    return (tube(leg_d, 46 * s) + P(body_d) + tube(arm_d, 34 * s) + driver(kind, hx, hy, s, hat=hat))


def motorbike():
    return page([
        sun(840, 180, 58), cloud(350, 200, 0.9),
        bush(120, ROAD - 6, 0.8), tree(900, ROAD - 6, 0.7),
        road(ROAD, 20, 980),
        speed_lines(150, 560, 1.2),
        # back mudguard + wheels
        wheel(300, 765, 92, 0), wheel(735, 765, 92, 0),
        P("M190,700 Q230,640 330,640 Q390,645 410,690 L380,700 Q330,670 270,680 Q230,690 210,710 Z", sw=SWD),
        P("M640,690 Q700,640 790,670 L780,690 Q720,670 660,700 Z", sw=SWD),
        # front fork
        rod("M735,765 L650,500", 22),
        # engine + body
        R(400, 650, 170, 110, rx=30), C(440, 705, 24, sw=SWD - 2), Ln("M490,670 L490,740 M520,670 L520,740", sw=SWD - 3),
        rod("M420,760 Q330,780 230,770", 18),   # exhaust
        P("M330,640 Q330,560 420,555 L640,545 Q700,545 690,610 Q600,650 420,655 Q345,660 330,640 Z"),
        P("M470,565 Q500,515 570,512 Q640,512 650,560 Q570,580 470,565 Z"),   # tank
        headlight(690, 560, 26),
        rod("M650,500 L610,470", 18),            # handlebar
        rider("bear", 470, 330,
              "M380,560 Q370,440 440,420 Q520,410 535,470 Q545,540 510,570 Z",
              "M500,460 Q560,480 612,470", "M440,545 Q560,560 560,640 L575,700",
              1.0, hat="helmet"),
        R(545, 690, 60, 26, rx=13, sw=SWD),
    ])


def camper_van():
    body = ("M120,760 L120,430 Q120,330 230,330 L700,330 Q790,330 820,420 L850,560 "
            "Q900,575 900,640 L900,760 Q900,790 870,790 L150,790 Q120,790 120,760 Z")
    return page([
        sun(150, 150, 55), cloud(560, 140, 0.8),
        pine(80, ROAD - 6, 1.2), pine(940, ROAD - 6, 0.9),
        road(ROAD, 20, 980),
        # pop-up roof
        P("M210,330 L250,250 L640,250 L690,330 Z", sw=SWD),
        Ln("M290,250 L270,330 M600,250 L620,330", sw=SWD - 2),
        P(body),
        Ln("M120,590 Q510,610 900,590", sw=SWD),
        # back windows with curtains
        R(170, 400, 150, 130, rx=18, sw=SWD), P("M178,408 Q210,470 186,522 L178,522 Z", sw=SWD - 3),
        P("M312,408 Q280,470 304,522 L312,522 Z", sw=SWD - 3),
        R(360, 400, 150, 130, rx=18, sw=SWD), P("M368,408 Q400,470 376,522 L368,522 Z", sw=SWD - 3),
        P("M502,408 Q470,470 494,522 L502,522 Z", sw=SWD - 3),
        # door
        R(540, 400, 120, 360, rx=14, sw=SWD), R(560, 600, 30, 14, rx=7, sw=SWD - 3),
        win_driver("M690,400 L770,400 Q795,400 805,440 L825,540 L690,540 Z", "lion", 752, 478, 0.5),
        headlight(880, 670, 22), R(126, 650, 24, 50, rx=10, sw=SWD),
        bumper(860, 745, 70), bumper(100, 745, 60),
        # flower on the side
        flower(300, 670, 1.1, stem=0), flower(430, 680, 0.8, stem=0),
        arch_wheel(270, 790, 76), arch_wheel(730, 790, 76),
    ])


def race_car():
    flag = []
    for i in range(4):
        for j in range(3):
            flag.append(R(110 + i * 40, 230 + j * 40, 40, 40, sw=SWD - 3))
            if (i + j) % 2 == 0:
                flag.append(C(130 + i * 40, 250 + j * 40, 8, sw=SWD - 4))
    return page([
        cloud(560, 190, 0.8), sun(850, 170, 55),
        rod("M100,860 L100,220", 14), "".join(flag),
        road(ROAD, 20, 980),
        speed_lines(110, 640, 1.2),
        # rear wing
        R(150, 520, 30, 160, rx=8, sw=SWD), R(120, 490, 140, 46, rx=12),
        # body: long low nose
        P("M150,700 Q140,610 220,600 L420,580 Q470,520 540,520 Q600,520 620,575 "
          "L900,640 Q930,650 925,690 Q920,720 880,720 L180,730 Q150,730 150,700 Z"),
        Ln("M240,640 L860,665", sw=SWD), C(370, 640, 34, sw=SWD), star(370, 640, 22, sw=SWD - 3),
        # driver in cockpit
        driver("bunny", 505, 480, 0.62, hat="helmet"),
        P("M430,585 Q470,545 540,545 Q590,548 610,580 Z", sw=SWD),
        # front wing
        R(830, 690, 110, 30, rx=10, sw=SWD),
        wheel(280, 740, 100, 0), wheel(760, 760, 80, 0),
    ])


def bicycle():
    return page([
        sun(830, 170, 58), cloud(300, 180, 0.8),
        tree(90, ROAD - 6, 0.85), flower(880, 760, 0.9), tulip(950, 770, 0.8),
        road(ROAD, 20, 980),
        # wheels
        wheel(270, 730, 125, 10), wheel(740, 730, 125, 10),
        # frame
        rod("M270,730 L430,500 L650,500 L740,730 M430,500 L480,740 L270,730 M480,740 L650,500", 16),
        rod("M640,520 L610,420 L670,400", 14),      # handlebar
        rod("M430,500 L415,460", 14), P("M360,455 Q410,430 470,452 Q420,470 360,455 Z", sw=SWD),  # seat
        C(480, 740, 34, sw=SWD), rod("M480,740 L520,790", 12), R(505, 784, 46, 16, rx=8, sw=SWD - 3),
        # basket with flowers
        flower(720, 360, 0.7, stem=0), flower(780, 350, 0.6, stem=0),
        P("M670,380 L820,380 L800,470 L690,470 Z"), Ln("M690,410 L810,410 M700,440 L800,440 M720,380 L728,470 M770,380 L764,470", sw=SWD - 3),
        # bell
        P("M600,402 Q600,370 625,370 Q650,370 650,402 Z", sw=SWD - 2),
        Ln("M585,330 Q600,310 615,330 M640,322 Q660,300 676,320", sw=SWD - 3),
        # rider (cat): leg, body, arm, head
        tube("M440,440 Q520,470 515,560 L520,770", 44),
        P("M370,450 Q350,320 430,290 Q510,270 535,340 Q550,420 500,460 Z"),
        tube("M500,330 Q570,360 612,410", 32),
        driver("cat", 450, 220, 1.0, hat="helmet"),
    ])


def off_road():
    car = [
        # spare tyre on back
        wheel(115, 520, 70, 0),
        P("M140,640 L150,420 Q155,360 220,360 L600,360 Q640,360 660,400 L700,500 L850,520 "
          "Q900,530 900,580 L900,650 Q900,690 860,690 L170,690 Q140,690 140,640 Z"),
        # roof rack
        R(200, 320, 420, 26, rx=10, sw=SWD), Ln("M240,346 L240,360 M580,346 L580,360", sw=SWD),
        R(260, 285, 120, 40, rx=8, sw=SWD), R(400, 290, 150, 34, rx=8, sw=SWD),
        R(200, 410, 150, 110, rx=14, sw=SWD),
        win_driver("M400,410 L600,410 Q625,410 640,440 L675,520 L400,520 Z", "monkey", 520, 470, 0.55),
        Ln("M380,410 L380,680", sw=SWD), R(310, 560, 46, 16, rx=8, sw=SWD - 2), R(560, 560, 46, 16, rx=8, sw=SWD - 2),
        headlight(880, 575, 22), R(840, 620, 60, 44, rx=10, sw=SWD), Ln("M855,630 L855,655 M870,630 L870,655 M885,630 L885,655", sw=SWD - 4),
        bumper(820, 670, 100, 34), bumper(120, 670, 60, 34),
    ]
    for wx in (290, 740):
        car.append(P(f"M{wx-112},690 A112,112 0 0 1 {wx+112},690 Z", sw=SWD))
        # knobbly tyre
        tread = []
        for i in range(16):
            a = 2 * math.pi * i / 16
            tread.append(G(R(-12, -104, 24, 20, rx=5, sw=SWD - 2), wx, 700, 1, rot=math.degrees(a)))
        car += tread
        car.append(wheel(wx, 700, 92, 0))
    return page([
        sun(820, 150, 55), cloud(250, 160, 0.8),
        P("M20,940 L20,880 Q300,820 600,730 Q800,670 980,620 L980,940 Z", sw=SW),
        rock(160, 900, 0.8), grass(820, 700, 1.2), grass(420, 840, 1.2), flower(930, 560, 0.7, stem=40),
        G(car, 30, 160, 0.9, rot=-14),
        puff(80, 640, 1.0),
    ])


def ice_cream_van():
    body = ("M110,760 L110,420 Q110,360 170,360 L640,360 Q700,360 720,420 L740,500 L850,530 "
            "Q900,545 900,610 L900,760 Q900,790 870,790 L140,790 Q110,790 110,760 Z")
    scallop = "M150,480 " + " ".join(f"Q{185 + i*70},530 {220 + i*70},480" for i in range(6)) + " L570,480 L570,440 L150,440 Z"
    return page([
        sun(150, 140, 50),
        note(780, 200, 1.2), note(880, 310, 0.9), note(700, 300, 0.8),
        road(ROAD, 20, 980),
        # giant cone on the roof
        P("M330,360 L390,170 L450,360 Z", sw=SW), Ln("M352,290 L430,250 M345,330 L440,300 M370,220 L420,270 M350,320 L400,200", sw=SWD - 3),
        C(390, 150, 62), C(350, 105, 40), C(430, 105, 40), C(390, 70, 34),
        P(body),
        # serving hatch with ice creams and awning
        R(150, 440, 420, 210, rx=12, sw=SWD), Ln("M150,610 L570,610", sw=SWD),
        P("M260,600 L280,540 L300,600 Z", sw=SWD - 2), C(280, 525, 22, sw=SWD - 2),
        P("M420,600 L440,540 L460,600 Z", sw=SWD - 2), C(440, 525, 22, sw=SWD - 2),
        P(scallop),
        win_driver("M610,420 L690,420 Q705,420 712,440 L732,540 L610,540 Z", "panda", 668, 482, 0.5),
        Ln("M130,690 L890,690", sw=SWD), heart(360, 730, 1.0),
        headlight(880, 640, 20), R(116, 640, 22, 44, rx=8, sw=SWD),
        bumper(860, 760, 70), bumper(90, 760, 60),
        arch_wheel(270, 790, 74), arch_wheel(730, 790, 74),
    ])


ITEMS = [
    ("Family Car Goes for a Drive", family_car, "The first cars were called horseless carriages."),
    ("School Bus Picks Up Friends", school_bus, "School buses are yellow so they are easy to see."),
    ("Taxi Waits at the Corner", taxi, "A taxi has a little sign on its roof."),
    ("Double-Decker Bus Sees the City", double_decker, "A double-decker bus has two floors."),
    ("Motorbike Zooms Along", motorbike, "A motorbike has two wheels and an engine."),
    ("Camper Van Goes Camping", camper_van, "A camper van has a bed and a tiny kitchen."),
    ("Race Car Wins the Race", race_car, "Race cars have wide tyres to grip the track."),
    ("Bicycle Rings Its Bell", bicycle, "You push a bicycle's pedals with your feet."),
    ("Off-Road Car Climbs a Hill", off_road, "Big bumpy tyres help cars drive through mud."),
    ("Ice Cream Van Plays a Tune", ice_cream_van, "Ice cream vans play music as they drive."),
]

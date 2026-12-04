"""Sky and Space (10): planes, balloons, rockets and more, each with a
friendly animal pilot or astronaut. Vehicles have no faces."""
import math
from lib import *
from veh_common import *


# ================================================================ helpers

def cockpit(d, kind, hx, hy, hs=0.55, hat=None, flip=False):
    """Window/canopy path d with an animal peeking inside: white window,
    the driver, then the window outline drawn on top (fill none)."""
    return P(d, sw=SWD) + driver(kind, hx, hy, hs, flip=flip, hat=hat) + P(d, fill="none", sw=SWD)


def astronaut(kind, x, y, r=95, flip=False):
    """Animal head inside a round space helmet with a visor ring."""
    s = r / 125
    return (C(x, y, r) + C(x, y, r * 0.8, sw=SWD) + driver(kind, x, y + r * 0.08, s, flip=flip) +
            C(x, y, r * 0.8, fill="none", sw=SWD) +
            Ln(f"M{x + r*0.42},{y - r*0.6} Q{x + r*0.62},{y - r*0.48} {x + r*0.7},{y - r*0.22}", sw=SWD - 3))


def propeller(x, y, s=1.0):
    return G([E(0, -70, 18, 62, sw=SWD), E(0, 70, 18, 62, sw=SWD), C(0, 0, 24, sw=SWD)], x, y, s)


def hills(y=1000, x0=40, x1=960):
    return P(f"M{x0},{y + 60} L{x0},{y} Q{x0 + 160},{y - 110} {x0 + 330},{y - 20} "
             f"Q{x0 + 470},{y - 120} {x0 + 640},{y - 30} Q{x0 + 800},{y - 110} {x1},{y - 10} "
             f"L{x1},{y + 60} Z")


def bird(x, y, s=1.0):
    return Ln(f"M{x - 26*s},{y} Q{x - 12*s},{y - 16*s} {x},{y} Q{x + 12*s},{y - 16*s} {x + 26*s},{y}", sw=SWD)


def earth(x, y, r):
    """Outlined globe with simple blob continents."""
    k = r / 100
    def blob(cx, cy, rx, ry, rot):
        return E(x + cx * k, y + cy * k, rx * k, ry * k, rot=rot, sw=SWD)
    return (C(x, y, r) +
            P(f"M{x - 70*k},{y - 50*k} Q{x - 40*k},{y - 85*k} {x - 5*k},{y - 60*k} Q{x + 10*k},{y - 30*k} "
              f"{x - 20*k},{y - 10*k} Q{x - 35*k},{y + 30*k} {x - 60*k},{y + 10*k} Q{x - 85*k},{y - 15*k} "
              f"{x - 70*k},{y - 50*k} Z", sw=SWD) +
            P(f"M{x + 25*k},{y + 5*k} Q{x + 60*k},{y - 15*k} {x + 75*k},{y + 20*k} Q{x + 70*k},{y + 60*k} "
              f"{x + 35*k},{y + 70*k} Q{x + 10*k},{y + 45*k} {x + 25*k},{y + 5*k} Z", sw=SWD) +
            blob(40, -60, 22, 12, 20))


def house(x, y, w=110, h=90, s=1.0):
    return G([R(-w/2, -h, w, h, sw=SWD), P(f"M{-w/2 - 14},{-h} L0,{-h - 60} L{w/2 + 14},{-h} Z", sw=SWD),
              R(-w/2 + 16, -h + 20, 28, 28, rx=4, sw=SWD - 2), R(w/2 - 40, -h + 40, 24, h - 40, rx=4, sw=SWD - 2)],
             x, y, s)


def crater(x, y, rx, ry):
    return E(x, y, rx, ry, sw=SWD) + Ln(f"M{x - rx*0.7},{y + ry*0.1} Q{x},{y + ry*0.9} {x + rx*0.7},{y + ry*0.1}", sw=SWD - 3)


# ================================================================ vehicles

def plane():
    items = [sun(840, 170, 55), cloud(220, 210, 0.9), cloud(560, 870, 1.1), cloud(170, 900, 0.7),
             # tail fin and far wing (behind body)
             P("M175,470 L95,285 Q90,265 115,265 L200,265 L300,470 Z"),
             P("M440,470 L360,330 Q356,315 375,315 L430,315 L570,468 Z"),
             # fuselage
             P("M150,470 L760,465 Q905,470 905,545 Q900,618 760,618 L200,618 Q140,610 150,560 Z"),
             Ln("M200,470 L200,615", sw=0.1),
             # stabiliser
             P("M140,545 L55,590 Q48,606 66,608 L255,590 Z", sw=SWD),
             ]
    items += [C(x, 525, 22, sw=SWD) for x in (290, 360, 430, 500, 570, 640)]
    items += [Ln("M160,585 L880,585", sw=SWD - 2)]
    # cockpit with pilot
    items.append(cockpit("M710,470 Q720,395 785,392 Q850,395 880,480 Z", "bear", 790, 452, 0.5, hat="cap"))
    # near wing and engine
    items += [P("M420,570 L300,800 Q296,818 318,818 L400,818 L620,575 Z"),
              R(372, 660, 150, 76, rx=38), E(522, 698, 18, 38, sw=SWD), Ln("M400,680 L490,680", sw=SWD - 3)]
    return page(items)


def helicopter():
    items = [sun(150, 180, 50), cloud(820, 200, 0.8), cloud(790, 880, 0.9), hills(1010),
             # tail boom and fin
             P("M330,520 L80,500 Q60,500 60,520 L60,545 Q60,560 80,560 L330,610 Z"),
             P("M50,540 L75,400 Q80,385 98,392 L130,410 L110,555 Z"),
             # tail rotor
             E(95, 420, 14, 70, sw=SWD), E(95, 420, 70, 14, sw=SWD), C(95, 420, 14, sw=SWD),
             # skids
             Ln("M380,690 L350,770 M620,690 L650,770", sw=SW),
             P("M260,760 L760,760 Q800,760 812,730 L822,745 Q808,790 760,790 L260,790 Q240,790 240,775 Q240,760 260,760 Z"),
             # mast
             R(475, 335, 50, 60, rx=10, sw=SWD),
             # body
             P("M300,560 Q300,410 480,385 Q650,370 730,470 Q790,550 760,640 Q730,705 600,705 L380,705 Q300,700 300,620 Z"),
             ]
    items.append(cockpit("M545,420 Q660,412 715,500 Q735,545 728,580 L545,580 Z", "cat", 625, 515, 0.62, hat="helmet"))
    items += [Ln("M500,420 L500,700", sw=SWD), R(395, 470, 80, 70, rx=16, sw=SWD), C(485, 620, 8, sw=SWD - 3),
              # main rotor
              E(500, 330, 440, 22), C(500, 330, 28, sw=SWD)]
    return page(items)


def balloon():
    items = [cloud(160, 230, 0.8), cloud(850, 460, 0.7), bird(820, 220), bird(880, 260, 0.8),
             hills(1070, 40, 960)]
    env = "M500,120 C800,120 840,430 650,600 L585,690 L415,690 L350,600 C160,430 200,120 500,120 Z"
    items.append(P(env))
    for d in ("M500,124 C300,240 330,480 455,690", "M500,124 C700,240 670,480 545,690",
              "M500,124 C410,260 430,520 485,690", "M500,124 C590,260 570,520 515,690"):
        items.append(Ln(d, sw=SWD))
    # bands across
    items.append(Ln("M250,330 Q500,400 750,330", sw=SWD))
    items.append(Ln("M318,540 Q500,595 682,540", sw=SWD))
    items += [R(420, 688, 160, 40, rx=10, sw=SWD),
              Ln("M440,728 L425,820 M560,728 L575,820 M500,728 L500,820", sw=SWD - 2),
              driver("bunny", 450, 800, 0.55), driver("fox", 560, 805, 0.5, flip=True),
              R(380, 820, 240, 140, rx=16), Ln("M380,860 L620,860", sw=SWD - 2),
              Ln("M440,860 L440,960 M500,860 L500,960 M560,860 L560,960", sw=SWD - 3),
              R(370, 808, 260, 30, rx=14, sw=SWD)]
    return page(items)


def rocket():
    items = [star(150, 210, 34), star(860, 170, 28), star(800, 560, 24), star(190, 640, 22),
             C(830, 360, 50), E(830, 360, 88, 22, rot=-15, fill="none", sw=SWD),
             C(170, 420, 12, sw=SWD - 2), C(870, 760, 12, sw=SWD - 2),
             # smoke
             cloud(300, 1020, 1.0), cloud(700, 1020, 1.0), cloud(500, 1050, 1.1)]
    items += [
        # side fins
        P("M380,560 L265,720 Q258,790 300,790 L382,720 Z"),
        P("M620,560 L735,720 Q742,790 700,790 L618,720 Z"),
        # flame
        P("M415,760 Q390,880 500,990 Q610,880 585,760 Z"),
        P("M450,760 Q440,850 500,920 Q560,850 550,760 Z", sw=SWD),
        # nozzle
        P("M420,700 L395,770 L605,770 L580,700 Z"),
        # body
        P("M500,110 C625,210 645,400 630,720 L370,720 C355,400 375,210 500,110 Z"),
        Ln("M410,270 Q500,300 590,270", sw=SWD),
        Ln("M375,640 Q500,662 625,640", sw=SWD),
        # middle fin
        P("M485,600 L515,600 L520,770 L480,770 Z", sw=SWD),
        astronaut("dog", 500, 440, 92),
    ]
    return page(items)


def moon_buggy():
    items = [earth(810, 220, 105), star(150, 170, 30), star(420, 120, 22), star(600, 280, 18),
             star(260, 360, 18), C(640, 140, 10, sw=SWD - 2),
             # moon surface
             P("M40,770 Q200,740 360,765 Q560,795 760,760 Q880,742 960,760 L960,1080 L40,1080 Z"),
             crater(160, 900, 80, 26), crater(770, 960, 110, 32), crater(450, 1010, 60, 18),
             crater(880, 840, 40, 12), crater(330, 840, 36, 11)]
    # dish antenna on mast
    items += [Ln("M300,560 L300,450", sw=SWD), P("M240,450 Q300,400 360,450 Q300,480 240,450 Z", sw=SWD),
              Ln("M300,445 L300,420", sw=SWD)]
    # astronaut seated
    items += [R(420, 470, 150, 110, rx=40), astronaut("bear", 495, 400, 92)]
    # chassis
    items += [P("M200,560 L800,560 L770,640 L230,640 Z"),
              Ln("M640,560 L700,470", sw=SW), R(680, 450, 60, 30, rx=10, sw=SWD),
              R(240, 520, 140, 40, rx=10, sw=SWD), R(600, 520, 120, 40, rx=10, sw=SWD)]
    # fenders and wheels
    for wx in (300, 700):
        items += [P(f"M{wx - 105},640 Q{wx},560 {wx + 105},640 Z", sw=SWD), wheel(wx, 700, 88, spokes=8)]
    return page(items)


def seaplane():
    items = [sun(830, 170, 50), cloud(220, 220, 0.8),
             P("M40,640 Q200,560 360,620 Q500,540 680,610 Q820,560 960,620 L960,700 L40,700 Z"),
             tree(110, 690, 0.45), tree(880, 680, 0.42),
             Ln("M40,700 L960,700", sw=SW)]
    # struts to floats
    items += [Ln("M330,560 L280,750 M610,560 L660,750 M330,560 L420,750 M610,560 L540,750", sw=SW)]
    # tail
    items += [P("M220,450 L150,300 Q148,282 168,282 L230,282 L300,450 Z")]
    # fuselage
    items += [P("M200,440 L700,420 Q790,425 800,500 Q800,575 700,580 L240,560 Q170,540 180,480 Z")]
    items.append(cockpit("M560,445 L690,440 Q720,442 728,500 L560,500 Z", "panda", 640, 478, 0.48))
    items += [R(420, 450, 100, 60, rx=14, sw=SWD), Ln("M200,520 L780,535", sw=SWD - 2),
              P("M130,470 L60,500 Q56,514 72,516 L230,500 Z", sw=SWD),
              # high wing
              R(300, 380, 400, 48, rx=24),
              propeller(815, 500, 0.9)]
    # floats
    for fy in (740,):
        items += [P(f"M200,{fy} L680,{fy} Q760,{fy} 790,{fy + 30} Q760,{fy + 60} 680,{fy + 60} L200,{fy + 60} Q170,{fy + 60} 170,{fy + 30} Q170,{fy} 200,{fy} Z")]
    items += [waves(830, 40, 960, 16, 7), waves(900, 100, 900, 14, 6, sw=SWD), waves(960, 40, 960, 14, 7, sw=SWD),
              P("M120,800 Q115,740 130,700 M150,800 Q150,730 165,690", sw=SWD)]
    return page(items)


def glider():
    items = [cloud(180, 200, 0.8), cloud(830, 640, 0.75), bird(720, 160), bird(780, 200, 0.8),
             hills(1000), tree(180, 990, 0.42), tree(820, 975, 0.4)]
    # far wing (behind body)
    items += [P("M480,470 L930,290 Q955,284 955,300 L955,312 L560,500 Z")]
    # tail
    items += [P("M175,445 L135,330 Q132,315 150,315 L190,315 L250,450 Z"),
              R(95, 318, 140, 26, rx=13, sw=SWD)]
    # slim fuselage
    items += [P("M180,450 Q400,445 640,445 Q760,450 790,500 Q760,550 640,555 Q400,540 210,500 Q170,480 180,450 Z")]
    items.append(cockpit("M560,452 Q600,390 680,395 Q745,405 760,470 L560,470 Z", "monkey", 650, 440, 0.48))
    items += [Ln("M230,488 L760,505", sw=SWD - 2)]
    # near wing (in front)
    items += [P("M450,505 L60,760 Q40,775 58,785 L80,790 L560,525 Z")]
    return page(items)


def airship():
    items = [cloud(160, 160, 0.7), cloud(860, 760, 0.6), sun(860, 150, 45),
             # town
             Ln("M40,1020 L960,1020", sw=SW),
             house(170, 1020), house(330, 1020, 90, 130), house(520, 1020, 120, 80),
             house(700, 1020, 100, 110), house(860, 1020, 90, 85), tree(610, 1020, 0.3)]
    # fins (behind)
    items += [P("M200,360 L110,230 Q105,215 125,215 L200,215 L290,350 Z"),
              P("M200,480 L110,610 Q105,625 125,625 L200,625 L290,490 Z")]
    # envelope
    items += [E(520, 420, 410, 170)]
    for x, b in ((300, 80), (430, 110), (610, 110), (740, 80)):
        items.append(Ln(f"M{x},{420 - 165 + (b - 110) * -0.6} Q{x + (x - 520) * 0.18},420 {x},{420 + 165 - (b - 110) * -0.6}", sw=SWD))
    items.append(Ln("M115,420 L930,420", sw=SWD - 2))
    # gondola
    items += [Ln("M450,586 L430,630 M610,586 L630,630", sw=SWD),
              R(390, 625, 260, 90, rx=34)]
    items.append(cockpit("M560,642 L615,642 Q632,642 632,662 L632,690 L560,690 Z", "pig", 596, 672, 0.4))
    items += [R(420, 645, 50, 40, rx=10, sw=SWD), R(485, 645, 50, 40, rx=10, sw=SWD),
              propeller(370, 670, 0.55), Ln("M380,670 L392,670", sw=SWD)]
    return page(items)


def biplane():
    items = [cloud(820, 840, 0.8), sun(160, 170, 45)]
    # loop trail of puffs behind the plane
    cx, cy, r = 470, 360, 210
    for i in range(14):
        a = math.radians(100 + i * 24)
        items.append(C(cx + math.cos(a) * r, cy + math.sin(a) * r, 18 + i * 1.2, sw=SWD))
    # tail
    items += [P("M235,600 L165,480 Q162,462 182,462 L240,462 L310,600 Z"),
              P("M180,660 L110,690 Q104,704 122,706 L270,680 Z", sw=SWD)]
    # lower wing behind the wheels struts
    items += [Ln("M560,720 L520,830 M640,720 L680,830", sw=SW), wheel(510, 840, 42), wheel(690, 840, 42)]
    # fuselage
    items += [P("M200,640 Q200,590 260,590 L720,575 Q820,580 820,650 Q820,715 720,720 L260,700 Q200,690 200,640 Z")]
    items.append(cockpit("M480,585 Q490,520 545,518 Q600,520 610,580 Z", "dog", 545, 560, 0.48, hat="helmet"))
    items += [Ln("M240,650 L800,645", sw=SWD - 2)]
    # wings + struts
    items += [R(380, 470, 470, 46, rx=23),
              Ln("M450,516 L450,690 M780,516 L780,690", sw=SW),
              Ln("M450,516 L780,690", sw=SWD - 2),
              R(420, 690, 400, 44, rx=22),
              propeller(835, 645, 0.9)]
    return page(items)


def satellite():
    items = [earth(300, 840, 230), moon(870, 860, 60), star(130, 160, 28), star(880, 150, 24),
             star(560, 110, 20), star(120, 480, 18), C(800, 560, 10, sw=SWD - 2), C(220, 330, 9, sw=SWD - 2)]
    # orbit path (dashed ring of short arcs)
    for i in range(18):
        a0, a1 = math.radians(i * 20), math.radians(i * 20 + 11)
        rx, ry, ox, oy = 380, 190, 410, 640
        p0 = (ox + math.cos(a0) * rx, oy + math.sin(a0) * ry)
        p1 = (ox + math.cos(a1) * rx, oy + math.sin(a1) * ry)
        items.append(Ln(f"M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}", sw=SWD - 2))
    sat = []
    # arms + panels
    sat += [R(-260, -10, 520, 20, rx=8, sw=SWD)]
    for sx in (-1, 1):
        x0 = 95 if sx > 0 else -295
        sat += [R(x0, -80, 200, 160, rx=10)]
        sat += [Ln(f"M{x0 + 67},-80 L{x0 + 67},80 M{x0 + 133},-80 L{x0 + 133},80 M{x0},0 L{x0 + 200},0", sw=SWD - 2)]
    # body
    sat += [R(-80, -95, 160, 190, rx=22), R(-80, 50, 160, 20, rx=6, sw=SWD - 2),
            # dish
            Ln("M0,-95 L0,-140", sw=SWD), P("M-70,-140 Q0,-210 70,-140 Q0,-115 -70,-140 Z"),
            Ln("M0,-145 L0,-175", sw=SWD - 2), C(0, -180, 8, sw=SWD - 3)]
    # porthole with a mouse astronaut
    sat += [C(0, -20, 58, sw=SWD), driver("mouse", 0, -12, 0.5), C(0, -20, 58, fill="none", sw=SWD)]
    items.append(G(sat, 560, 330, 1.0, rot=-12))
    return page(items)


ITEMS = [
    ("Plane Flies Above the Clouds", plane, "Big planes fly higher than the tallest mountains."),
    ("Helicopter Hovers in the Sky", helicopter, "A helicopter can stay still in the air."),
    ("Hot Air Balloon Floats Up", balloon, "Hot air makes the balloon rise into the sky."),
    ("Rocket Blasts Off to Space", rocket, "Rockets need lots of fuel to reach space."),
    ("Moon Buggy Drives on the Moon", moon_buggy, "Astronauts drove a buggy on the Moon in 1971."),
    ("Seaplane Lands on the Lake", seaplane, "A seaplane has floats so it can land on water."),
    ("Glider Soars Over the Hills", glider, "A glider flies with no engine at all."),
    ("Airship Drifts Over the Town", airship, "An airship is filled with a gas lighter than air."),
    ("Biplane Does a Loop", biplane, "A biplane has two sets of wings."),
    ("Satellite Circles the Earth", satellite, "Satellites help us watch the weather from space."),
]

"""Birds (5)."""
import math
from lib import *


def tube(d, w, sw=SW):
    """Outlined tube along a path (necks, legs): black wide stroke + white core."""
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{w - 2*sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def branch(y, x0=40, x1=960, th=46):
    return P(f"M{x0},{y} Q{(x0+x1)/2},{y-24} {x1},{y-10} L{x1},{y+th-10} "
             f"Q{(x0+x1)/2},{y+th-18} {x0},{y+th} Z")


# ------------------------------------------------------------------ owl
def owl():
    sky = [moon(810, 190, 72),
           star(160, 160, 34), star(330, 110, 24), star(600, 150, 28),
           star(130, 420, 24), star(760, 420, 26), star(560, 300, 18)]
    tufts = [P("M335,400 L300,250 L430,350 Z"), P("M665,400 L700,250 L570,350 Z")]
    body = [E(500, 620, 235, 285)]
    wings = [P("M285,560 Q215,700 300,850 Q350,760 330,600 Z"),
             P("M715,560 Q785,700 700,850 Q650,760 670,600 Z")]
    face = [
        P("M500,430 Q430,360 360,400 Q290,450 320,540 Q360,610 450,590 Q490,580 500,560 "
          "Q510,580 550,590 Q640,610 680,540 Q710,450 640,400 Q570,360 500,430 Z"),
        C(415, 490, 62), C(585, 490, 62),
        eye(415, 495, 1.9), eye(585, 495, 1.9),
        P("M472,560 L528,560 L500,615 Z", sw=SWD),
    ]
    belly = [E(500, 760, 150, 140)]
    for row, (yy, xs) in enumerate([(700, [430, 500, 570]), (760, [395, 465, 535, 605]),
                                    (820, [430, 500, 570])]):
        for xx in xs:
            belly.append(Ln(f"M{xx-20},{yy} Q{xx},{yy+22} {xx+20},{yy}", sw=SWD - 1))
    br = [P("M840,1090 Q860,700 850,60 L955,60 L955,1090 Z"),
          Ln("M880,300 Q895,360 885,420 M905,700 Q920,760 910,830", sw=SWD - 1),
          P("M865,520 Q890,490 915,520 Q915,580 890,590 Q865,580 865,520 Z", sw=SWD),
          branch(880, x1=860, th=50), leaf(130, 885, 1.3, rot=-70), leaf(260, 880, 1.1, rot=-20),
          leaf(790, 880, 1.1, rot=60)]
    feet = []
    for fx in (430, 570):
        for dx in (-22, 0, 22):
            feet.append(E(fx + dx, 888, 12, 22))
    return page(sky + tufts + body + wings + face + belly + br + feet)


# --------------------------------------------------------------- toucan
def bigleaf(x, y, L=300, rot=0, w=0.38):
    """Large jungle leaf from (x, y) pointing up (rot rotates it)."""
    hw = L * w
    items = [P(f"M0,0 Q{-hw*1.3},{-L*0.35} {-hw*0.2},{-L} Q{hw*1.3},{-L*0.45} 0,0 Z"),
             Ln(f"M0,-10 Q{-hw*0.15},{-L*0.5} {-hw*0.2},{-L*0.9}", sw=SWD - 1)]
    for t in (0.3, 0.5, 0.7):
        cx, cy = -hw * 0.1 * t, -L * t
        items.append(Ln(f"M{cx:.0f},{cy:.0f} L{cx - hw*0.55:.0f},{cy + L*0.08:.0f} "
                        f"M{cx:.0f},{cy:.0f} L{cx + hw*0.6:.0f},{cy + L*0.06:.0f}", sw=SWD - 2))
    return G(items, x, y, 1, rot)


def toucan():
    bg = [bigleaf(70, 520, 380, rot=40), bigleaf(60, 1090, 360, rot=55),
          bigleaf(950, 1090, 340, rot=-45), bigleaf(955, 760, 300, rot=-70),
          Ln("M300,60 Q270,170 310,250", sw=SWD), leaf(310, 250, 0.8, rot=175),
          Ln("M640,60 Q670,110 650,160", sw=SWD), leaf(650, 160, 0.6, rot=190)]
    tail = [P("M380,790 L330,1040 Q385,1062 440,1040 L460,810 Z"),
            Ln("M385,1000 L395,850", sw=SWD - 2)]
    body = [E(430, 610, 160, 230, rot=-14)]
    bib = [P("M380,420 Q520,400 560,500 Q530,600 420,590 Q360,520 380,420 Z", sw=SWD)]
    wing = [P("M350,510 Q260,650 330,880 Q450,820 470,640 Q450,520 350,510 Z"),
            Ln("M340,660 Q380,720 365,800 M395,620 Q430,680 420,760", sw=SWD - 1)]
    head = [C(470, 380, 115)]
    beak = [P("M555,305 Q700,250 830,320 Q930,380 920,470 Q890,440 830,440 "
              "Q700,450 560,460 Q520,380 555,305 Z"),
            Ln("M560,385 Q720,360 880,400 Q910,420 918,455", sw=SWD),
            Ln("M620,292 Q605,375 625,455", sw=SWD),
            P("M850,330 Q930,380 920,470 Q905,450 890,445 Q885,380 850,330 Z", sw=SWD - 1)]
    face = [C(480, 360, 44), eye(484, 362, 1.25)]
    br = [branch(860, th=48)]
    feet = [E(400, 866, 32, 18), E(470, 862, 32, 18)]
    return page(bg + tail + body + bib + wing + head + beak + face + br + feet)


# -------------------------------------------------------------- penguin
def penguin():
    scene = [
        sun(840, 140, 58), cloud(480, 110, 0.8),
        P("M40,520 L200,290 L290,400 L380,260 L560,520 Z"),
        Ln("M160,348 L200,380 L235,345 M340,315 L380,350 L420,320", sw=SWD),
        P("M650,520 Q650,390 790,390 Q930,390 930,520 Z"),
        P("M755,520 Q755,465 790,465 Q825,465 825,520 Z", sw=SWD),
        Ln("M668,470 L912,470 M700,428 L880,428 M730,470 L730,428 M850,470 L850,428 "
           "M790,428 L790,392", sw=SWD - 1),
        Ln("M40,520 L960,520", sw=SW),
        # slope
        Ln("M40,600 L960,960", sw=SW),
        Ln("M120,760 L280,822 M560,960 L720,1022 M200,980 L330,1030 M720,820 L840,866", sw=SWD - 1),
        star(110, 1050, 22), star(880, 1060, 22), star(600, 1075, 16),
    ]
    # penguin sitting in a sled (local coords: runners on y=0, facing downhill = +x)
    pg = [
        # sled backrest (behind penguin)
        P("M-250,-60 L-250,-200 Q-250,-230 -220,-230 Q-190,-230 -190,-200 L-190,-60 Z"),
        # flippers up, waving
        P("M-110,-280 Q-220,-360 -240,-430 Q-190,-410 -90,-330 Z"),
        P("M100,-280 Q210,-360 230,-430 Q180,-410 80,-330 Z"),
        # body (bottom sinks into the sled)
        E(-10, -240, 145, 175),
        P("M-10,-320 Q-100,-360 -110,-270 Q-120,-160 -10,-120 Q100,-160 90,-270 Q80,-360 -10,-320 Z",
          sw=SWD),
        C(-10, -420, 112),
        P("M-10,-410 Q-50,-470 -90,-440 Q-120,-400 -90,-360 Q-50,-325 -10,-340 "
          "Q30,-325 70,-360 Q100,-400 70,-440 Q30,-470 -10,-410 Z", sw=SWD),
        eye(-48, -410, 1.0), eye(28, -410, 1.0),
        P("M-32,-375 L12,-375 L-10,-345 Z", sw=SWD),
        cheek(-72, -368, 0.7), cheek(52, -368, 0.7),
        # scarf
        P("M-105,-335 Q-10,-300 85,-335 L90,-295 Q-10,-260 -110,-295 Z", sw=SWD),
        P("M40,-290 L90,-200 L50,-185 L15,-280 Z", sw=SWD),
        # sled deck (covers penguin's bottom -> seated)
        P("M-260,-110 L230,-110 Q260,-110 260,-80 L260,-45 L-260,-45 Z"),
        Ln("M-200,-45 L-200,0 M0,-45 L0,0 M190,-45 L190,0", sw=SW),
        Ln("M-270,0 L240,0 Q310,0 310,-60 Q310,-95 280,-95", sw=SW),
        # feet resting on the front of the deck
        P("M90,-110 Q90,-150 140,-150 Q200,-150 215,-110 Z", sw=SWD),
        P("M150,-110 Q150,-140 190,-140 Q240,-140 250,-110 Z", sw=SWD),
        Ln("M150,-118 L160,-140 M200,-118 L205,-138", sw=SWD - 3),
    ]
    peng = G(pg, x=470, y=768, s=1.05, rot=21.4)
    speed = [Ln("M60,560 L170,600 M50,640 L130,670", sw=SWD)]
    return page(scene + speed + [peng])


# ------------------------------------------------------------- flamingo
def flamingo():
    scene = [
        sun(160, 160, 56), cloud(830, 330, 0.75),
        # cattails
        Ln("M120,950 Q110,700 130,520 M180,950 Q190,760 175,620", sw=SWD),
        R(108, 470, 40, 110, rx=20, sw=SWD), R(158, 570, 36, 100, rx=18, sw=SWD),
        leaf(150, 950, 2.4, rot=-12), leaf(95, 950, 2.0, rot=-30),
        Ln("M880,950 Q890,740 870,600", sw=SWD), R(852, 540, 38, 110, rx=19, sw=SWD),
        leaf(860, 950, 2.2, rot=18),
        # pond
        E(500, 990, 400, 85),
        E(780, 1020, 70, 28, sw=SWD), Ln("M780,1020 L740,1000", sw=SWD - 2),
        E(260, 1000, 60, 24, sw=SWD),
    ]
    legs = [
        tube("M495,600 L495,990", 44),
        tube("M520,610 L575,760 L470,770", 42),
        E(500, 990, 70, 18, sw=SWD), Ln("M430,990 Q500,1015 570,990", sw=SWD - 1),
    ]
    body = [
        P("M330,540 Q300,470 360,440 Q450,400 560,430 Q680,470 650,560 Q620,640 500,640 "
          "Q390,640 330,580 L250,600 L290,560 L240,540 L330,540 Z"),
        P("M390,500 Q470,460 560,500 Q520,570 420,570 Q370,555 390,500 Z", sw=SWD),
        Ln("M430,510 Q470,540 510,515", sw=SWD - 2),
    ]
    neck = [tube("M600,470 C720,360 540,330 560,250 C570,200 600,175 620,170", 58)]
    head = [C(615, 175, 55),
            P("M650,160 Q720,150 740,205 Q745,250 715,265 Q700,225 670,210 Q650,205 640,195 Z",
              sw=SWD),
            Ln("M712,175 Q725,215 715,262", sw=SWD - 1),
            eye(612, 165, 0.95)]
    return page(scene + legs + body + neck + head)


# -------------------------------------------------------------- peacock
def peacock():
    cx, cy = 500, 690
    fan = [P(f"M{cx-420},{cy+40} A420,420 0 0,1 {cx+420},{cy+40} Z")]
    feathers = []
    n = 9
    for i in range(n):
        a = math.radians(-172 + i * (164 / (n - 1)))
        fx, fy = cx + math.cos(a) * 300, cy + math.sin(a) * 300
        rot = math.degrees(a) + 90
        feathers.append(Ln(f"M{cx},{cy} L{fx:.0f},{fy:.0f}", sw=SWD - 1))
        feathers.append(G([E(0, 0, 66, 105), E(0, 4, 36, 54, sw=SWD), E(0, 10, 16, 24, sw=SWD - 1)],
                          fx, fy, 1, rot=rot))
    inner = []
    for i in range(6):
        a = math.radians(-160 + i * (140 / 5))
        fx, fy = cx + math.cos(a) * 165, cy + math.sin(a) * 165
        inner.append(G([E(0, 0, 40, 62, sw=SWD), E(0, 6, 18, 26, sw=SWD - 1)],
                       fx, fy, 1, rot=math.degrees(a) + 90))
    body = [
        E(420, 840, 70, 120, rot=25), E(580, 840, 70, 120, rot=-25),
        P("M500,560 Q440,560 440,640 Q440,700 420,760 Q400,900 500,930 Q600,900 580,760 "
          "Q560,700 560,640 Q560,560 500,560 Z"),
        Ln("M465,780 Q500,800 535,780 M455,840 Q500,862 545,840", sw=SWD - 1),
        C(500, 520, 62),
        Ln("M500,460 L500,398 M478,462 L452,406 M522,462 L548,406", sw=SW),
        C(500, 380, 19, sw=SWD), C(450, 390, 17, sw=SWD), C(550, 390, 17, sw=SWD),
        eye(478, 515, 0.85), eye(522, 515, 0.85),
        P("M488,540 L512,540 L500,565 Z", sw=SWD - 1),
    ]
    legs = [Ln("M470,925 L465,990 M530,925 L535,990", sw=SW),
            Ln("M440,995 L465,990 L490,998 M510,998 L535,990 L560,995", sw=SWD)]
    scene = [ground(1000, wav=10), flower(150, 1060, 0.8, stem=0), flower(850, 1070, 0.75, stem=0),
             tulip(90, 900, 0.9), tulip(920, 910, 0.85),
             grass(300, 1080), grass(700, 1080), flower(560, 1110, 0.6, stem=0)]
    return page(scene + fan + feathers + inner + body + legs)


ITEMS = [
    ("Owl Under the Stars", owl),
    ("Toucan on a Branch", toucan),
    ("Penguin Slides on the Ice", penguin),
    ("Flamingo Stands on One Leg", flamingo),
    ("Peacock Shows Its Feathers", peacock),
]

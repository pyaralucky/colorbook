"""Prehistoric Friends (10): Ice Age mammals and other prehistoric creatures."""
import math
from lib import *


# ------------------------------------------------------------------ helpers

def snowflake(x, y, s=1.0):
    out = []
    for a in (0, 60, 120):
        r = math.radians(a)
        dx, dy = math.cos(r) * 22 * s, math.sin(r) * 22 * s
        out.append(f"M{x - dx:.1f},{y - dy:.1f} L{x + dx:.1f},{y + dy:.1f}")
    return Ln(" ".join(out), sw=SWD - 2)


def pine(x, y, s=1.0, snow=True):
    """Pine tree; (x, y) = base of trunk."""
    out = [R(x - 16*s, y - 50*s, 32*s, 50*s, rx=4)]
    for i, (w, top, bot) in enumerate([(120, 170, 40), (100, 260, 130), (76, 340, 220)]):
        out.append(P(f"M{x - w*s},{y - bot*s} L{x},{y - top*s - 40*s} L{x + w*s},{y - bot*s} "
                     f"Q{x},{y - bot*s + 18*s} {x - w*s},{y - bot*s} Z"))
    if snow:
        out.append(P(f"M{x - 24*s},{y - 352*s} L{x},{y - 380*s} L{x + 24*s},{y - 352*s} "
                     f"Q{x + 12*s},{y - 340*s} {x},{y - 350*s} Q{x - 12*s},{y - 340*s} {x - 24*s},{y - 352*s} Z",
                     sw=SWD))
    return "".join(out)


def fern(x, y, s=1.0, rot=0, n=5):
    items = [Ln("M0,0 Q10,-90 0,-180", sw=SWD)]
    for i in range(n):
        yy = -30 - i * 30
        sz = 1.0 - i * 0.13
        items.append(E(-26*sz, yy, 26*sz, 11*sz, rot=-25, sw=SWD - 1))
        items.append(E(26*sz, yy - 8, 26*sz, 11*sz, rot=25, sw=SWD - 1))
    items.append(E(0, -186, 10, 16, sw=SWD - 1))
    return G(items, x, y, s, rot)


def palm(x, y, s=1.0):
    """Palm tree; (x, y) = base of trunk."""
    out = [P(f"M{x - 22*s},{y} Q{x - 10*s},{y - 160*s} {x + 20*s},{y - 300*s} "
             f"L{x + 46*s},{y - 296*s} Q{x + 18*s},{y - 160*s} {x + 22*s},{y} Z")]
    for i in range(4):
        yy = y - 60*s - i * 60*s
        out.append(Ln(f"M{x - 12*s + i*7*s},{yy} Q{x + 4*s + i*6*s},{yy - 12*s} {x + 18*s + i*7*s},{yy}", sw=SWD - 2))
    cx, cy = x + 33*s, y - 300*s
    for ang, ln in [(-160, 150), (-125, 130), (-60, 130), (-20, 150), (-95, 110)]:
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * ln * s, cy + math.sin(a) * ln * s + 40*s
        mx, my = cx + math.cos(a) * ln * 0.5 * s, cy + math.sin(a) * ln * 0.5 * s - 30*s
        out.append(P(f"M{cx},{cy} Q{mx - 14*s},{my - 14*s} {ex},{ey} Q{mx + 14*s},{my + 18*s} {cx},{cy} Z", sw=SWD))
    out.append(C(cx - 8*s, cy + 12*s, 13*s, sw=SWD - 1) + C(cx + 14*s, cy + 14*s, 13*s, sw=SWD - 1))
    return "".join(out)


def volcano(x, y, s=1.0):
    """Volcano; (x, y) = centre of its base."""
    return (P(f"M{x - 200*s},{y} L{x - 60*s},{y - 230*s} Q{x - 30*s},{y - 215*s} {x},{y - 230*s} "
              f"Q{x + 30*s},{y - 245*s} {x + 60*s},{y - 230*s} L{x + 200*s},{y} Z") +
            Ln(f"M{x - 52*s},{y - 218*s} Q{x - 40*s},{y - 170*s} {x - 70*s},{y - 130*s} "
               f"M{x + 40*s},{y - 225*s} Q{x + 60*s},{y - 160*s} {x + 40*s},{y - 110*s}", sw=SWD - 1) +
            cloud(x - 20*s, y - 290*s, 0.55*s) + cloud(x + 50*s, y - 370*s, 0.4*s))


def drop(x, y, s=1.0):
    return P(f"M{x},{y - 22*s} Q{x + 14*s},{y} {x},{y + 8*s} Q{x - 14*s},{y} {x},{y - 22*s} Z", sw=SWD - 2)


def puddle(x, y, rx=150, ry=34):
    return E(x, y, rx, ry, sw=SWD) + Ln(f"M{x - rx*0.55},{y} Q{x},{y - ry*0.5} {x + rx*0.5},{y + 2}", sw=SWD - 3)


def snow_ground(y):
    return Ln(f"M40,{y} Q200,{y - 40} 380,{y - 6} Q560,{y + 26} 720,{y - 12} Q860,{y - 40} 960,{y - 8}", sw=SW)


def snowman_ball(x, y, r=26):
    return C(x, y, r, sw=SWD)


def little_dino(x, y, s=1.0, flip=False):
    """Tiny round friend dinosaur (for scale)."""
    items = [
        P("M40,10 Q90,0 110,-30 Q90,20 40,30 Z", sw=SWD),          # tail
        E(0, 0, 55, 40),
        R(-30, 26, 18, 28, rx=8, sw=SWD), R(14, 26, 18, 28, rx=8, sw=SWD),
        C(-50, -42, 34),
        eye(-58, -48, 0.6), smile(-50, -30, 12, 8, sw=SWD - 2),
        E(10, 6, 26, 18, fill="none", sw=SWD - 3),
    ]
    return G(items, x, y, s, flip=flip)


# --------------------------------------------------------------- 1 mammoth

def mammoth():
    body = [
        # far legs
        R(325, 600, 78, 190, rx=30), R(600, 600, 78, 190, rx=30),
        # tail
        Ln("M228,500 Q190,540 200,600", sw=SW), P("M188,596 L200,630 L214,596 Z", sw=SWD),
        # shaggy body with scalloped belly fur
        P("M222,540 C210,370 370,318 480,322 C600,328 690,390 700,500 "
          "L700,600 Q680,650 655,605 Q632,655 610,605 Q588,655 565,605 Q542,655 520,605 "
          "Q497,655 475,605 Q452,655 430,605 Q407,655 385,605 Q362,655 340,605 Q317,655 295,605 "
          "Q272,655 250,605 Q222,620 222,540 Z"),
        Ln("M330,420 Q350,450 340,480 M420,380 Q440,410 430,440 M520,400 Q540,430 530,460", sw=SWD - 2),
        # near legs
        R(262, 600, 88, 195, rx=34), R(530, 600, 88, 195, rx=34),
        Ln("M272,775 L340,775 M540,775 L608,775", sw=SWD - 2),
    ]
    head = [
        C(690, 300, 62),                                   # domed top
        E(705, 405, 118, 122),
        E(640, 420, 42, 58),                               # ear
        Ln("M630,395 Q622,420 632,445", sw=SWD - 3),
        eye(735, 385, 1.15), cheek(765, 425),
        # trunk raised up and forward
        P("M735,462 C790,545 905,480 895,330 L845,326 C852,430 800,470 770,425 Z"),
        Ln("M847,350 L894,352 M850,390 L898,396 M842,428 L888,440", sw=SWD - 3),
        # curly tusks (in front of the trunk base)
        P("M712,478 C722,610 890,630 930,515 L892,503 C866,575 768,572 750,476 Z"),
        smile(705, 470, 18, 12),
    ]
    snowball = C(870, 288, 36)
    scene = [
        snow_ground(800),
        pine(110, 790, 0.85), pine(905, 760, 0.7),
        snowflake(320, 150), snowflake(520, 90, 0.8), snowflake(140, 260, 0.9),
        snowflake(760, 130), snowflake(930, 300, 0.8), snowflake(420, 230, 0.7),
        snowman_ball(820, 905, 34), snowman_ball(880, 925, 26), snowman_ball(850, 872, 22),
        snowflake(170, 960), snowflake(780, 950, 0.9),
        Ln("M600,920 Q680,900 760,915 M150,1000 Q260,985 340,1000", sw=SWD - 2),
    ]
    m = G(body + head + [snowball], x=-60, y=60, s=1.08)
    return page(scene + [m])


# -------------------------------------------------------------- 2 smilodon

def smilodon():
    cat = [
        E(690, 760, 26, 18),                                       # bobtail
        P("M405,500 Q335,560 330,700 Q328,805 385,812 L615,812 Q672,805 670,700 Q665,560 595,500 Z"),
        E(375, 760, 85, 65), E(625, 760, 85, 65),                  # haunches
        R(418, 620, 62, 195, rx=28), R(520, 620, 62, 195, rx=28),  # front legs
        E(449, 815, 46, 26), E(551, 815, 46, 26),                   # paws
        Ln("M436,810 L436,830 M462,810 L462,830 M538,810 L538,830 M564,810 L564,830", sw=SWD - 3),
        # head
        C(380, 255, 50), C(620, 255, 50),
        C(380, 262, 24, sw=SWD), C(620, 262, 24, sw=SWD),
        P("M350,380 Q330,250 500,230 Q670,250 650,380 Q680,420 640,450 Q600,520 500,525 "
          "Q400,520 360,450 Q320,420 350,380 Z"),
        Ln("M470,270 L478,300 M500,262 L500,296 M530,270 L522,300", sw=SWD - 2),
        E(500, 455, 82, 52),
        P("M484,428 L516,428 L500,446 Z", fill=INK, sw=SWD - 4),
        Ln("M500,446 L500,462 M500,462 Q482,476 468,466 M500,462 Q518,476 532,466", sw=SWD - 2),
        # two rounded sabre fangs
        P("M462,470 L458,548 Q470,566 480,548 L486,474 Z", sw=SWD - 1),
        P("M538,470 L542,548 Q530,566 520,548 L514,474 Z", sw=SWD - 1),
        eye(445, 370, 1.25), eye(555, 370, 1.25),
        cheek(405, 420), cheek(595, 420),
        Ln("M410,455 L340,445 M412,472 L344,482 M590,455 L660,445 M588,472 L656,482", sw=SWD - 3),
    ]
    scene = [
        sun(870, 140, 48), cloud(140, 110, 0.7),
        ground(1000),
        P("M210,1000 Q200,925 300,900 L700,900 Q800,915 790,1000 Z"),         # rock seat
        Ln("M260,960 Q310,945 360,960 M640,965 Q690,950 740,965", sw=SWD - 2),
        fern(110, 1000, 1.0, -10), fern(900, 1000, 0.95, 12),
        butterfly(150, 470, 0.95, -15), butterfly(860, 420, 0.75, 15),
        flower(170, 1085, 0.7, stem=0), flower(830, 1090, 0.7, stem=0),
        grass(480, 1095), grass(330, 1085), grass(660, 1088),
    ]
    return page(scene + [G(cat, x=-160, y=-166, s=1.32)])


# ------------------------------------------------------------- 3 dimetrodon

def dimetrodon():
    d = [
        # far legs
        R(555, 670, 50, 110, rx=24, rot=-18), R(330, 670, 50, 110, rx=24, rot=18),
        E(608, 780, 34, 16), E(320, 780, 34, 16),
        # tail
        P("M650,660 Q800,660 900,740 Q930,760 905,762 Q790,720 640,720 Z"),
        # sail (behind body) with scalloped spine tips
        P("M300,650 Q300,560 330,470 L350,420 L375,455 L400,385 L425,425 L452,360 L478,405 "
          "L505,350 L530,400 L556,365 L580,420 L605,395 L625,460 L645,450 Q665,560 660,650 Z"),
        Ln("M350,430 L360,640 M400,395 L410,640 M452,370 L458,640 M505,360 L505,640 "
           "M556,375 L552,640 M605,405 L598,640", sw=SWD - 2),
        # body
        E(480, 670, 210, 72),
        # near legs
        R(600, 680, 58, 120, rx=27, rot=-18), R(355, 685, 58, 120, rx=27, rot=18),
        E(660, 798, 40, 18), E(345, 803, 40, 18),
        Ln("M640,800 L640,815 M662,802 L662,817 M684,800 L684,815 "
           "M325,805 L325,820 M347,807 L347,822 M369,805 L369,820", sw=SWD - 3),
        # head
        P("M300,640 Q270,560 190,575 Q100,590 95,650 Q100,700 180,705 Q260,710 300,690 Z"),
        eye(185, 615, 1.1), cheek(225, 655),
        Dot(112, 625, 6),
        Ln("M110,668 Q160,690 215,672", sw=SWD - 1),
        Ln("M140,676 L144,688 M170,682 L172,694", sw=SWD - 3),
    ]
    scene = [
        sun(800, 170, 85, rays=12),
        cloud(250, 150, 0.85),
        ground(940),
        P("M120,940 Q110,840 260,815 L760,815 Q900,830 890,940 Z"),          # warm flat rock
        Ln("M200,880 Q260,865 320,880 M640,885 Q700,870 760,885", sw=SWD - 2),
        fern(70, 940, 0.95, -15), fern(940, 940, 1.0, 15),
        flower(150, 1030, 0.75, stem=0), flower(860, 1030, 0.75, stem=0),
        grass(500, 1035), grass(330, 1020), grass(700, 1025),
        butterfly(190, 380, 0.9, -10),
    ]
    return page(scene + [G(d, x=-40, y=-30, s=1.1)])


# ------------------------------------------------------------ 4 megatherium

def shaggy_ellipse(cx, cy, rx, ry, n=44, depth=0.06):
    """Ellipse outline with a soft zig-zag edge (shaggy fur)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1.0 if i % 2 == 0 else 1.0 - depth
        pts.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(1, n + 1):
        x, y = pts[i % n]
        d += f" L{x:.1f},{y:.1f}"
    return P(d + " Z")


def sloth_claws(x, y, s=1.0, rot=0):
    """Three huge curved claws pointing right and curling down (rounded tips)."""
    items = []
    for dy in (-26, 0, 26):
        items.append(P(f"M0,{dy - 9} Q60,{dy - 22} 84,{dy + 22} Q86,{dy + 34} 74,{dy + 30} "
                       f"Q56,{dy + 4} 0,{dy + 9} Z", sw=SWD - 1))
    return G(items, x, y, s, rot)


def megatherium():
    tree = [
        R(640, 160, 130, 790, rx=20),
        Ln("M675,250 Q690,290 676,330 M738,470 Q722,510 738,550 M680,700 Q694,740 682,780", sw=SWD - 2),
        C(560, 170, 95), C(720, 110, 110), C(860, 190, 95), C(700, 230, 90),
        leaf(560, 310, 0.8, -150), leaf(860, 320, 0.8, 150),
    ]
    sloth = [
        # massive tail resting on the ground (tripod)
        P("M360,720 Q250,820 200,945 L380,945 Q390,860 440,790 Z"),
        Ln("M260,880 Q300,870 330,885 M290,820 Q320,812 350,826", sw=SWD - 3),
        # stubby hind legs, feet turned in
        E(410, 905, 78, 48), E(560, 905, 78, 48),
        Ln("M440,925 L460,940 M460,915 L482,928 M530,925 L510,940 M510,915 L488,928", sw=SWD - 3),
        # shaggy body
        shaggy_ellipse(475, 640, 165, 270),
        E(475, 690, 95, 170, fill="none", sw=SWD - 2),
        # tiny round ears
        C(395, 300, 16, sw=SWD), C(535, 300, 16, sw=SWD),
        # head with long narrow tapering muzzle
        P("M385,330 Q378,250 465,240 Q552,250 545,330 Q540,380 505,430 Q480,465 465,465 "
          "Q450,465 425,430 Q390,380 385,330 Z"),
        # sloth eye-mask stripes
        E(424, 342, 36, 17, rot=-28, sw=SWD - 2), E(506, 342, 36, 17, rot=28, sw=SWD - 2),
        eye(430, 332, 0.75), eye(500, 332, 0.75),
        Dot(465, 440, 12),
        Ln("M452,454 Q465,462 478,454", sw=SWD - 3),
        cheek(410, 380, 0.8), cheek(520, 380, 0.8),
        # very long arms wrapped round the trunk
        P("M375,470 Q440,610 640,585 L652,640 Q430,672 335,505 Z"),
        sloth_claws(648, 612, 1.0, rot=10),
        P("M540,440 Q610,385 655,330 Q678,330 690,352 Q650,425 590,488 Z"),
        sloth_claws(676, 342, 0.95, rot=30),
    ]
    scene = [
        cloud(180, 110, 0.85), sun(150, 330, 48),
        ground(945),
        fern(110, 945, 0.9, -15), fern(905, 945, 0.9, 15),
        flower(140, 1040, 0.75, stem=0), flower(860, 1035, 0.75, stem=0),
        grass(500, 1045), grass(310, 1030), grass(700, 1030),
        butterfly(260, 560, 0.9, -15),
    ]
    return page(scene + tree + [G(sloth, x=0, y=0, s=1.0)])


# -------------------------------------------------------------- 5 glyptodon

def glyptodon():
    g = [
        # tail with rings and round club
        P("M270,625 Q180,630 120,665 L140,735 Q210,705 270,705 Z"),
        Ln("M228,630 L236,708 M182,645 L194,718", sw=SWD - 1),
        P("M70,650 L84,628 L100,648 L122,632 L130,656 L152,656 L144,680 L158,700 L136,712 "
          "L136,736 L112,728 L94,746 L84,722 L60,720 L68,698 L52,680 L74,672 Z"),
        C(105, 690, 22, sw=SWD - 2),
        # far legs
        R(330, 680, 70, 110, rx=26), R(600, 680, 70, 110, rx=26),
        # dome shell
        P("M240,700 Q230,420 500,380 Q770,420 760,700 Z"),
        # shell pattern: curved rows + dividers (big cells)
        Ln("M262,620 Q500,560 738,620", sw=SWD - 1),
        Ln("M290,520 Q500,465 710,520", sw=SWD - 1),
        Ln("M380,435 Q500,410 620,435", sw=SWD - 1),
        Ln("M340,700 L345,612 M440,700 L442,588 M560,700 L558,588 M660,700 L655,612 "
           "M380,590 L395,505 M500,580 L500,470 M620,590 L605,505 "
           "M440,490 L450,428 M560,490 L550,428", sw=SWD - 1),
        # rim band
        R(225, 690, 550, 40, rx=20),
        # near legs
        R(285, 700, 78, 105, rx=30), R(640, 700, 78, 105, rx=30),
        Ln("M296,790 L352,790 M651,790 L707,790", sw=SWD - 3),
        # head with little helmet
        E(770, 600, 20, 26, rot=-20),
        E(835, 650, 98, 80),
        P("M760,600 Q830,540 905,600 Q835,622 760,600 Z", sw=SWD - 1),
        Ln("M808,575 L812,604 M852,572 L850,606", sw=SWD - 3),
        eye(850, 645, 1.15), cheek(880, 685),
        Dot(920, 655, 7),
        smile(872, 698, 22, 12),
    ]
    scene = [
        sun(820, 160, 60), cloud(250, 150, 0.9), cloud(520, 100, 0.55),
        ground(820),
        Ln("M60,900 Q300,870 520,895 Q720,920 940,885", sw=SWD - 1),      # path edge
        fern(90, 820, 0.85, -12), palm(880, 820, 0.95),
        flower(200, 960, 0.8, stem=0), flower(700, 975, 0.75, stem=0), tulip(420, 950, 0.75),
        grass(560, 1010), grass(300, 1020), grass(830, 1000),
        butterfly(560, 260, 0.9, 10),
        rock(150, 1000, 0.6),
    ]
    return page(scene + [G(g, x=-20, y=20, s=1.05)])


# ------------------------------------------------------- 6 therizinosaurus

def long_claw(rot):
    """One very long, gently curved claw with a rounded tip, pointing up from (0, 0)."""
    return G(P("M-11,0 Q-24,-70 -8,-140 Q2,-152 12,-140 Q4,-70 11,0 Z", sw=SWD - 1), 0, 0, 1, rot)


def theri_arm():
    """Left arm: long, curved, feathery, three long claws. Mirror it for the right arm."""
    return [
        P("M415,470 Q330,450 280,360 Q262,392 272,420 Q248,428 256,458 Q278,462 288,484 "
          "Q280,508 306,516 Q328,508 342,528 Q350,552 378,548 Q394,532 418,548 Z"),
        P("M420,500 Q310,470 262,360 Q262,330 292,326 Q330,420 432,452 Z"),
        C(276, 336, 26, sw=SWD),
        G([long_claw(-28), long_claw(-4), long_claw(20)], 268, 318, 0.9, -18),
    ]


def therizino():
    t = [
        P("M640,690 Q770,676 850,610 Q862,630 846,654 Q790,730 650,762 Z"),
        Ln("M700,712 q12,-16 26,-6 M750,690 q12,-16 26,-6 M800,664 q10,-14 22,-6", sw=SWD - 3),
        P("M440,520 Q410,390 405,270 L470,262 Q478,390 530,500 Z"),
        R(405, 770, 82, 150, rx=34), R(525, 770, 82, 150, rx=34),
        P("M385,915 L370,942 L410,942 L420,925 L432,942 L468,942 L478,925 L490,942 L505,942 L492,915 Z", sw=SWD - 1),
        P("M510,915 L497,942 L532,942 L542,925 L554,942 L590,942 L600,925 L612,942 L628,942 L612,915 Z", sw=SWD - 1),
        P("M430,470 Q345,520 338,650 Q332,790 425,822 L585,822 Q678,790 672,650 "
          "Q665,520 580,470 Q505,445 430,470 Z"),
        E(505, 665, 98, 125, fill="none", sw=SWD - 2),
        Ln("M380,540 q14,-14 28,0 q14,-14 28,0 M582,540 q14,-14 28,0 q14,-14 28,0 "
           "M360,600 q12,-12 24,0 M626,600 q12,-12 24,0", sw=SWD - 3),
        P("M452,200 Q462,155 488,182 Q500,152 516,192 Q488,210 452,200 Z", sw=SWD - 1),
        E(430, 245, 66, 50),
        P("M368,236 Q322,244 316,262 Q348,272 372,262 Z", sw=SWD - 1),
        eye(440, 232, 1.0), cheek(466, 265), smile(386, 266, 12, 7, sw=SWD - 2),
    ]
    arm = theri_arm()
    t += arm + [G(arm, x=1000, y=0, s=1.0, flip=True)]
    scene = [
        cloud(110, 90, 0.6), cloud(890, 90, 0.6),
        ground(995),
        palm(90, 995, 1.0), fern(925, 995, 1.0, 15),
        flower(200, 1080, 0.7, stem=0), flower(820, 1080, 0.7, stem=0),
        grass(520, 1090), grass(330, 1080), grass(690, 1085),
    ]
    return page(scene + [G(t, x=-75, y=-60, s=1.15)])


# ---------------------------------------------------------- 7 amargasaurus

def _qpt(p0, p1, p2, t):
    x = (1 - t)**2 * p0[0] + 2 * (1 - t) * t * p1[0] + t**2 * p2[0]
    y = (1 - t)**2 * p0[1] + 2 * (1 - t) * t * p1[1] + t**2 * p2[1]
    dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0])
    dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
    n = math.hypot(dx, dy)
    return x, y, dx / n, dy / n


def spine_row(segs, ts, lengths, width=18, shift=0.0, tilt=0.35):
    """Tall spines growing out of the right-hand edge of a curve."""
    out = []
    for (seg, t), ln in zip(ts, lengths):
        x, y, tx, ty = _qpt(*segs[seg], min(1, t + shift))
        nx, ny = ty, -tx                       # normal pointing up/right
        # lean spines slightly backwards (towards the body)
        nx, ny = nx + tx * tilt, ny + ty * tilt
        k = math.hypot(nx, ny)
        nx, ny = nx / k, ny / k
        bx1, by1 = x - tx * width / 2 - nx * 10, y - ty * width / 2 - ny * 10
        bx2, by2 = x + tx * width / 2 - nx * 10, y + ty * width / 2 - ny * 10
        px, py = x + nx * ln, y + ny * ln
        out.append(P(f"M{bx1:.1f},{by1:.1f} Q{px - tx*6:.1f},{py - ty*6:.1f} {px:.1f},{py:.1f} "
                     f"Q{px + tx*6:.1f},{py + ty*6:.1f} {bx2:.1f},{by2:.1f} Z", sw=SWD - 1))
    return "".join(out)


def amargasaurus():
    segs = [((250, 215), (280, 300), (300, 380)), ((300, 380), (330, 500), (440, 560))]
    ts = [(0, 0.15), (0, 0.45), (0, 0.75), (1, 0.05), (1, 0.35), (1, 0.65)]
    a = [
        # tail
        P("M650,640 Q820,640 930,560 Q940,590 920,610 Q820,720 650,720 Z"),
        # far legs
        R(560, 680, 80, 160, rx=30), R(330, 680, 80, 160, rx=30),
        # back row of spines (taller, slightly offset)
        spine_row(segs, ts, [120, 135, 140, 130, 110, 80], width=20, shift=0.12),
        # body
        E(500, 650, 200, 115),
        # neck (rising to the left)
        P("M330,640 Q260,520 230,360 Q215,280 180,230 L250,215 Q280,300 300,380 Q330,500 440,560 Z"),
        # front row of spines
        spine_row(segs, ts, [95, 110, 115, 105, 90, 65], width=20),
        # head
        E(185, 210, 85, 60, rot=-10),
        eye(175, 192, 1.05), cheek(205, 232),
        Dot(116, 200, 6),
        smile(150, 238, 20, 10),
        # near legs
        R(600, 690, 88, 170, rx=34), R(370, 690, 88, 170, rx=34),
        Ln("M380,845 L448,845 M610,845 L678,845", sw=SWD - 3),
    ]
    scene = [
        volcano(800, 560, 0.75),
        cloud(160, 90, 0.7), cloud(470, 70, 0.45),
        ground(860),
        palm(905, 860, 0.7), fern(80, 860, 0.85, -12),
        flower(180, 960, 0.75, stem=0), flower(820, 980, 0.75, stem=0), tulip(520, 950, 0.75),
        grass(380, 1000), grass(660, 1010), grass(250, 1020),
        rock(700, 1000, 0.6),
    ]
    return page(scene + [G(a, x=0, y=30, s=1.0)])


# -------------------------------------------------------- 8 argentinosaurus

def argentinosaurus():
    a = [
        # tail sweeping right
        P("M700,600 Q860,600 960,700 Q970,730 940,725 Q840,660 700,690 Z"),
        # far legs
        R(640, 640, 100, 230, rx=40), R(380, 640, 100, 230, rx=40),
        # long neck rising to top-left (drawn first so the body hides its base)
        P("M420,600 Q250,420 220,260 Q205,190 190,150 L270,130 Q290,210 300,280 Q330,420 500,500 Z"),
        # huge body
        E(560, 590, 270, 175),
        Ln("M430,480 Q560,440 700,480", sw=SWD - 2),
        # head
        E(210, 130, 92, 64, rot=-12),
        eye(205, 110, 1.15), cheek(240, 150),
        Dot(135, 118, 7),
        smile(170, 158, 24, 14),
        # near legs (pillars)
        R(690, 660, 110, 245, rx=44), R(420, 660, 110, 245, rx=44),
        Ln("M432,885 L518,885 M702,885 L788,885", sw=SWD - 3),
        Ln("M445,905 L445,885 M475,905 L475,885 M505,905 L505,885 "
           "M715,905 L715,885 M745,905 L745,885 M775,905 L775,885", sw=SWD - 3),
    ]
    friends = [
        little_dino(250, 870, 0.75, flip=True),      # tiny friend at its feet (faces the giant)
        little_dino(910, 890, 0.6),
        # small bird resting on its back
        G([E(0, 0, 34, 24), C(-30, -22, 18), P("M-48,-24 L-64,-18 L-48,-14 Z", sw=SWD - 2),
           Dot(-32, -26, 4), Ln("M-4,-4 Q14,-24 30,-6", sw=SWD - 3)], 600, 405, 1.0),
    ]
    scene = [
        sun(830, 140, 55), cloud(560, 120, 0.8), cloud(880, 300, 0.55),
        ground(910),
        fern(80, 910, 0.8, -10),
        flower(150, 1010, 0.75, stem=0), flower(560, 1030, 0.7, stem=0), flower(840, 1015, 0.7, stem=0),
        grass(380, 1020), grass(700, 1030), grass(260, 1040),
    ]
    return page(scene + [G(a, x=0, y=20, s=1.0)] + [G(friends, x=0, y=20, s=1.0)])


# ------------------------------------------------------------ 9 coelophysis

def three_toes(x, y, s=1.0):
    return G(P("M-22,-6 L-44,16 Q-40,24 -30,20 L-12,8 L-6,24 Q2,30 10,22 L8,6 L28,18 Q38,20 38,10 L20,-6 Z",
               sw=SWD - 1), x, y, s)


def coelophysis():
    c = [
        P("M498,618 Q570,630 610,682 Q626,706 606,724 L572,762 Q556,770 548,752 L580,712 "
          "Q548,676 488,662 Z"),
        three_toes(566, 762, 0.8),
        P("M452,612 Q432,700 462,770 Q476,808 466,850 L506,850 Q518,804 510,754 Q502,690 520,628 Z"),
        three_toes(486, 852, 1.0),
        P("M140,512 Q300,560 432,552 Q500,544 556,556 Q584,500 598,438 Q610,382 662,372 "
          "L762,376 Q796,384 786,402 Q766,420 704,422 L652,430 Q628,452 618,502 "
          "Q608,560 612,600 Q602,652 522,662 Q462,668 432,632 Q300,604 140,512 Z"),
        Ln("M250,560 Q262,578 256,598 M330,572 Q344,592 338,612", sw=SWD - 3),
        Ln("M470,600 Q520,620 580,606", sw=SWD - 3),
        eye(668, 394, 0.95), cheek(676, 414, 0.7),
        Ln("M700,410 Q732,418 760,406", sw=SWD - 2),
        Dot(772, 388, 4),
        P("M566,572 Q536,538 520,500 Q530,488 542,496 Q556,534 584,560 Z", sw=SWD - 1),
        P("M598,568 Q616,532 632,506 Q650,500 652,516 Q634,546 614,580 Z", sw=SWD - 1),
        Ln("M644,506 L664,232", sw=SW),
        C(642, 508, 13, sw=SWD - 2),
        P("M440,256 Q500,120 690,126 Q830,132 905,200 Q840,258 700,266 Q560,276 440,256 Z"),
        Ln("M446,254 Q680,192 900,201", sw=SWD - 2),
        Ln("M540,228 L520,170 M620,212 L606,146 M700,200 L700,136 M780,198 L792,146 "
           "M560,224 L580,262 M640,210 L660,262 M720,204 L736,258 M800,200 L812,246", sw=SWD - 3),
    ]
    scene = [
        cloud(190, 110, 0.85),
        drop(120, 270), drop(250, 330), drop(90, 440), drop(300, 450),
        drop(900, 300), drop(870, 560), drop(800, 640), drop(100, 640),
        drop(230, 720), drop(900, 720), drop(380, 380),
        ground(945),
        puddle(470, 948, 210, 40),
        Ln("M240,925 Q220,895 190,890 M700,925 Q720,895 750,890", sw=SWD - 2),
        drop(185, 860, 0.7), drop(755, 860, 0.7),
        fern(90, 945, 0.9, -12), fern(925, 945, 0.85, 12),
        puddle(220, 1050, 90, 22), puddle(800, 1050, 80, 20),
        grass(520, 1065), grass(660, 1075),
    ]
    return page(scene + [G(c, x=-55, y=-30, s=1.1)])


# ------------------------------------------------------------ 10 woolly rhino

def woolly_rhino():
    r = [
        # far legs
        R(330, 620, 80, 170, rx=30), R(600, 615, 80, 175, rx=30),
        # tail
        Ln("M792,520 Q840,560 828,610", sw=SW), P("M814,604 L828,640 L842,604 Z", sw=SWD),
        # shaggy body facing left, scalloped belly
        P("M300,500 C300,380 450,340 580,345 C720,350 800,420 800,520 L800,610 "
          "Q780,660 757,615 Q735,662 712,615 Q690,662 667,615 Q645,662 622,615 Q600,662 577,615 "
          "Q555,662 532,615 Q510,662 487,615 Q465,662 442,615 Q420,662 397,615 Q375,662 352,615 "
          "Q330,650 300,610 Z"),
        Ln("M600,400 Q620,430 610,460 M690,420 Q710,450 700,480 M520,410 Q540,440 530,470", sw=SWD - 2),
        # near legs (walking)
        R(275, 610, 90, 190, rx=34, rot=-6), R(550, 610, 90, 190, rx=34, rot=6),
        Ln("M285,782 L355,782 M560,782 L630,782", sw=SWD - 3),
        # head (low, facing left)
        P("M330,430 Q260,400 200,440 Q130,480 140,560 Q150,620 230,620 Q320,615 360,560 Z"),
        # horns
        P("M168,470 Q120,380 150,300 Q175,390 205,452 Z"),
        P("M225,438 Q215,390 240,360 Q250,400 258,432 Z", sw=SWD - 1),
        # ear
        E(320, 430, 28, 40, rot=20),
        eye(240, 500, 1.1), cheek(205, 560),
        Dot(160, 545, 7),
        smile(185, 590, 20, 10),
    ]
    scene = [
        snow_ground(810),
        pine(100, 800, 0.75), pine(890, 790, 0.85), pine(980, 770, 0.55),
        snowflake(260, 140), snowflake(480, 90, 0.8), snowflake(720, 160),
        snowflake(140, 300, 0.85), snowflake(600, 250, 0.7), snowflake(880, 280, 0.8),
        snowflake(380, 220, 0.7),
        Ln("M140,930 Q260,910 380,930 M560,940 Q700,915 860,935", sw=SWD - 2),
        snowman_ball(760, 960, 26), snowman_ball(800, 975, 18),
        snowflake(200, 1020), snowflake(560, 1030, 0.9),
        # footprints in the snow
        E(420, 880, 18, 10, sw=SWD - 3), E(480, 900, 18, 10, sw=SWD - 3), E(540, 880, 18, 10, sw=SWD - 3),
    ]
    return page(scene + [G(r, x=-10, y=40, s=1.08)])


ITEMS = [
    ("Mammoth Plays in the Snow", mammoth, "Woolly mammoths had long, curly tusks."),
    ("Smilodon Shows Its Teeth", smilodon, "Smilodon was a big cat with long fangs."),
    ("Dimetrodon Suns Its Sail", dimetrodon, "Dimetrodon lived before the dinosaurs."),
    ("Megatherium Hugs a Tree", megatherium, "Megatherium was a giant ground sloth."),
    ("Glyptodon Rolls Along", glyptodon, "Glyptodon had a shell like a big dome."),
    ("Therizinosaurus Waves Its Claws", therizino, "Therizinosaurus had very long claws."),
    ("Amargasaurus Shows Its Spines", amargasaurus, "Amargasaurus had spines on its neck."),
    ("Argentinosaurus the Gentle Giant", argentinosaurus, "Argentinosaurus was one of the biggest dinosaurs."),
    ("Coelophysis Dances in the Rain", coelophysis, "Coelophysis was small, slim and fast."),
    ("Woolly Rhino Takes a Stroll", woolly_rhino, "Woolly rhinos had thick fur for the cold."),
]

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
        sun(830, 160, 62), cloud(210, 140, 0.9), cloud(560, 95, 0.55),
        ground(905),
        P("M250,905 Q240,820 330,800 L680,800 Q770,815 760,905 Z"),          # rock seat
        Ln("M300,850 Q350,835 400,850 M600,860 Q650,845 700,860", sw=SWD - 2),
        fern(130, 905, 1.0, -10), fern(880, 905, 0.9, 12), fern(190, 905, 0.7, 20),
        butterfly(170, 460, 0.95, -15),
        flower(150, 1000, 0.75, stem=0), flower(840, 1010, 0.8, stem=0),
        grass(480, 1010), grass(330, 970), grass(660, 985),
    ]
    return page(scene + [G(cat, x=0, y=-10, s=1.0)])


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

def claws(x, y, s=1.0, rot=0):
    """Three long curved claws hanging downward from (x, y)."""
    return G([P("M-26,0 Q-36,40 -18,70 Q-14,40 -10,0 Z", sw=SWD - 1),
              P("M-6,0 Q-12,46 6,78 Q8,44 10,0 Z", sw=SWD - 1),
              P("M14,0 Q14,40 32,68 Q30,36 30,0 Z", sw=SWD - 1)], x, y, s, rot)


def megatherium():
    tree = [
        R(640, 180, 130, 760, rx=20),
        Ln("M675,300 Q690,340 676,380 M735,520 Q720,560 735,600 M680,700 Q694,740 682,780", sw=SWD - 2),
        C(560, 190, 95), C(720, 130, 110), C(860, 210, 95), C(700, 250, 90),
        leaf(560, 330, 0.8, -150), leaf(860, 340, 0.8, 150),
    ]
    sloth = [
        # tail resting on ground
        P("M340,760 Q240,860 200,920 Q260,930 380,850 Z"),
        # body
        E(470, 640, 175, 250),
        E(465, 690, 105, 160, fill="none", sw=SWD - 2),
        Ln("M330,560 L345,575 M600,560 L585,575 M330,720 L344,734", sw=SWD - 3),
        # legs and big feet
        R(355, 790, 95, 130, rx=40), R(505, 790, 95, 130, rx=40),
        E(395, 925, 72, 32), E(565, 925, 72, 32),
        Ln("M350,925 L350,945 M380,930 L380,950 M580,930 L580,950 M610,925 L610,945", sw=SWD - 3),
        # left arm (low) hugging
        P("M340,500 Q250,580 300,660 Q320,690 350,670 Q320,600 380,540 Z"),
        # right arm reaching up the trunk
        P("M560,470 Q620,420 640,350 Q665,330 690,350 Q680,450 590,530 Z"),
        claws(668, 352, 1.0),
        # hugging arm across trunk
        P("M585,560 Q650,575 690,560 Q712,570 705,600 Q650,625 585,612 Z"),
        claws(690, 590, 0.95),
        # head
        E(380, 280, 18, 22, sw=SWD), E(530, 280, 18, 22, sw=SWD),
        E(455, 345, 100, 108),
        E(455, 418, 64, 56),
        Dot(455, 392, 13),
        smile(455, 428, 26, 14),
        eye(412, 322, 1.15), eye(498, 322, 1.15), cheek(392, 375), cheek(518, 375),
        Ln("M395,262 Q455,240 515,262", sw=SWD - 3),
    ]
    scene = [
        cloud(180, 120, 0.85), sun(170, 330, 50),
        ground(935),
        fern(120, 935, 0.9, -15), fern(900, 935, 0.9, 15),
        flower(140, 1030, 0.75, stem=0), flower(860, 1025, 0.75, stem=0),
        grass(500, 1035), grass(310, 1010), grass(700, 1015),
        butterfly(250, 520, 0.9, -15),
    ]
    return page(scene + tree + [G(sloth, x=-30, y=10, s=1.0)])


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

def big_claws(x, y, s=1.0, rot=0):
    return G([P("M0,0 Q40,-40 30,-130 Q50,-60 18,6 Z", sw=SWD - 1),
              P("M-18,0 Q0,-50 -20,-140 Q12,-70 0,8 Z", sw=SWD - 1),
              P("M-34,4 Q-40,-50 -72,-118 Q-30,-60 -18,10 Z", sw=SWD - 1)], x, y, s, rot)


def therizino():
    t = [
        # short feathered tail
        P("M630,690 Q760,680 810,620 Q800,670 830,684 Q790,740 640,760 Z"),
        # neck (behind body)
        P("M405,520 Q385,420 380,330 L470,320 Q475,420 530,480 Z"),
        # legs
        R(405, 770, 80, 150, rx=32), R(525, 770, 80, 150, rx=32),
        P("M385,915 Q445,895 500,915 L500,940 L385,940 Z", sw=SWD), P("M510,915 Q570,895 625,915 L625,940 L510,940 Z", sw=SWD),
        Ln("M420,918 L420,940 M455,915 L455,940 M545,915 L545,940 M580,918 L580,940", sw=SWD - 3),
        # round feathery body
        P("M355,600 Q350,450 470,440 Q600,435 640,560 Q665,640 650,720 Q640,800 545,812 "
          "L455,812 Q360,800 350,720 Q345,660 355,600 Z"),
        E(500, 650, 92, 120, fill="none", sw=SWD - 2),
        Ln("M600,500 L618,512 M620,560 L640,568 M365,560 L383,570", sw=SWD - 3),
        # head (small, beaked) with crest feathers
        P("M455,250 Q465,200 492,230 Q505,200 520,242 Q490,260 455,250 Z", sw=SWD - 1),
        E(425, 300, 88, 68),
        P("M345,302 Q298,310 293,328 Q330,342 358,328 Z", sw=SWD - 1),
        eye(437, 285, 1.15), cheek(466, 325), smile(372, 330, 14, 8, sw=SWD - 2),
        # left arm raised, with feather tuft
        P("M385,510 Q290,480 262,385 Q285,345 320,368 Q338,440 405,450 Z"),
        C(290, 372, 26, sw=SWD),
        big_claws(292, 352, 0.85, rot=-25),
        # right arm raised, waving
        P("M615,510 Q710,480 738,385 Q715,345 680,368 Q662,440 595,450 Z"),
        C(710, 372, 26, sw=SWD),
        big_claws(708, 352, 0.85, rot=25),
    ]
    scene = [
        sun(830, 140, 55), cloud(170, 130, 0.85),
        ground(945),
        palm(120, 945, 1.05), fern(900, 945, 1.0, 15), fern(840, 945, 0.75, -5),
        flower(200, 1035, 0.75, stem=0), flower(820, 1035, 0.75, stem=0),
        grass(520, 1040), grass(330, 1025), grass(690, 1030),
    ]
    return page(scene + [G(t, x=0, y=0, s=1.0)])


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

def coelophysis():
    c = [
        # long slim tail swept back
        P("M440,640 Q300,640 170,560 Q160,546 176,544 Q310,600 450,590 Z"),
        # standing leg (in the puddle)
        P("M452,630 Q446,760 462,852 L500,852 Q500,760 508,630 Z"),
        P("M440,848 Q480,830 528,848 L528,866 L440,866 Z", sw=SWD - 1),
        # dancing leg: knee up, foot pointed
        P("M528,630 Q548,760 566,852 L604,852 Q594,760 584,630 Z"),
        P("M556,848 Q600,830 646,848 L646,866 L556,866 Z", sw=SWD - 1),
        # neck (behind body)
        P("M490,610 Q525,500 585,420 L660,452 Q608,512 598,620 Z"),
        # slim body
        E(495, 610, 118, 80, rot=-15),
        Ln("M430,640 Q480,668 545,650", sw=SWD - 3),
        # head
        P("M575,415 Q600,355 660,360 Q735,362 760,392 Q740,420 670,425 Q600,440 575,415 Z"),
        eye(640, 390, 1.0), cheek(625, 418), smile(712, 410, 18, 8, sw=SWD - 2),
        Dot(748, 386, 4),
        # arm out, dancing
        P("M440,575 Q400,540 380,500 Q392,486 404,496 Q422,530 462,555 Z", sw=SWD - 1),
        # arm up holding the leaf umbrella
        P("M528,600 Q528,555 536,522 L562,522 Q560,556 566,596 Z", sw=SWD - 1),
        C(549, 516, 15, sw=SWD - 2),
        # leaf umbrella
        Ln("M548,506 L548,260", sw=SW),
        P("M400,270 Q470,140 548,145 Q640,148 700,270 Q660,250 625,268 Q590,240 548,262 "
          "Q505,240 470,266 Q435,250 400,270 Z"),
        Ln("M548,148 L548,262 M548,175 L490,240 M548,175 L606,240 M548,205 L450,262 M548,205 L646,262", sw=SWD - 3),
    ]
    scene = [
        cloud(220, 120, 1.0), cloud(830, 100, 0.8),
        drop(150, 260), drop(260, 330), drop(90, 420), drop(300, 470),
        drop(860, 240), drop(900, 380), drop(820, 470), drop(180, 600), drop(880, 590),
        drop(760, 300), drop(240, 720), drop(800, 680),
        ground(900),
        puddle(500, 900, 170, 36),
        Ln("M350,880 Q330,850 300,846 M650,880 Q670,850 700,846", sw=SWD - 2),
        drop(300, 826, 0.7), drop(700, 826, 0.7),
        fern(100, 900, 0.9, -12), fern(910, 900, 0.85, 12),
        puddle(200, 1000, 90, 22), puddle(800, 1010, 80, 20),
        grass(500, 1010), grass(640, 1030),
    ]
    return page(scene + [G(c, x=0, y=0, s=1.05)])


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

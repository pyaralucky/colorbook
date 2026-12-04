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
        P("M745,470 C800,520 885,450 875,330 L842,328 C848,420 805,465 768,430 Z"),
        Ln("M842,345 L874,348 M848,380 L880,385", sw=SWD - 3),
        # curly tusks
        P("M728,478 C748,575 870,585 902,495 L880,488 C858,548 768,548 752,470 Z"),
        smile(705, 470, 18, 12),
    ]
    snowball = C(862, 270, 34)
    scene = [
        snow_ground(800),
        pine(110, 790, 0.85), pine(905, 760, 0.7),
        snowflake(320, 150), snowflake(520, 90, 0.8), snowflake(140, 260, 0.9),
        snowflake(760, 130), snowflake(930, 300, 0.8), snowflake(420, 230, 0.7),
        snowman_ball(400, 880, 34), snowman_ball(460, 900, 26), snowman_ball(430, 860, 22),
        snowflake(170, 960), snowflake(780, 950, 0.9),
        Ln("M600,920 Q680,900 760,915 M150,1000 Q260,985 340,1000", sw=SWD - 2),
    ]
    m = G(body + head + [snowball], x=-60, y=60, s=1.08)
    return page(scene + [m])


# -------------------------------------------------------------- 2 smilodon

def smilodon():
    cat = [
        E(690, 760, 26, 18),                                       # bobtail
        P("M380,520 Q360,680 350,800 L650,800 Q640,680 620,520 Z"),  # body
        E(375, 760, 85, 65), E(625, 760, 85, 65),                  # haunches
        E(500, 690, 80, 110, fill="none", sw=SWD - 2),             # chest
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
        P("M560,700 Q590,740 570,790 L610,790 Q620,740 600,690 Z"),
        P("M330,700 Q300,740 320,790 L360,790 Q365,740 360,690 Z"),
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
        P("M590,700 Q630,740 615,800 L668,800 Q660,740 630,690 Z"),
        P("M360,705 Q330,745 345,805 L398,805 Q400,750 395,700 Z"),
        Ln("M350,800 L350,815 M372,800 L372,816 M622,795 L622,812 M645,795 L645,812", sw=SWD - 3),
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
    return G([P("M0,0 Q22,10 26,44 Q14,30 0,22 Z", sw=SWD - 1),
              P("M-14,4 Q4,18 4,52 Q-6,36 -18,26 Z", sw=SWD - 1),
              P("M-28,6 Q-12,22 -16,56 Q-24,38 -34,26 Z", sw=SWD - 1)], x, y, s, rot)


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
        P("M560,470 Q640,420 660,330 L700,340 Q690,450 590,530 Z"),
        claws(690, 316, 1.1, rot=200),
        # hugging arm across trunk
        P("M590,560 Q660,580 690,560 L700,600 Q650,630 585,610 Z"),
        claws(700, 590, 1.0, rot=-80),
        # head
        C(455, 340, 105),
        E(455, 395, 62, 44),
        Dot(455, 372, 12),
        smile(455, 405, 24, 14),
        eye(415, 320, 1.15), eye(500, 320, 1.15), cheek(395, 370), cheek(520, 370),
        C(372, 262, 22, sw=SWD), C(540, 262, 22, sw=SWD),
        leaf(480, 425, 0.55, 70),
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
        P("M260,640 Q180,640 130,670 L140,720 Q200,700 260,700 Z"),
        Ln("M215,642 L222,700 M175,652 L184,708", sw=SWD - 2),
        C(110, 695, 42),
        Ln("M90,672 L84,660 M118,655 L120,642 M136,675 L148,666", sw=SWD - 2),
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
        E(820, 650, 82, 68),
        P("M770,600 Q815,560 870,598 Q820,612 770,600 Z", sw=SWD - 1),
        E(785, 590, 18, 24, rot=-20),
        eye(835, 640, 1.0), cheek(860, 675),
        Dot(892, 650, 6),
        smile(855, 690, 18, 10),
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
        P("M640,700 Q760,690 800,640 Q790,690 820,700 Q780,740 650,760 Z"),
        # legs
        R(400, 780, 78, 150, rx=30), R(530, 780, 78, 150, rx=30),
        P("M380,925 Q440,900 490,925 L490,945 L380,945 Z", sw=SWD), P("M512,925 Q570,900 620,925 L620,945 L512,945 Z", sw=SWD),
        Ln("M415,925 L415,945 M450,925 L450,945 M548,925 L548,945 M583,925 L583,945", sw=SWD - 3),
        # pot-bellied feathery body with scalloped hem
        P("M360,560 Q330,420 470,410 Q620,410 650,560 Q680,690 650,790 "
          "Q630,820 610,792 Q590,822 568,792 Q546,822 524,792 Q502,822 480,792 Q458,822 436,792 "
          "Q414,822 392,792 Q370,815 352,790 Q330,690 360,560 Z"),
        E(500, 640, 95, 125, fill="none", sw=SWD - 2),
        # neck
        P("M440,440 Q420,330 400,260 L470,250 Q480,330 520,430 Z"),
        Ln("M430,330 L450,322 M436,380 L460,372", sw=SWD - 3),
        # head (small, beaked)
        E(420, 220, 80, 62),
        P("M345,220 Q300,232 296,250 Q330,262 360,250 Z", sw=SWD - 1),
        P("M460,165 Q480,120 500,160 Q520,130 528,172 Q500,190 460,175 Z", sw=SWD - 1),  # crest feathers
        eye(430, 205, 1.05), cheek(455, 240), smile(375, 248, 14, 8, sw=SWD - 2),
        # left arm raised, feathered
        P("M390,470 Q300,450 250,360 L290,330 Q330,410 410,420 Z"),
        P("M300,430 Q270,470 240,440 Q260,420 250,395 Z", sw=SWD - 1),
        big_claws(268, 340, 0.9, rot=-30),
        # right arm raised, waving
        P("M610,470 Q700,450 750,360 L710,330 Q670,410 590,420 Z"),
        P("M700,430 Q730,470 760,440 Q740,420 750,395 Z", sw=SWD - 1),
        big_claws(732, 340, 0.9, rot=30),
    ]
    scene = [
        sun(830, 140, 55), cloud(170, 130, 0.85),
        ground(945),
        palm(120, 945, 1.05), fern(900, 945, 1.0, 15), fern(840, 945, 0.75, -5),
        flower(200, 1035, 0.75, stem=0), flower(820, 1035, 0.75, stem=0),
        grass(520, 1040), grass(330, 1025), grass(690, 1030),
        Ln("M160,330 Q140,300 170,280 M840,330 Q860,300 830,280", sw=SWD - 2),   # little wave marks
    ]
    return page(scene + [G(t, x=0, y=0, s=1.0)])


# ---------------------------------------------------------- 7 amargasaurus

def amargasaurus():
    a = [
        # tail
        P("M650,640 Q820,640 930,560 Q940,590 920,610 Q820,720 650,720 Z"),
        # far legs
        R(560, 680, 80, 160, rx=30), R(330, 680, 80, 160, rx=30),
        # back row of neck spines (taller, behind)
        P("M300,420 L282,250 L318,410 Z", sw=SWD - 2),
        P("M250,330 L215,170 L268,322 Z", sw=SWD - 2),
        P("M215,250 L170,110 L232,246 Z", sw=SWD - 2),
        P("M355,500 L345,350 L378,495 Z", sw=SWD - 2),
        P("M420,560 L420,440 L446,560 Z", sw=SWD - 2),
        # body
        E(500, 650, 200, 115),
        # neck (rising to the left)
        P("M360,600 Q260,520 230,360 Q215,280 180,230 L250,210 Q280,300 300,380 Q330,500 430,560 Z"),
        # front row of neck spines
        P("M318,440 L310,290 L340,432 Z", sw=SWD - 2),
        P("M276,350 L250,200 L294,340 Z", sw=SWD - 2),
        P("M240,268 L210,140 L256,262 Z", sw=SWD - 2),
        P("M380,515 L380,385 L404,512 Z", sw=SWD - 2),
        P("M445,565 L450,465 L470,567 Z", sw=SWD - 2),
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
        volcano(770, 560, 1.0),
        sun(150, 120, 0), cloud(150, 90, 0.7),
        ground(860),
        palm(880, 860, 0.8), fern(80, 860, 0.85, -12),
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
        # huge body
        E(560, 590, 270, 175),
        Ln("M420,470 Q560,430 700,470", sw=SWD - 2),
        # long neck rising to top-left
        P("M380,520 Q250,420 220,260 Q205,190 190,150 L270,130 Q290,210 300,280 Q330,420 450,470 Z"),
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
        # tail (long, slim, swept back-left and up)
        P("M440,610 Q320,600 210,520 Q190,505 205,495 Q330,560 450,560 Z"),
        # standing leg (in puddle)
        P("M500,660 Q490,760 500,850 L540,850 Q545,760 540,660 Z"),
        P("M480,850 Q520,830 570,850 L570,868 L480,868 Z", sw=SWD - 1),
        # kicked-up leg
        P("M570,650 Q650,700 700,760 L730,735 Q680,670 600,620 Z"),
        P("M700,760 Q735,790 760,770 L740,735 Z", sw=SWD - 1),
        # slim body
        E(510, 600, 100, 70, rot=-25),
        E(530, 610, 48, 34, rot=-25, fill="none", sw=SWD - 3),
        # neck
        P("M540,560 Q560,470 590,410 L640,425 Q610,490 590,570 Z"),
        # head
        E(640, 380, 72, 46, rot=-15),
        P("M700,360 Q760,352 770,372 Q740,392 700,392 Z", sw=SWD - 1),
        eye(640, 365, 1.0), cheek(660, 400), smile(712, 384, 16, 8, sw=SWD - 2),
        # arm reaching up holding leaf stem
        P("M545,560 Q580,500 600,460 L620,474 Q600,520 570,580 Z", sw=SWD - 1),
        # other arm out, dancing
        P("M500,560 Q440,520 410,470 L432,456 Q460,500 516,532 Z", sw=SWD - 1),
        Ln("M410,470 L396,460 M412,462 L404,446", sw=SWD - 3),
        # leaf umbrella held overhead
        Ln("M610,468 L640,250", sw=SW),
        P("M480,270 Q560,140 640,150 Q760,160 800,270 Q760,250 720,268 Q680,240 640,262 "
          "Q600,240 560,266 Q520,248 480,270 Z"),
        Ln("M640,152 L640,262 M640,180 L580,240 M640,180 L700,240 M640,210 L540,262 M640,210 L740,262", sw=SWD - 3),
    ]
    scene = [
        cloud(220, 130, 1.0), cloud(800, 100, 0.8),
        drop(150, 260), drop(260, 330), drop(380, 240), drop(90, 420), drop(300, 470),
        drop(860, 240), drop(900, 380), drop(820, 450), drop(180, 600), drop(880, 560),
        drop(420, 400), drop(750, 520),
        ground(900),
        puddle(530, 900, 170, 36),
        Ln("M380,880 Q360,850 330,846 M690,880 Q710,850 740,846", sw=SWD - 2),  # splashes
        drop(330, 830, 0.7), drop(740, 830, 0.7),
        fern(110, 900, 0.9, -12), fern(910, 900, 0.85, 12),
        puddle(200, 1000, 90, 22), puddle(800, 1010, 80, 20),
        grass(500, 1010), grass(640, 1030),
    ]
    return page(scene + [G(c, x=-20, y=0, s=1.05)])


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
        # shoulder hump fur
        P("M420,380 Q470,330 540,350 Q500,360 470,395 Z", sw=SWD - 1),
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

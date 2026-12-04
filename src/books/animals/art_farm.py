"""Farm animals (10)."""
from lib import *


def cow():
    # Cow smelling flowers in a meadow
    body = [
        # legs (back)
        R(330, 640, 56, 150, rx=24), R(560, 640, 56, 150, rx=24),
        # tail
        Ln("M700,560 Q770,600 760,690", sw=SW), E(762, 705, 16, 24),
        # body
        R(280, 460, 440, 260, rx=120),
        # spots
        P("M380,480 Q440,470 450,530 Q440,590 380,580 Q340,540 380,480 Z", sw=SWD),
        P("M580,600 Q640,590 650,640 Q620,690 570,670 Q545,630 580,600 Z", sw=SWD),
        # udder
        P("M480,712 Q520,770 560,712 Z", sw=SWD),
        # front legs
        R(380, 650, 56, 150, rx=24), R(610, 650, 56, 150, rx=24),
        # hooves
        Ln("M382,770 L434,770 M612,770 L664,770 M332,760 L384,760 M562,760 L614,760", sw=SWD),
    ]
    head = [
        # horns
        P("M215,330 Q190,280 215,260 Q230,300 245,320 Z", sw=SWD),
        P("M345,320 Q360,280 385,268 Q395,300 365,335 Z", sw=SWD),
        # ears
        E(170, 370, 52, 24, rot=-20), E(430, 360, 52, 24, rot=20),
        # head
        E(300, 400, 120, 110),
        # muzzle
        E(300, 470, 110, 66),
        Dot(260, 470, 10), Dot(340, 470, 10),
        smile(300, 500, 30, 18),
        eye(255, 380), eye(345, 380),
        # forelock
        Ln("M280,295 Q300,320 320,295", sw=SWD),
    ]
    scene = [
        sun(840, 150, 62), cloud(230, 130, 0.95), cloud(560, 90, 0.6),
        ground(930),
        flower(110, 730, 1.15), tulip(880, 760, 1.15),
        butterfly(700, 300, 1.1, rot=15),
        flower(170, 1010, 0.8, stem=0), flower(820, 1020, 0.75, stem=0),
        grass(480, 1040), grass(330, 990), grass(650, 1000),
    ]
    cow_ = G(body + head, x=-130, y=-30, s=1.3)
    return page(scene + [cow_])



# ------------------------------------------------------------------ helpers

def fluff(cx, cy, rx, ry, n=12, bump=0.22, sw=SW, fill=PAPER):
    """Scalloped (woolly / cloudy) closed shape around an ellipse."""
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        k = 1 + bump * 1.6
        qx, qy = cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)
        d += f" Q{qx:.1f},{qy:.1f} {pts[i+1][0]:.1f},{pts[i+1][1]:.1f}"
    return P(d + " Z", fill=fill, sw=sw)


def apple(x, y, s=1.0):
    return (P(f"M{x},{y - 22*s} Q{x - 30*s},{y - 40*s} {x - 34*s},{y - 6*s} "
              f"Q{x - 30*s},{y + 34*s} {x},{y + 28*s} Q{x + 30*s},{y + 34*s} {x + 34*s},{y - 6*s} "
              f"Q{x + 30*s},{y - 40*s} {x},{y - 22*s} Z", sw=SWD) +
            Ln(f"M{x},{y - 22*s} Q{x + 2*s},{y - 38*s} {x + 8*s},{y - 44*s}", sw=SWD - 1) +
            P(f"M{x + 6*s},{y - 34*s} Q{x + 26*s},{y - 50*s} {x + 34*s},{y - 36*s} "
              f"Q{x + 20*s},{y - 26*s} {x + 6*s},{y - 34*s} Z", sw=SWD - 2))


def fence(x0, x1, y, h=150, posts=5):
    out = []
    step = (x1 - x0) / (posts - 1)
    out.append(R(x0 - 10, y - h * 0.75, x1 - x0 + 20, 26, rx=8, sw=SWD))
    out.append(R(x0 - 10, y - h * 0.35, x1 - x0 + 20, 26, rx=8, sw=SWD))
    for i in range(posts):
        px = x0 + i * step
        out.append(P(f"M{px - 20},{y} L{px - 20},{y - h} L{px},{y - h - 22} L{px + 20},{y - h} L{px + 20},{y} Z", sw=SWD))
    return "".join(out)


def cattail(x, y, s=1.0, h=230):
    return (Ln(f"M{x},{y} Q{x + 10*s},{y - h*0.5*s} {x + 4*s},{y - h*s}", sw=SWD) +
            R(x - 10*s, y - h*s * 0.95, 26*s, 70*s, rx=13*s, sw=SWD) +
            P(f"M{x - 4*s},{y} Q{x - 40*s},{y - 80*s} {x - 30*s},{y - 150*s} "
              f"Q{x - 18*s},{y - 80*s} {x + 2*s},{y - 30*s} Z", sw=SWD))


def lilypad(x, y, s=1.0):
    return P(f"M{x},{y} L{x + 50*s},{y - 8*s} A{60*s},{24*s} 0 1,1 {x + 40*s},{y + 14*s} Z", sw=SWD)


# ---------------------------------------------------------------- the pages

def pig():
    # Front-facing pig sitting in a mud puddle, splashing
    puddle = [
        P("M90,900 Q60,820 230,800 Q500,770 770,800 Q950,820 910,900 "
          "Q880,990 500,990 Q120,990 90,900 Z"),
        Ln("M200,930 Q260,950 330,935 M640,950 Q700,965 760,940", sw=SWD),
    ]
    drops = [
        P("M160,700 Q140,740 160,760 Q180,740 160,700 Z", sw=SWD),
        P("M110,780 Q95,805 110,820 Q125,805 110,780 Z", sw=SWD),
        P("M840,690 Q820,730 840,750 Q860,730 840,690 Z", sw=SWD),
        P("M895,775 Q880,800 895,815 Q910,800 895,775 Z", sw=SWD),
        C(220, 650, 16, sw=SWD), C(790, 640, 18, sw=SWD), C(860, 600, 11, sw=SWD), C(150, 610, 12, sw=SWD),
    ]
    body = [
        # back legs (sitting, feet forward)
        E(330, 870, 80, 50), E(670, 870, 80, 50),
        Ln("M300,900 L310,870 M360,900 L350,870", sw=SWD),
        Ln("M640,900 L650,870 M700,900 L690,870", sw=SWD),
        # body
        E(500, 740, 230, 190),
        E(500, 780, 130, 110, fill="none", sw=SWD - 2),
        # front legs raised splashing
        P("M300,640 Q200,600 170,540 Q160,505 200,500 Q240,505 260,560 Q300,610 330,620 Z"),
        Ln("M178,520 L200,540", sw=SWD),
        P("M700,640 Q800,600 830,540 Q840,505 800,500 Q760,505 740,560 Q700,610 670,620 Z"),
        Ln("M822,520 L800,540", sw=SWD),
    ]
    head = [
        # ears
        P("M310,330 Q260,210 320,190 Q390,220 410,300 Z"),
        P("M690,330 Q740,210 680,190 Q610,220 590,300 Z"),
        E(500, 440, 210, 175),
        Ln("M330,250 Q345,240 360,270 M670,250 Q655,240 640,270", sw=SWD - 2),
        E(500, 490, 90, 62),
        E(470, 490, 14, 22, fill=INK, sw=0), E(530, 490, 14, 22, fill=INK, sw=0),
        eye(420, 400, 1.1), eye(580, 400, 1.1),
        smile(500, 570, 46, 30),
        cheek(370, 480), cheek(630, 480),
        # mud spots
        P("M590,330 Q630,320 640,350 Q620,375 590,360 Z", sw=SWD - 2),
    ]
    tail = [Ln("M720,780 Q780,770 770,740 Q760,715 740,735 Q735,760 780,760", sw=SW)]
    scene = [sun(820, 160, 58), cloud(220, 170, 0.9), cloud(520, 120, 0.55),
             grass(80, 1050), grass(930, 1050), flower(140, 1060, 0.6, stem=0)]
    return page(scene + puddle + tail + body + head + drops)


def sheep():
    # Sheep lying in the grass, looking up at the clouds
    sheep_ = [
        # folded legs
        R(330, 820, 90, 50, rx=25), R(600, 820, 90, 50, rx=25),
        fluff(520, 720, 270, 150, n=14, bump=0.18),
        # tail tuft
        fluff(790, 700, 40, 36, n=7),
        # head looking up-left
        E(255, 545, 70, 32, rot=-35),           # ear back
        E(270, 640, 110, 125, rot=-15),
        fluff(305, 535, 80, 46, n=8, bump=0.25),  # top wool
        E(395, 600, 66, 30, rot=30),            # ear front
        eye(230, 610), eye(300, 595),
        Dot(200, 690, 7), Dot(240, 685, 7),
        smile(225, 715, 26, 14),
        cheek(185, 650, 0.8),
    ]
    scene = [
        fluff(230, 180, 120, 55, n=10), fluff(600, 120, 90, 42, n=8), fluff(800, 290, 110, 50, n=9),
        ground(900),
        flower(120, 840, 0.75, stem=50), tulip(930, 850, 0.8) if False else "",
        grass(150, 990), grass(500, 1020), grass(820, 990), tulip(890, 820, 0.8),
        flower(330, 1040, 0.7, stem=0), flower(680, 1050, 0.7, stem=0),
    ]
    return page(scene + [G(sheep_, x=-90, y=-150, s=1.15)])


def horse():
    # Horse galloping to the left across a meadow
    def leg(x, y, rot, w=66, h=200):
        return G([R(-w/2, 0, w, h, rx=w/2 - 2),
                  R(-w/2 - 5, h - 40, w + 10, 50, rx=16)], x, y, rot=rot)
    horse_ = [
        # far legs
        leg(440, 575, 48, w=60, h=190), leg(690, 575, -48, w=60, h=190),
        # flowing tail
        G([P("M745,495 C820,430 920,450 940,530 C945,600 900,650 860,665 "
             "C880,610 860,575 835,565 C850,620 820,660 785,675 C800,620 790,580 755,565 Z"),
           Ln("M790,505 Q870,490 905,545 M780,540 Q830,545 850,590", sw=SWD - 2)], x=40, y=-55),
        # near legs
        leg(405, 590, 30), leg(705, 590, -30),
        # mane locks behind the neck
        E(435, 240, 40, 64, rot=-35), E(472, 300, 40, 64, rot=-35),
        E(508, 360, 40, 64, rot=-35), E(545, 418, 40, 62, rot=-40),
        # smooth neck
        P("M350,560 C320,470 300,390 305,300 L410,250 C420,350 460,430 545,470 Z"),
        # body
        E(565, 540, 240, 125),
        # short pointed ears
        P("M345,205 L352,128 L392,200 Z"), P("M380,205 L405,135 L425,215 Z"),
        Ln("M360,190 L362,160 M398,195 L405,168", sw=SWD - 3),
        # long elegant head: skull top-right, muzzle down-left
        P("M430,265 Q420,185 345,182 Q275,185 235,255 Q195,320 180,370 "
          "Q165,440 230,452 Q290,460 320,410 Q350,350 430,300 Z"),
        Ln("M205,425 Q235,435 260,425", sw=SWD - 1),
        E(205, 390, 9, 13, rot=-30, fill=INK, sw=0),
        eye(345, 255, 1.05), cheek(370, 315, 0.8),
        # forelock
        P("M335,182 Q370,160 400,190 Q375,200 360,228 Q345,205 335,182 Z", sw=SWD),
    ]
    scene = [
        sun(160, 130, 55), cloud(580, 130, 0.85), cloud(850, 250, 0.6),
        ground(930),
        bush(870, 930, 0.7), flower(110, 850, 0.8, stem=60),
        grass(300, 1000), grass(600, 1035), grass(860, 1010),
        flower(450, 1055, 0.7, stem=0), flower(750, 1065, 0.6, stem=0),
    ]
    return page(scene + [G(horse_, x=-70, y=-40, s=1.13)])

def goat():
    # Goat standing proudly on top of a rocky hill
    hill = [P("M40,1060 Q120,760 360,700 Q520,670 640,720 Q860,800 960,1060 Z"),
            rock(200, 1000, 0.8), rock(800, 1010, 0.9),
            Ln("M300,820 Q330,800 360,820 M610,800 Q640,780 670,800", sw=SWD),
            grass(470, 1010), flower(620, 960, 0.6, stem=0)]

    def leg(x, y, h=180):
        return R(x, y, 52, h, rx=22) + Ln(f"M{x},{y + h - 30} L{x + 52},{y + h - 30}", sw=SWD)
    goat_ = [
        leg(370, 520), leg(610, 520),
        P("M270,360 Q330,330 380,300 Q420,380 480,400 L430,520 Q340,480 290,410 Z"),
        P("M700,410 Q750,360 740,320 Q705,355 685,400 Z"),
        E(530, 450, 200, 110),
        leg(420, 525), leg(660, 520),
        P("M300,205 Q330,110 425,115 Q380,140 360,215 Z"),
        P("M245,205 Q250,110 330,100 Q295,130 290,215 Z"),
        E(175, 265, 58, 22, rot=-20), E(405, 265, 58, 22, rot=20),
        E(290, 295, 92, 105),
        E(290, 370, 56, 40),
        Ln("M272,365 L278,375 M308,365 L302,375", sw=SWD),
        smile(290, 388, 16, 8, sw=SWD - 1),
        P("M265,405 Q290,470 315,405 Z"),
        eye(252, 280), eye(328, 280),
    ]
    scene = [sun(820, 180, 60), cloud(560, 110, 0.7), cloud(160, 130, 0.6),
             butterfly(830, 460, 0.9, rot=10)]
    return page(scene + hill + goat_)

def hen():
    # Hen sitting on a straw nest with eggs, by the fence
    hen_ = [
        E(730, 360, 40, 95, rot=30), E(780, 410, 40, 95, rot=55), E(800, 480, 38, 85, rot=80),
        P("M320,300 Q300,240 340,240 Q350,200 390,220 Q420,200 430,250 Q455,265 440,300 Z"),
        P("M265,430 Q250,300 360,285 Q460,280 470,400 Q530,450 620,440 Q700,430 740,380 "
          "Q830,470 770,600 Q720,720 520,730 Q300,730 260,600 Q240,520 265,430 Z"),
        P("M262,370 L200,395 L265,415 Z"),
        P("M262,420 Q245,480 280,480 Q300,460 285,418 Z"),
        eye(330, 360, 1.1), cheek(370, 420),
        P("M450,560 Q560,480 690,540 Q670,650 560,680 Q600,630 560,615 Q510,640 450,560 Z"),
        Ln("M560,615 Q610,595 655,600", sw=SWD - 2),
    ]
    eggs = [E(240, 760, 52, 66, rot=-20), E(770, 760, 52, 66, rot=20)]
    nest = [
        P("M130,790 Q500,750 870,790 Q860,930 500,940 Q140,930 130,790 Z"),
        Ln("M190,830 Q350,860 520,840 M480,885 Q640,895 800,845 M240,895 Q330,885 420,900", sw=SWD),
        Ln("M140,795 L100,770 M860,795 L905,770 M300,930 L280,965 M700,930 L730,965", sw=SWD),
    ]
    scene = [fence(80, 920, 640, h=170, posts=6), sun(830, 140, 55), cloud(280, 130, 0.8),
             grass(120, 1010), grass(880, 1010), flower(500, 1020, 0.7, stem=0)]
    return page(scene + hen_ + eggs + nest)

def duck():
    # Duck swimming happily on the pond
    duck_ = [
        C(385, 430, 110),
        # beak
        P("M285,440 Q210,430 190,460 Q230,490 300,480 Z"),
        Ln("M200,462 Q240,465 290,462", sw=SWD - 2),
        eye(355, 405, 1.05), cheek(405, 465),
        Ln("M395,322 Q385,284 415,274 M410,326 Q415,294 445,294", sw=SWD),
        # body
        P("M300,640 Q300,520 430,520 L600,520 Q690,450 760,420 Q740,520 720,560 "
          "Q760,700 600,740 L400,740 Q300,730 300,640 Z"),
        # wing
        P("M450,590 Q560,540 660,580 Q640,660 540,670 Q470,660 450,590 Z"),
        Ln("M500,630 Q560,620 610,630", sw=SWD - 2),
    ]
    water = [
        R(40, 680, 920, 380, rx=40, fill=PAPER, sw=0),
        waves(700, 60, 940, amp=20, n=6),
        waves(820, 140, 860, amp=16, n=5),
        waves(940, 80, 920, amp=16, n=6),
        lilypad(130, 880, 1.0), lilypad(780, 1010, 1.1),
        flower(770, 870, 0.7, stem=0),
        bubble(250, 1010, 16), bubble(600, 880, 12),
    ]
    scene = [cattail(860, 700, 1.0), cattail(920, 700, 0.8, h=200), cattail(100, 700, 0.9, h=210),
             sun(820, 150, 55), cloud(250, 150, 0.85), cloud(560, 230, 0.55)]
    return page(scene + duck_ + water)


def bunny():
    # Front-facing bunny hugging a giant carrot
    bunny_ = [
        # feet
        E(380, 960, 80, 42), E(620, 960, 80, 42),
        Ln("M340,960 L345,985 M380,958 L380,990 M420,960 L415,985", sw=SWD - 2),
        Ln("M580,960 L585,985 M620,958 L620,990 M660,960 L655,985", sw=SWD - 2),
        # body
        E(500, 790, 190, 190),
        E(500, 830, 110, 120, fill="none", sw=SWD - 2),
        # ears
        E(400, 190, 55, 150, rot=-12), E(410, 205, 26, 110, rot=-12, sw=SWD),
        E(610, 190, 55, 150, rot=14), E(602, 205, 26, 110, rot=14, sw=SWD),
        # head
        E(505, 450, 175, 150),
        eye(440, 430, 1.1), eye(570, 430, 1.1),
        P("M490,480 L520,480 L505,500 Z", sw=SWD - 1),
        w_mouth(505, 505, 16),
        cheek(390, 490), cheek(620, 490),
        Ln("M360,500 L290,490 M360,515 L295,525 M650,500 L720,490 M650,515 L715,525", sw=SWD - 3),
    ]
    carrot = [
        P("M640,580 Q700,560 720,620 L430,1030 Q400,1050 400,1010 Z"),
        Ln("M585,690 L625,710 M530,780 L575,795 M480,860 L520,880", sw=SWD - 1),
        P("M680,590 Q690,500 640,470 Q700,480 715,560 Z"),
        P("M690,600 Q760,520 820,530 Q760,560 720,610 Z"),
        P("M700,610 Q790,600 820,640 Q760,640 712,628 Z"),
    ]
    paws = [E(470, 760, 44, 34, rot=-30), E(620, 790, 44, 34, rot=20)]
    scene = [sun(150, 150, 50), cloud(820, 160, 0.75), flower(120, 870, 0.9), tulip(890, 880, 0.9),
             grass(230, 1020), grass(780, 1020), Ln("M100,1000 L920,1000", sw=SW)]
    return page(scene + bunny_ + carrot + paws)


def donkey():
    # Donkey carrying a basket of apples past an apple tree
    donkey_ = [
        R(340, 600, 52, 190, rx=22), R(600, 600, 52, 190, rx=22),
        P("M390,520 Q340,430 300,340 L410,300 Q440,400 480,460 Z"),
        Ln("M715,510 Q770,560 755,640", sw=SW), P("M742,635 Q755,690 778,635 Z", sw=SWD),
        E(520, 520, 210, 120),
        R(385, 610, 52, 190, rx=22), R(640, 605, 52, 190, rx=22),
        Ln("M340,760 L392,760 M600,760 L652,760 M385,770 L437,770 M640,765 L692,765", sw=SWD),
        E(255, 165, 36, 95, rot=-20), E(247, 172, 16, 64, rot=-20, sw=SWD - 2),
        E(365, 155, 36, 95, rot=18), E(360, 165, 16, 64, rot=18, sw=SWD - 2),
        E(300, 300, 105, 95),
        E(255, 370, 88, 60, rot=-10),
        Dot(220, 365, 8), Dot(275, 360, 8), smile(250, 395, 24, 12),
        eye(278, 280), eye(348, 280), cheek(360, 330, 0.8),
        P("M295,215 Q325,190 350,218 Q328,240 300,235 Z", sw=SWD),
        P("M440,440 L650,440 L630,620 Q540,650 460,620 Z"),
        Ln("M445,500 L645,500 M452,560 L638,560 M510,445 L512,635 M585,445 L580,635", sw=SWD - 2),
    ]
    apples_in = [apple(480, 425, 1.0), apple(550, 405, 1.05), apple(615, 425, 1.0)]
    scene = [
        sun(830, 150, 58), cloud(520, 120, 0.75), butterfly(800, 420, 0.9, rot=12),
        bush(860, 890, 0.75), apple(830, 830, 0.7), apple(890, 800, 0.7),
        ground(890),
        apple(140, 940, 0.85), apple(880, 970, 0.85),
        grass(300, 1000), grass(620, 1020), flower(470, 1050, 0.6, stem=0),
    ]
    return page(scene + [G(donkey_[:-2] + apples_in + donkey_[-2:], x=-20, y=40, s=1.0)])

def rooster():
    # Rooster crowing on a wooden fence post at sunrise
    sunrise = [
        Ln("M590,700 L550,590 M680,680 L700,560 M770,690 L850,600 M840,750 L930,710", sw=SW),
        C(690, 800, 140),
    ]
    hills = [P("M40,1010 L40,870 Q250,700 520,810 Q720,710 960,830 L960,1010 Z", sw=0),
             Ln("M40,870 Q250,700 520,810 Q720,710 960,830", sw=SW)]
    rails = [R(135, 885, 750, 38, rx=14), R(135, 975, 750, 38, rx=14)]

    def post(x, top, pointed=True):
        w = 74
        if pointed:
            d = f"M{x - w/2},1085 L{x - w/2},{top + 34} L{x},{top} L{x + w/2},{top + 34} L{x + w/2},1085 Z"
        else:
            d = (f"M{x - w/2},1085 L{x - w/2},{top + 30} Q{x - w/2},{top} {x},{top} "
                 f"Q{x + w/2},{top} {x + w/2},{top + 30} L{x + w/2},1085 Z")
        return P(d) + Ln(f"M{x - 12},{top + 70} L{x - 12},{top + 120}", sw=SWD - 3)
    posts = [post(160, 830), post(400, 745, pointed=False), post(640, 830), post(860, 830)]
    rooster_ = [
        # feet on the post
        Ln("M375,748 L375,695 M425,748 L425,695 M350,748 L395,748 M405,748 L450,748", sw=SW),
        # big curved tail feathers
        P("M520,560 C520,380 620,250 740,250 C660,300 600,400 600,540 Z"),
        P("M535,585 C580,410 700,330 815,360 C720,390 650,470 615,585 Z"),
        P("M540,615 C620,500 740,470 830,510 C740,530 670,580 620,650 Z"),
        # comb
        P("M280,262 Q260,200 300,210 Q300,170 340,190 Q370,170 380,220 Q400,240 370,268 Z"),
        # body
        P("M300,520 Q290,420 340,380 Q420,420 520,470 Q600,560 540,660 Q470,720 380,700 Q300,650 300,520 Z"),
        # wing
        P("M390,560 Q480,520 540,580 Q520,650 450,660 Q400,630 390,560 Z"),
        Ln("M430,610 Q470,600 510,610", sw=SWD - 2),
        # head, crowing
        C(310, 340, 85),
        P("M232,302 L160,272 L242,330 Z"), P("M242,338 L172,345 L242,354 Z"),
        P("M252,372 Q240,432 272,432 Q292,412 277,367 Z"),
        closed_eye(300, 320, 1.0), cheek(340, 370, 0.8),
        # music notes
        C(150, 180, 18, fill=INK, sw=0), Ln("M166,180 L166,110 Q190,120 200,140", sw=SWD),
        C(90, 290, 16, fill=INK, sw=0), Ln("M104,290 L104,225 Q128,235 138,255", sw=SWD),
    ]
    scene = [cloud(190, 570, 0.6), cloud(840, 230, 0.75)]
    return page(sunrise + hills + scene + rails + posts + rooster_)

ITEMS = [
    ("Cow in the Flower Field", cow),
    ("Pig Splashes in the Mud", pig),
    ("Sheep Watches the Clouds", sheep),
    ("Horse Gallops Through the Meadow", horse),
    ("Goat Climbs a Little Hill", goat),
    ("Hen Sits on Her Nest", hen),
    ("Duck Goes for a Swim", duck),
    ("Bunny and the Big Carrot", bunny),
    ("Donkey Carries the Apples", donkey),
    ("Rooster Says Good Morning", rooster),
]

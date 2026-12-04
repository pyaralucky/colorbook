"""Wild animals (10)."""
import math
from lib import *


# ------------------------------------------------------------ local helpers

def thick(d, w=20):
    """Outlined thick line: black wide stroke under a white narrower stroke.
    Multiple sub-paths in one d merge cleanly at junctions."""
    base = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{d}" {base} stroke="{INK}" stroke-width="{w + 2*SW}"/>'
            f'<path d="{d}" {base} stroke="{PAPER}" stroke-width="{w}"/>')


def bee(x, y, s=1.0, rot=0):
    return G([E(-10, -24, 15, 20, rot=-25, sw=SWD), E(12, -26, 15, 20, rot=20, sw=SWD),
              Ln("M-34,0 L-46,0", sw=SWD),
              E(0, 0, 34, 22, sw=SWD),
              Ln("M-9,-20 Q-15,0 -9,20", sw=SWD - 1), Ln("M7,-21 Q1,0 7,21", sw=SWD - 1),
              Dot(22, -5, 4.5)], x, y, s, rot)


def acorn(x, y, s=1.0, rot=0):
    return G([E(0, 16, 22, 28, sw=SWD),
              P("M-30,0 Q-30,-28 0,-28 Q30,-28 30,0 Q0,9 -30,0 Z", sw=SWD),
              Ln("M0,-28 Q4,-40 12,-44", sw=SWD)], x, y, s, rot)


def pine(x, y, s=1.0):
    """Pine tree; (x, y) is the base of the trunk."""
    return G([R(-22, -70, 44, 72, rx=6),
              P("M-120,-60 L0,-210 L120,-60 Z"),
              P("M-100,-160 L0,-300 L100,-160 Z"),
              P("M-75,-255 L0,-380 L75,-255 Z")], x, y, s)


def apple(x, y, s=1.0):
    return G([P("M0,-30 Q-40,-50 -48,-8 Q-50,40 0,44 Q50,40 48,-8 Q40,-50 0,-30 Z", sw=SWD),
              Ln("M0,-30 Q2,-46 8,-54", sw=SWD),
              P("M6,-44 Q30,-64 42,-48 Q24,-34 6,-44 Z", sw=SWD - 2)], x, y, s)


def fish(x, y, s=1.0, rot=0, flip=False):
    return G([P("M40,0 L80,-30 L78,30 Z", sw=SWD),
              E(0, 0, 55, 32, sw=SWD),
              Ln("M-14,-28 Q0,0 -14,28", sw=SWD - 2),
              Dot(-30, -6, 6)], x, y, s, rot, flip)


def clipped(cid, clip_shape, items):
    return (f'<clipPath id="{cid}">{clip_shape}</clipPath>'
            f'<g clip-path="url(#{cid})">' + "".join(items) + "</g>")


# ------------------------------------------------------------------ animals

def bear():
    scene = [
        cloud(760, 130, 0.8), ground(930),
        tree(150, 935, 1.0),
        flower(860, 760, 1.1),
        grass(300, 1000), grass(720, 1010), flower(170, 1020, 0.75, stem=0),
        flower(860, 1010, 0.7, stem=0),
    ]
    b = [
        # body + feet
        E(560, 700, 210, 220),
        E(560, 760, 130, 140, fill="none", sw=SWD),
        E(420, 890, 88, 60), E(700, 890, 88, 60),
        E(420, 900, 36, 26, sw=SWD), E(700, 900, 36, 26, sw=SWD),
        C(384, 860, 12, sw=SWD - 2), C(420, 852, 12, sw=SWD - 2), C(456, 860, 12, sw=SWD - 2),
        C(664, 860, 12, sw=SWD - 2), C(700, 852, 12, sw=SWD - 2), C(736, 860, 12, sw=SWD - 2),
        # honey pot
        P("M470,660 Q430,740 475,810 Q560,840 645,810 Q690,740 650,660 Z"),
        R(470, 628, 180, 44, rx=22),
        P("M485,672 L635,672 Q640,700 620,705 Q605,708 600,690 Q590,720 570,718 "
          "Q552,716 552,692 Q540,712 520,708 Q500,705 505,688 Q490,700 485,672 Z", sw=SWD),
        # arms
        E(455, 715, 48, 88, rot=28), E(665, 715, 48, 88, rot=-28),
        # ears + head
        C(420, 265, 56), C(420, 265, 28, sw=SWD), C(700, 265, 56), C(700, 265, 28, sw=SWD),
        C(560, 400, 165),
        E(560, 470, 80, 60),
        f'<ellipse cx="560" cy="445" rx="26" ry="18" fill="{INK}"/>',
        Ln("M560,462 L560,480", sw=SWD),
        open_mouth(560, 480, 28, 16),
        eye(495, 385), eye(625, 385), cheek(470, 455), cheek(650, 455),
    ]
    bees = [bee(830, 330, 1.4, -10), bee(845, 560, 1.2, 12), bee(340, 140, 1.2, 8)]
    return page(scene + b + bees)


def fox():
    scene = [
        cloud(240, 140, 0.9), cloud(760, 110, 0.65), ground(930),
        leaf(170, 330, 1.0, rot=30), leaf(830, 300, 0.9, rot=-40),
        leaf(200, 620, 0.85, rot=70), leaf(150, 860, 0.9, rot=-25),
    ]
    td = ("M600,890 Q860,930 905,720 Q930,560 810,515 Q760,600 790,700 "
          "Q795,810 640,810 Z")
    tail = [P(td), clipped("ftail", f'<path d="{td}"/>',
                           [Ln("M740,640 Q850,670 960,600", sw=SWD)])]
    body = [
        P("M420,540 Q330,700 360,910 L640,910 Q670,700 580,540 Z"),
        Ln("M440,590 Q470,700 500,725 Q530,700 560,590", sw=SWD),
        E(620, 830, 70, 88),
        R(420, 740, 62, 178, rx=30), R(518, 740, 62, 178, rx=30),
        Ln("M422,860 Q451,872 480,860", sw=SWD), Ln("M520,860 Q549,872 578,860", sw=SWD),
    ]
    head = [
        P("M385,350 L345,195 Q425,225 475,300 Z"), P("M615,350 L655,195 Q575,225 525,300 Z"),
        Ln("M392,318 L370,238 Q410,258 440,298", sw=SWD),
        Ln("M608,318 L630,238 Q590,258 560,298", sw=SWD),
        P("M360,330 Q500,250 640,330 Q705,420 650,452 Q590,560 500,578 "
          "Q410,560 350,452 Q295,420 360,330 Z"),
        Ln("M352,452 Q430,445 472,505", sw=SWD), Ln("M648,452 Q570,445 528,505", sw=SWD),
        f'<ellipse cx="500" cy="530" rx="22" ry="15" fill="{INK}"/>',
        w_mouth(500, 548, 11),
        eye(445, 410), eye(555, 410), cheek(405, 460, 0.8), cheek(595, 460, 0.8),
    ]
    pile = [leaf(290, 975, 1.0, rot=-70), leaf(380, 1000, 1.0, rot=55),
            leaf(470, 975, 0.9, rot=-20), leaf(600, 990, 1.0, rot=-60),
            leaf(700, 975, 0.95, rot=75), leaf(820, 960, 0.9, rot=-80)]
    return page(scene + tail + body + head + pile)


def deer():
    scene = [
        sun(800, 150, 55), cloud(480, 120, 0.7),
        ground(930),
        pine(880, 935, 1.05), pine(120, 935, 0.95),
    ]
    d = [
        # far legs
        R(410, 700, 48, 205, rx=22), R(700, 700, 48, 205, rx=22),
        # tail
        E(782, 590, 28, 42, rot=35),
        # near legs + hooves
        R(455, 705, 52, 208, rx=24), R(645, 705, 52, 208, rx=24),
        Ln("M457,885 L505,885 M647,885 L695,885 M412,878 L456,878 M702,878 L746,878", sw=SWD),
        # neck
        P("M392,660 Q352,560 352,440 L452,430 Q462,540 498,615 Z"),
        # body
        E(565, 650, 222, 130),
        Ln("M430,735 Q565,785 700,735", sw=SWD),
    ]
    dh = [
        # antlers
        thick("M392,300 Q380,230 410,175 M398,230 Q428,212 450,190 "
              "M352,302 Q326,240 336,185 M334,240 Q304,222 284,206", w=16),
        # ears
        E(442, 300, 52, 22, rot=-28), E(442, 300, 26, 9, rot=-28, sw=SWD - 3),
        E(300, 305, 46, 20, rot=30),
        # head + snout
        C(375, 365, 82),
        E(292, 400, 62, 46, rot=-8),
        f'<ellipse cx="240" cy="392" rx="15" ry="12" fill="{INK}"/>',
        Ln("M258,425 Q280,438 300,426", sw=SWD),
        eye(370, 348), cheek(405, 395, 0.8),
    ]
    d.append(G(dh, 20, 60))
    fg = [mushroom(220, 1020, 0.9), mushroom(300, 1030, 0.6), grass(520, 1010),
          flower(780, 1010, 0.75, stem=0), grass(900, 1020), butterfly(640, 330, 0.9, rot=15)]
    return page(scene + d + fg)


RT = ("M730,645 Q712,520 790,452 Q842,410 892,442 Q915,470 882,500 "
      "Q836,530 822,580 Q808,620 798,645 Z")


def raccoon():
    scene = [
        sun(160, 150, 55), cloud(720, 140, 0.9), ground(920),
        grass(130, 925), grass(930, 925),
    ]
    log = [
        P("M330,610 L850,610 Q910,610 910,760 Q910,910 850,910 L330,910 Z"),
        Ln("M500,680 Q590,668 680,684", sw=SWD), Ln("M560,840 Q660,852 770,836", sw=SWD),
        Ln("M720,760 Q800,748 870,762", sw=SWD),
        # knot hole with tail poking out
        E(760, 640, 44, 18, sw=SWD),
        P(RT),
        clipped("rtail", f'<path d="{RT}"/>',
                [Ln("M700,600 Q760,620 860,585", sw=SWD), Ln("M700,548 Q770,565 880,520", sw=SWD),
                 Ln("M730,495 Q800,500 900,455", sw=SWD)]),
        E(330, 760, 155, 175),
        E(330, 760, 122, 142, sw=SWD),
    ]
    hole = '<ellipse cx="330" cy="760" rx="122" ry="142"/>'
    inside = [clipped("rhole", hole, [E(330, 860, 100, 90)]),
              E(330, 760, 122, 142, fill="none", sw=SWD)]
    r = [
        E(238, 612, 36, 46, rot=-25), E(238, 616, 16, 24, rot=-25, sw=SWD - 2),
        E(422, 612, 36, 46, rot=25), E(422, 616, 16, 24, rot=25, sw=SWD - 2),
        E(330, 700, 125, 105),
        P("M218,700 Q258,650 330,680 Q402,650 442,700 Q412,742 372,726 "
          "Q330,708 288,726 Q248,742 218,700 Z", sw=SWD),
        E(330, 762, 46, 32, sw=SWD),
        f'<ellipse cx="330" cy="742" rx="16" ry="11" fill="{INK}"/>',
        w_mouth(330, 758, 9),
        eye(287, 698, 0.9), eye(373, 698, 0.9),
        # paws on the rim
        E(258, 892, 36, 24), E(402, 892, 36, 24),
        Ln("M246,880 L246,900 M270,880 L270,900 M390,880 L390,900 M414,880 L414,900", sw=SWD - 3),
    ]
    top = [mushroom(560, 615, 0.85), mushroom(625, 615, 0.55)]
    fg = [flower(180, 1010, 0.8, stem=0), grass(520, 1010), flower(820, 1010, 0.75, stem=0),
          grass(650, 1020), butterfly(560, 330, 0.9, rot=-12)]
    return page(scene + log + inside + r + top + fg)


def squirrel():
    scene = [
        cloud(250, 140, 0.8), ground(935),
        # tree trunk on the right with a hole
        P("M780,940 Q800,600 790,60 L960,60 Q950,600 980,940 Z"),
        E(880, 380, 40, 56, sw=SWD), Ln("M820,620 Q860,640 900,620", sw=SWD),
        Ln("M830,800 Q880,780 930,800", sw=SWD),
    ]
    tail = [P("M440,860 Q230,880 215,680 Q200,480 330,390 Q420,320 385,215 "
              "Q530,240 515,385 Q500,490 395,565 Q330,640 385,760 Q410,800 455,800 Z"),
            Ln("M300,480 Q270,600 300,700", sw=SWD)]
    s = [
        P("M480,520 Q385,620 410,800 Q440,905 545,905 Q625,895 615,780 Q605,620 550,520 Z"),
        Ln("M520,580 Q470,700 515,850", sw=SWD),
        E(570, 825, 78, 88), E(612, 912, 66, 22),
        # ear behind head
        E(520, 352, 24, 44, rot=-15), E(520, 356, 10, 24, rot=-15, sw=SWD - 3),
        E(570, 445, 100, 82, rot=10),
        f'<ellipse cx="664" cy="458" rx="13" ry="10" fill="{INK}"/>',
        Ln("M640,484 Q652,492 664,484", sw=SWD),
        eye(590, 418), cheek(612, 470, 0.8),
        # arm holding acorn
        E(595, 575, 30, 58, rot=-40),
        acorn(668, 552, 1.3, rot=10),
        C(640, 580, 22),
    ]
    pile = [acorn(700, 930, 1.1, -20), acorn(760, 935, 1.1, 15), acorn(730, 885, 1.1, 5),
            acorn(330, 1000, 1.0, 30), grass(160, 1010), grass(560, 1010)]
    fall = [leaf(150, 300, 0.9, 40), leaf(680, 200, 0.9, -30)]
    return page(scene + tail + s + pile + fall)


def hedgehog():
    scene = [sun(820, 150, 55), cloud(260, 150, 0.8), ground(930)]
    big_mush = [mushroom(840, 935, 2.3), mushroom(720, 935, 1.0)]
    cx, cy = 390, 790
    pts = []
    n = 17
    for i in range(n + 1):
        a = math.radians(188 + (352 - 188) * i / n)
        rx, ry = (265, 205) if i % 2 == 0 else (225, 165)
        pts.append(f"{cx + math.cos(a)*rx:.1f},{cy + math.sin(a)*ry:.1f}")
    spikes = "M" + " L".join(pts) + f" Q{cx + 240},{cy + 130} {cx + 40},{cy + 125} Q{cx - 250},{cy + 120} {pts[0]} Z"
    h = [
        E(270, 912, 40, 24), E(360, 920, 40, 24), E(500, 920, 40, 24), E(590, 912, 40, 24),
        P(spikes),
        Ln("M300,700 L320,670 L340,700", sw=SWD), Ln("M420,650 L440,620 L460,650", sw=SWD),
        Ln("M250,800 L270,770 L290,800", sw=SWD), Ln("M380,760 L400,730 L420,760", sw=SWD),
        Ln("M510,720 L530,690 L550,720", sw=SWD),
        apple(380, 600, 1.0),
        # face
        P("M560,690 Q650,640 705,715 Q760,755 800,790 Q770,835 705,845 "
          "Q610,870 560,830 Q530,760 560,690 Z"),
        f'<ellipse cx="796" cy="790" rx="16" ry="13" fill="{INK}"/>',
        C(605, 705, 22, sw=SWD),
        eye(680, 750), cheek(700, 800, 0.8),
        Ln("M735,820 Q755,830 772,818", sw=SWD),
    ]
    fg = [mushroom(200, 1030, 0.7), grass(450, 1010), flower(600, 1020, 0.75, stem=0),
          grass(900, 1020), butterfly(560, 380, 0.9, rot=-10)]
    return page(scene + big_mush + h + fg)


def note(x, y, s=1.0, rot=0):
    """Outlined music note (white head, no solid fill)."""
    return G([Ln("M16,-4 L16,-78 Q40,-60 44,-34", sw=SWD),
              E(0, 0, 20, 14, rot=-20, sw=SWD)], x, y, s, rot)


def wolf():
    sky = [moon(170, 170, 85), star(430, 110, 30), star(800, 130, 32),
           star(880, 330, 24), star(650, 240, 22), cloud(790, 520, 0.6)]
    rockhill = [P("M150,1030 Q210,905 350,895 L770,895 Q890,905 920,1030 Z"),
                Ln("M260,975 Q320,960 380,975", sw=SWD), Ln("M680,985 Q740,970 810,985", sw=SWD)]
    body = [
        E(345, 822, 72, 92), E(615, 822, 72, 92),
        P("M392,470 Q318,620 340,800 Q350,905 430,908 L530,908 Q612,905 622,800 "
          "Q642,620 568,470 Z"),
        E(335, 902, 62, 22), E(625, 902, 62, 22),
        R(422, 690, 54, 218, rx=27), R(486, 690, 54, 218, rx=27),
        Ln("M436,890 L436,906 M462,890 L462,906 M500,890 L500,906 M526,890 L526,906", sw=SWD - 3),
        # chest ruff
        P("M370,462 L350,520 L398,505 L392,566 L436,538 L452,600 L481,556 L510,600 "
          "L526,538 L570,566 L564,505 L612,520 L592,462 Z"),
    ]
    WT = ("M590,885 Q830,905 862,735 Q884,600 784,548 Q736,640 768,722 "
          "Q782,818 612,830 Z")
    tail = [P(WT), clipped("wtail", f'<path d="{WT}"/>',
                           [Ln("M720,640 Q820,680 920,600", sw=SWD)])]
    head = [
        P("M-92,-38 L-118,-182 L-18,-98 Z"), P("M92,-38 L118,-182 L18,-98 Z"),
        Ln("M-82,-62 L-100,-146 L-42,-96", sw=SWD - 2), Ln("M82,-62 L100,-146 L42,-96", sw=SWD - 2),
        P("M-122,-42 Q0,-132 122,-42 Q150,10 146,40 Q138,62 112,76 Q62,124 0,128 "
          "Q-62,124 -112,76 Q-138,62 -146,40 Q-150,10 -122,-42 Z"),
        E(0, 62, 64, 50),
        Dot(0, 28, 17),
        Ln("M0,42 L0,58", sw=SWD - 2),
        E(0, 84, 14, 17, sw=SWD),
        closed_eye(-50, -12, 1.1), closed_eye(50, -12, 1.1),
        cheek(-86, 40, 0.9), cheek(86, 40, 0.9),
    ]
    notes = [note(250, 470, 1.2, -10), note(185, 340, 1.0, 10), note(300, 300, 0.9, -5)]
    w = tail + body + [G(head, 482, 385, 1.0, rot=-18)]
    fg = [grass(230, 1050), flower(560, 1060, 0.7, stem=0), grass(820, 1050)]
    return page(sky + rockhill + w + notes + fg)


def polar_bear():
    scene = [
        sun(830, 150, 55), cloud(450, 130, 0.75),
        Ln("M170,190 Q190,170 210,190 Q230,170 250,190", sw=SWD),
        Ln("M600,250 Q616,234 632,250 Q648,234 664,250", sw=SWD),
        waves(840, 40, 960, 16, 8),
    ]
    floe = [P("M80,818 Q500,800 925,818 L900,858 L940,888 L800,920 L650,900 L520,926 "
              "L380,905 L240,926 L110,895 L130,858 Z"),
            Ln("M200,860 L240,875 M480,870 L530,882 M760,862 L800,874", sw=SWD)]
    b = [
        R(350, 620, 82, 195, rx=38), R(640, 620, 82, 195, rx=38),
        C(285, 535, 24),
        R(290, 455, 470, 245, rx=122),
        R(312, 625, 92, 190, rx=42), R(595, 625, 92, 190, rx=42),
        Ln("M335,812 L335,795 M358,812 L358,792 M381,812 L381,795", sw=SWD - 3),
        Ln("M618,812 L618,795 M641,812 L641,792 M664,812 L664,795", sw=SWD - 3),
        # head
        C(725, 375, 32), C(725, 375, 15, sw=SWD - 2), C(865, 375, 32), C(865, 375, 15, sw=SWD - 2),
        C(795, 455, 102),
        E(800, 505, 56, 40),
        f'<ellipse cx="800" cy="487" rx="18" ry="12" fill="{INK}"/>',
        smile(800, 510, 18, 12),
        eye(755, 442), eye(840, 442), cheek(735, 495, 0.8), cheek(862, 495, 0.8),
    ]
    sea = [waves(1000, 40, 960, 18, 8), waves(1070, 120, 880, 14, 6),
           fish(830, 990, 1.0, rot=-30), fish(200, 1005, 0.85, rot=20, flip=True)]
    return page(scene + floe + b + sea)


def kangaroo():
    scene = [
        sun(160, 160, 62), cloud(360, 380, 0.6), cloud(860, 250, 0.6),
        ground(965),
        bush(860, 970, 0.8), rock(120, 970, 0.8),
    ]
    k = [
        # far foot (behind)
        E(470, 856, 108, 28, rot=-23),
        # thick tapered tail curving behind
        P("M470,628 Q300,660 200,760 Q140,820 100,862 Q94,884 124,880 "
          "Q220,852 292,816 Q382,776 482,792 Z"),
        # ears (behind head)
        E(560, 175, 26, 72, rot=-14), E(560, 182, 11, 46, rot=-14, sw=SWD - 3),
        E(612, 170, 26, 72, rot=8), E(612, 177, 11, 46, rot=8, sw=SWD - 3),
        # pear-shaped body: narrow chest, big round hips
        P("M575,360 Q508,400 486,512 Q452,630 482,735 Q532,808 622,798 "
          "Q718,780 724,665 Q728,530 662,428 Q628,368 575,360 Z"),
        # joey + pouch
        E(632, 556, 12, 24, rot=-20), E(676, 554, 12, 24, rot=20),
        C(654, 596, 38),
        Dot(640, 590, 6.5), Dot(668, 590, 6.5), Dot(654, 604, 4),
        Ln("M646,614 Q654,620 662,614", sw=SWD - 3),
        P("M586,616 Q652,646 720,604 Q724,705 662,744 Q604,750 588,694 Z"),
        C(624, 624, 14, sw=SWD - 1), C(688, 618, 14, sw=SWD - 1),
        # big haunch + near foot
        E(492, 705, 118, 102, rot=-10),
        Ln("M430,640 Q470,690 450,760", sw=SWD - 1),
        E(410, 846, 120, 34, rot=-23),
        Ln("M322,872 L338,860 M330,890 L346,878", sw=SWD - 3),
        # short arms held in front
        E(690, 488, 18, 36, rot=-35), C(708, 516, 13, sw=SWD),
        E(718, 498, 20, 38, rot=-35), C(738, 528, 14, sw=SWD),
        # head with round muzzle
        C(604, 298, 86),
        E(680, 326, 56, 46),
        Dot(730, 312, 12),
        Ln("M690,350 Q706,358 720,348", sw=SWD),
        eye(614, 276), cheek(636, 334, 0.8),
    ]
    motion = [Ln("M150,930 Q230,860 300,885", sw=SWD), Ln("M230,940 Q300,900 360,915", sw=SWD),
              cloud(110, 952, 0.32), cloud(240, 958, 0.26)]
    fg = [grass(450, 1030), grass(700, 1035), flower(570, 1045, 0.7, stem=0), grass(900, 1030)]
    return page(scene + motion + k + fg)


def koala():
    scene = [
        cloud(230, 140, 0.85), ground(1000, 40, 960),
        # trunk
        P("M560,1010 Q580,600 590,60 L760,60 Q770,600 790,1010 Z"),
        Ln("M610,180 Q640,200 680,190", sw=SWD), Ln("M690,880 Q720,900 760,890", sw=SWD),
        Ln("M640,960 Q670,970 700,960", sw=SWD),
        # branch + leaves
        thick("M745,300 Q830,260 910,200", w=24),
        leaf(860, 225, 1.0, -30), leaf(900, 205, 1.0, 40), leaf(830, 250, 0.9, 160),
        leaf(920, 180, 0.9, -80),
        thick("M598,160 Q520,130 460,90", w=20),
        leaf(500, 110, 0.9, -60), leaf(470, 92, 0.9, 20), leaf(540, 130, 0.85, 200),
    ]
    k = [
        E(460, 670, 135, 165),
        E(445, 700, 78, 98, fill="none", sw=SWD),
        # ears + head
        C(335, 330, 72), C(335, 330, 40, sw=SWD), C(595, 330, 72), C(595, 330, 40, sw=SWD),
        C(465, 410, 132),
        E(465, 455, 36, 48),
        Ln("M452,428 Q458,418 470,420", sw=SWD - 2),
        smile(465, 515, 20, 12),
        eye(408, 400), eye(522, 400), cheek(390, 460, 0.9), cheek(540, 460, 0.9),
        # arm + paw hugging trunk
        E(610, 590, 92, 40, rot=12), C(700, 608, 32),
        Ln("M716,590 L730,582 M720,608 L736,606 M714,626 L728,632", sw=SWD - 3),
        # leg + foot
        E(590, 805, 90, 44, rot=-14), C(685, 785, 32),
        Ln("M700,768 L714,760 M704,786 L720,786 M698,804 L712,812", sw=SWD - 3),
        E(365, 820, 60, 44, rot=20),
    ]
    fg = [flower(180, 870, 1.0), tulip(300, 900, 0.9), grass(140, 1040), grass(880, 1040),
          flower(450, 1050, 0.7, stem=0), butterfly(160, 540, 0.9, rot=-15)]
    return page(scene + k + fg)


ITEMS = [
    ("Bear Finds Some Honey", bear),
    ("Fox Plays in the Leaves", fox),
    ("Deer in the Forest", deer),
    ("Raccoon Peeks from a Log", raccoon),
    ("Squirrel Gathers Acorns", squirrel),
    ("Hedgehog and the Mushroom", hedgehog),
    ("Wolf Sings to the Moon", wolf),
    ("Polar Bear on the Ice", polar_bear),
    ("Kangaroo Jumps High", kangaroo),
    ("Koala Hugs a Tree", koala),
]

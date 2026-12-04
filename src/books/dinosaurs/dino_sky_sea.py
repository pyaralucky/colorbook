"""Flying and swimming prehistoric reptiles (10)."""
from lib import *


# ------------------------------------------------------------------ helpers

def palm(x, y, s=1.0):
    """Simple palm tree; (x, y) is the base of the trunk."""
    out = [P(f"M{x - 16*s},{y} Q{x - 10*s},{y - 120*s} {x + 10*s},{y - 230*s} "
             f"L{x + 34*s},{y - 226*s} Q{x + 14*s},{y - 120*s} {x + 18*s},{y} Z", sw=SWD)]
    out.append(Ln(f"M{x - 8*s},{y - 60*s} L{x + 16*s},{y - 64*s} M{x - 2*s},{y - 120*s} L{x + 20*s},{y - 124*s} "
                  f"M{x + 6*s},{y - 176*s} L{x + 26*s},{y - 178*s}", sw=SWD - 3))
    tx, ty = x + 22*s, y - 232*s
    for ang, ln in [(-160, 130), (-120, 110), (-60, 110), (-20, 130), (200, 100)]:
        out.append(G(P("M0,0 Q50,-34 120,-6 Q60,-6 0,0 Z", sw=SWD), tx, ty, s * ln / 120, rot=ang))
    out.append(C(tx, ty, 14*s, sw=SWD))
    return "".join(out)


def fish(x, y, s=1.0, flip=False):
    return G([P("M-40,0 Q-10,-28 26,0 Q-10,28 -40,0 Z", sw=SWD),
              P("M24,0 L50,-18 L46,0 L50,18 Z", sw=SWD),
              Dot(-22, -4, 4)], x, y, s, flip=flip)


def volcano(x, y, s=1.0):
    out = [P(f"M{x - 220*s},{y} L{x - 60*s},{y - 230*s} Q{x},{y - 250*s} {x + 60*s},{y - 230*s} "
             f"L{x + 220*s},{y} Z"),
           P(f"M{x - 60*s},{y - 230*s} Q{x - 40*s},{y - 170*s} {x - 30*s},{y - 150*s} "
             f"Q{x - 10*s},{y - 190*s} {x + 8*s},{y - 150*s} Q{x + 24*s},{y - 180*s} {x + 34*s},{y - 160*s} "
             f"Q{x + 46*s},{y - 200*s} {x + 60*s},{y - 230*s} Q{x},{y - 250*s} {x - 60*s},{y - 230*s} Z", sw=SWD)]
    return "".join(out)


def smoke(x, y, s=1.0):
    return (C(x, y, 34*s, sw=SWD) + C(x + 30*s, y - 46*s, 42*s, sw=SWD) + C(x - 10*s, y - 100*s, 50*s, sw=SWD))


def splash(x, y, s=1.0):
    return (P(f"M{x - 70*s},{y} Q{x - 76*s},{y - 50*s} {x - 46*s},{y - 40*s} Q{x - 40*s},{y - 80*s} {x - 12*s},{y - 50*s} "
              f"Q{x},{y - 96*s} {x + 18*s},{y - 50*s} Q{x + 44*s},{y - 80*s} {x + 48*s},{y - 40*s} "
              f"Q{x + 78*s},{y - 46*s} {x + 70*s},{y} Z", sw=SWD) +
            E(x - 90*s, y - 70*s, 9*s, 13*s, sw=SWD - 2) + E(x + 92*s, y - 80*s, 9*s, 13*s, sw=SWD - 2))


def jelly(x, y, s=1.0):
    return (P(f"M{x - 40*s},{y} Q{x - 42*s},{y - 50*s} {x},{y - 52*s} Q{x + 42*s},{y - 50*s} {x + 40*s},{y} "
              f"Q{x + 20*s},{y + 10*s} {x},{y} Q{x - 20*s},{y + 10*s} {x - 40*s},{y} Z", sw=SWD) +
            Ln(f"M{x - 22*s},{y + 6*s} q-8,{24*s} 0,{48*s} M{x},{y + 4*s} q8,{26*s} 0,{52*s} "
               f"M{x + 22*s},{y + 6*s} q-8,{24*s} 0,{48*s}", sw=SWD - 2))


def sea_floor(y=1000):
    return Ln(f"M60,{y} Q250,{y - 30} 450,{y} Q650,{y + 26} 940,{y - 10}", sw=SW)


# ---------------------------------------------------------------- 1 Pteranodon

def pteranodon():
    # wings (drawn first, behind body)
    wings = [
        P("M455,500 Q300,400 70,360 Q90,400 110,420 Q170,450 190,480 Q250,470 280,520 "
          "Q340,520 360,570 Q410,580 440,640 Z"),
        P("M545,500 Q700,400 930,360 Q910,400 890,420 Q830,450 810,480 Q750,470 720,520 "
          "Q660,520 640,570 Q590,580 560,640 Z"),
        Ln("M450,520 Q300,450 160,410 M550,520 Q700,450 840,410", sw=SWD - 3),
    ]
    body = [
        # feet
        E(470, 700, 18, 34, rot=15), E(530, 700, 18, 34, rot=-15),
        E(500, 580, 74, 120),
        E(500, 610, 42, 70, sw=SWD),
        # crest behind head
        P("M455,330 Q360,250 250,200 Q300,280 440,385 Z"),
        # beak
        P("M560,370 Q700,380 790,415 Q700,430 560,425 Z"),
        Ln("M565,400 Q680,404 780,415", sw=SWD - 3),
        C(500, 380, 90),
        eye(495, 365, 1.2), cheek(530, 410), smile(490, 420, 18, 10),
    ]
    scene = [
        sun(150, 150, 55), cloud(780, 150, 0.9), cloud(400, 140, 0.55),
        cloud(170, 820, 0.6), cloud(830, 770, 0.55),
        ground(1010), palm(170, 1020, 0.75), palm(830, 1020, 0.65),
        grass(480, 1050), grass(620, 1040), grass(330, 1055),
    ]
    return page(scene + wings + body)


# ------------------------------------------------------------ 2 Quetzalcoatlus

def quetzalcoatlus():
    scene = [
        cloud(800, 120, 0.7), cloud(180, 150, 0.6),
        volcano(560, 1010, 1.3), smoke(560, 640, 1.0),
        ground(1010), palm(140, 1015, 0.7),
        P("M820,1012 Q840,960 880,965 Q920,970 925,1012 Z", sw=SWD),
        grass(330, 1050), grass(760, 1050),
    ]
    q = [
        # far wing (up and left behind)
        P("M560,470 Q500,300 330,170 Q360,250 390,290 Q420,330 430,360 Q470,380 480,420 Q520,440 530,480 Z"),
        # body
        E(600, 500, 120, 70, rot=-10),
        # legs tucked back
        P("M680,520 Q740,560 780,560 Q790,575 770,585 Q720,580 670,545 Z", sw=SWD),
        # neck
        P("M520,470 Q450,420 420,350 L470,330 Q500,400 560,440 Z"),
        # near wing up-right
        P("M600,460 Q700,260 900,150 Q890,220 860,260 Q830,300 810,320 Q780,340 760,380 Q720,400 700,440 "
          "Q660,470 640,500 Z"),
        Ln("M620,470 Q720,320 870,200", sw=SWD - 3),
        # head + crest + long beak
        P("M430,280 Q450,200 500,180 Q490,240 470,300 Z"),
        P("M400,320 Q260,360 120,430 Q270,410 410,370 Z"),
        Ln("M405,345 Q260,385 140,425", sw=SWD - 3),
        C(440, 320, 58),
        eye(450, 308, 1.0), cheek(470, 345, 0.8), smile(430, 352, 12, 7),
    ]
    return page(scene + q)


# ---------------------------------------------------------- 3 Rhamphorhynchus

def rhamphorhynchus():
    scene = [
        sun(830, 160, 60), cloud(220, 140, 0.8),
        waves(820, 60, 940, 18, 7), waves(900, 60, 940, 16, 7), waves(980, 60, 940, 14, 7),
        splash(560, 830, 0.9),
        fish(220, 950, 0.9), fish(800, 1040, 0.8, flip=True),
        bubble(150, 1040, 14), bubble(400, 1050, 12),
    ]
    r = [
        # long tail with diamond tip
        Ln("M410,520 Q300,600 200,560 Q140,540 110,600", sw=SW),
        P("M110,600 L70,640 L105,690 L145,645 Z"),
        # far wing
        P("M500,470 Q560,300 720,220 Q700,300 680,330 Q650,360 640,380 Q600,400 580,450 Z"),
        # body
        E(470, 500, 95, 60, rot=-15),
        # legs
        P("M440,550 Q420,610 380,630 Q376,646 396,646 Q440,630 470,560 Z", sw=SWD),
        # near wing down-left
        P("M430,480 Q280,400 140,380 Q170,420 190,440 Q230,470 240,500 Q290,510 310,540 Q360,540 400,540 Z"),
        Ln("M420,490 Q300,440 180,410", sw=SWD - 3),
        # head and beak with fish
        P("M610,410 Q720,420 800,450 Q720,470 610,460 Z"),
        Ln("M640,440 L650,452 M670,442 L680,456 M700,446 L710,458", sw=SWD - 3),
        G([P("M-50,0 Q-10,-34 34,0 Q-10,34 -50,0 Z"), P("M30,0 L66,-24 L60,0 L66,24 Z"),
           Ln("M-20,-20 Q-30,0 -20,20", sw=SWD - 3), Dot(-34, -6, 5)], 800, 470, 1.0, rot=70),
        C(580, 410, 66),
        eye(585, 395, 1.05), cheek(612, 432, 0.85),
    ]
    return page(scene + r)


# ------------------------------------------------------------- 4 Archaeopteryx

def archaeopteryx():
    scene = [
        cloud(780, 120, 0.7), sun(170, 140, 52),
        # tree trunk
        P("M820,1060 L840,400 Q850,330 880,300 L930,300 L930,1060 Z"),
        # branch
        P("M120,700 Q480,670 850,640 L850,690 Q480,715 120,740 Q100,720 120,700 Z"),
        leaf(160, 700, 1.0, rot=-110), leaf(250, 740, 0.9, rot=160), leaf(700, 680, 1.0, rot=170),
        leaf(780, 640, 1.0, rot=-30), leaf(880, 320, 1.1, rot=-60), leaf(900, 300, 1.0, rot=20),
        ground(1060, 60, 820, 8),
        mushroom(240, 1055, 0.8), grass(450, 1050), grass(650, 1050),
    ]
    a = [
        # long feathered tail hanging down
        P("M430,620 Q390,760 400,900 Q420,930 440,900 Q450,930 470,900 Q490,930 500,900 "
          "Q520,760 490,620 Z"),
        Ln("M450,650 L450,890 M420,700 L432,880 M478,700 L468,880", sw=SWD - 3),
        # feet gripping branch
        Ln("M430,660 L420,700 L400,700 M430,660 L436,702 M470,660 L470,700 L490,700 M470,660 L455,702", sw=SWD),
        # body
        E(450, 560, 110, 120),
        E(470, 590, 60, 75, sw=SWD),
        # wing (feathered, partly open) with clawed fingers
        P("M380,500 Q260,520 200,620 Q230,610 240,640 Q270,620 285,650 Q310,620 330,650 "
          "Q350,615 375,640 Q395,600 420,600 Z"),
        Ln("M240,610 Q300,560 380,540", sw=SWD - 3),
        P("M380,500 Q350,470 330,470 M365,505 Q338,490 320,500", sw=SWD),
        # head
        C(470, 380, 92),
        P("M548,370 Q610,380 630,400 Q610,420 548,420 Z"),
        Ln("M556,398 L626,400", sw=SWD - 3),
        # head feathers
        P("M420,300 Q410,250 440,250 Q450,280 460,292 Z", sw=SWD),
        P("M455,290 Q460,240 490,246 Q486,276 480,294 Z", sw=SWD),
        eye(490, 370, 1.15), cheek(520, 420),
    ]
    return page(scene + a)


# --------------------------------------------------------------- 5 Dimorphodon

def dimorphodon():
    scene = [
        sun(830, 150, 58), cloud(240, 130, 0.8), cloud(540, 210, 0.5),
        waves(800, 520, 940, 16, 4), waves(880, 520, 940, 14, 4), waves(960, 520, 940, 12, 4),
        # cliff
        P("M60,1070 L60,640 Q200,610 380,620 Q470,625 500,650 Q520,760 470,850 Q520,950 480,1070 Z"),
        Ln("M120,760 Q200,750 260,770 M300,900 Q360,880 420,900 M140,960 Q190,950 230,970", sw=SWD - 2),
        grass(150, 630), grass(400, 625), flower(120, 560, 0.7),
        fish(760, 1020, 0.8, flip=True),
    ]
    d = [
        # tail
        Ln("M240,560 Q140,580 120,520", sw=SW),
        P("M120,520 L100,490 L130,470 L145,505 Z", sw=SWD),
        # folded far wing
        P("M330,430 Q420,380 470,460 Q450,520 400,560 Z"),
        # body sitting
        E(320, 520, 100, 90),
        E(340, 545, 55, 50, sw=SWD),
        # feet on cliff
        E(290, 612, 30, 14), E(360, 612, 30, 14),
        # near folded wing
        P("M270,450 Q200,430 170,500 Q190,560 260,580 Q300,520 290,470 Z"),
        Ln("M190,500 Q230,520 270,560", sw=SWD - 3),
        # big puffin-like head
        C(420, 320, 110),
        P("M500,280 Q640,290 690,330 Q640,380 500,370 Z"),
        Ln("M505,328 Q600,330 680,332", sw=SWD - 3),
        Ln("M560,300 Q570,325 560,350 M610,305 Q620,325 612,350", sw=SWD - 3),
        eye(430, 300, 1.25), cheek(455, 360), smile(410, 365, 18, 10),
    ]
    return page(scene + d)


# --------------------------------------------------------------- 6 Plesiosaurus

def plesiosaurus():
    scene = [
        waves(130, 60, 940, 16, 8),
        sea_floor(1000), seaweed(130, 1000, 1.0, 260), seaweed(860, 1000, 0.9, 230),
        rock(700, 1000, 0.9), shell(300, 1010, 0.7), shell(560, 1020, 0.6, rot=15),
        fish(820, 300, 0.9, flip=True), fish(170, 520, 0.8),
        bubble(380, 220, 16), bubble(420, 170, 11), bubble(800, 480, 14),
    ]
    p_ = [
        # back flippers
        P("M690,700 Q800,760 860,840 Q800,850 740,800 Q690,760 660,730 Z"),
        P("M520,720 Q500,820 450,880 Q430,830 460,770 Q480,730 500,710 Z"),
        # tail
        P("M740,640 Q860,620 930,560 Q900,640 760,690 Z"),
        # body
        E(620, 660, 170, 100, rot=-5),
        E(600, 690, 110, 50, rot=-5, sw=SWD),
        # front flippers
        P("M500,680 Q420,780 340,820 Q350,760 420,700 Q460,670 480,660 Z"),
        P("M600,720 Q590,820 560,880 Q530,830 550,770 Q560,740 570,720 Z"),
        # long neck
        P("M480,620 Q380,560 360,440 Q355,400 380,380 L440,390 Q420,470 500,560 Z"),
        # head
        E(410, 330, 85, 70),
        smile(445, 360, 30, 14),
        eye(400, 310, 1.1), cheek(445, 335),
    ]
    return page(scene + p_)


# ----------------------------------------------------------------- 7 Mosasaurus

def mosasaurus():
    scene = [
        waves(120, 60, 940, 16, 8),
        sea_floor(1010), seaweed(150, 1010, 1.0, 250), seaweed(900, 1010, 0.8, 200),
        rock(330, 1010, 1.0), shell(820, 1020, 0.7),
        fish(170, 300, 0.8), fish(850, 830, 0.8, flip=True),
    ]
    m = [
        # tail fin (shark-like, downturned)
        P("M780,520 Q880,480 940,400 Q930,480 900,520 Q940,580 930,650 Q870,590 780,580 Z"),
        # far flippers
        P("M520,620 Q500,700 450,740 Q440,690 470,640 Z"),
        P("M700,600 Q720,680 700,720 Q670,690 670,630 Z"),
        # body: long and chunky
        P("M300,460 Q420,400 600,430 Q740,450 800,520 Q760,590 600,610 Q420,620 300,580 Z"),
        P("M330,560 Q450,600 600,590 Q720,580 770,545 Q700,560 600,565 Q450,570 330,540 Z", sw=SWD),
        # near flippers
        P("M430,580 Q400,680 330,720 Q330,650 380,600 Z"),
        P("M640,590 Q660,690 620,740 Q590,690 600,610 Z"),
        # big head
        E(260, 480, 140, 100),
        P("M140,520 Q240,580 360,530", fill="none", sw=SWD),
        Ln("M170,540 L178,526 M210,554 L218,538 M250,560 L256,544 M290,556 L294,540", sw=SWD - 2),
        eye(260, 445, 1.25), cheek(300, 495), Dot(150, 470, 6),
    ]
    bubbles = [bubble(110, 420, 18), bubble(80, 340, 24), bubble(130, 260, 16), bubble(90, 190, 12)]
    return page(scene + m + bubbles)


# ------------------------------------------------------------- 8 Ichthyosaurus

def ichthyosaurus():
    scene = [
        sun(160, 150, 58), cloud(780, 130, 0.8), cloud(500, 220, 0.5),
        waves(820, 60, 940, 18, 8), waves(900, 60, 940, 16, 8), waves(980, 60, 940, 14, 8),
        splash(300, 820, 1.0),
        fish(700, 950, 0.9, flip=True), fish(250, 1040, 0.8),
        bubble(480, 1000, 14), bubble(860, 1060, 12),
    ]
    ich = G([
        # tail flukes (vertical crescent)
        P("M-300,40 Q-380,-30 -400,-110 Q-350,-50 -320,-30 Q-360,40 -380,140 Q-330,80 -280,70 Z"),
        # dorsal fin
        P("M-40,-110 Q20,-200 80,-200 Q60,-150 60,-100 Z"),
        # body: dolphin shape
        P("M-310,40 Q-200,-120 40,-120 Q200,-120 260,-40 Q240,40 120,80 Q-60,120 -310,40 Z"),
        P("M-260,50 Q-80,100 100,70 Q200,50 240,0 Q180,40 100,50 Q-80,70 -260,50 Z", sw=SWD),
        # long snout
        P("M240,-60 Q340,-50 420,-30 Q340,0 250,0 Z"),
        Ln("M260,-26 L412,-30", sw=SWD - 3),
        # flippers
        P("M60,60 Q40,140 -20,180 Q-10,120 20,70 Z"),
        P("M-160,70 Q-180,120 -220,140 Q-210,100 -190,70 Z"),
        # big eye (ichthyosaurs had huge eyes)
        C(170, -50, 34, sw=SWD), eye(172, -50, 1.3), cheek(205, 0),
    ], 520, 520, 1.0, rot=-25)
    return page(scene + [ich])


# --------------------------------------------------------------- 9 Elasmosaurus

def elasmosaurus():
    scene = [
        sun(830, 150, 58), cloud(250, 150, 0.8), cloud(560, 100, 0.5),
        waves(890, 60, 940, 18, 8), waves(970, 60, 940, 16, 8), waves(1050, 60, 940, 14, 8),
        fish(220, 1010, 0.8), fish(780, 1040, 0.8, flip=True),
        P("M70,880 Q110,820 170,830 Q220,840 230,885 Z", sw=SWD),
    ]
    e = [
        # body hump at the surface
        P("M480,890 Q560,760 740,770 Q860,780 900,890 Z"),
        # tail tip
        P("M890,880 Q930,840 950,860 Q930,880 920,890 Z", sw=SWD),
        # waving flipper
        P("M780,800 Q850,700 900,680 Q900,730 820,830 Z"),
        Ln("M890,650 Q910,640 920,620 M920,690 Q940,688 958,676", sw=SWD - 2),
        # extremely long S-shaped neck
        P("M520,840 Q440,720 470,580 Q500,450 420,360 Q370,300 380,250 "
          "L440,250 Q440,300 480,340 Q570,440 540,580 Q510,720 600,820 Z"),
        Ln("M500,780 Q520,770 540,780 M480,640 Q500,630 520,640 M470,500 Q490,490 510,500 "
           "M430,380 Q450,370 470,380", sw=SWD - 3),
        # small cute head
        E(420, 210, 80, 62),
        smile(460, 232, 28, 14),
        eye(410, 192, 1.1), cheek(455, 212),
    ]
    return page(scene + e)


# ---------------------------------------------------------------- 10 Liopleurodon

def liopleurodon():
    scene = [
        sea_floor(1010), rock(200, 1010, 1.2), rock(820, 1010, 0.9),
        seaweed(380, 1010, 0.8, 200), seaweed(650, 1010, 0.9, 220),
        shell(520, 1025, 0.7), star(900, 960, 26),
        jelly(160, 230, 1.0), jelly(840, 200, 0.8), jelly(820, 720, 0.7),
        bubble(120, 500, 16), bubble(150, 440, 11), bubble(890, 480, 14),
    ]
    l_ = [
        # tail
        P("M720,560 Q820,560 880,500 Q860,580 740,620 Z"),
        # back flippers
        P("M640,620 Q700,720 690,800 Q650,760 620,650 Z"),
        P("M700,560 Q790,500 840,420 Q800,520 720,590 Z"),
        # body: chunky
        E(560, 580, 190, 110, rot=-5),
        E(540, 620, 120, 55, rot=-5, sw=SWD),
        # front flippers
        P("M460,630 Q420,740 360,800 Q350,730 410,640 Z"),
        P("M520,500 Q560,420 610,380 Q610,440 560,510 Z"),
        # BIG head, short neck
        P("M150,540 Q150,380 330,370 Q450,370 470,470 Q480,600 340,640 Q190,660 150,540 Z"),
        Ln("M170,560 Q300,590 440,540", sw=SWD),
        Ln("M200,566 L206,552 M250,578 L254,562 M300,582 L302,566 M350,576 L350,560 M400,562 L398,548",
           sw=SWD - 2),
        eye(300, 450, 1.35), cheek(370, 500), Dot(175, 500, 6),
    ]
    return page(scene + l_)


ITEMS = [
    ("Pteranodon Flies High", pteranodon,
     "Pteranodon was a flying reptile, not a dinosaur."),
    ("Quetzalcoatlus Over the Volcano", quetzalcoatlus,
     "Quetzalcoatlus was as tall as a giraffe!"),
    ("Rhamphorhynchus Catches a Fish", rhamphorhynchus,
     "Rhamphorhynchus had a long tail with a diamond tip."),
    ("Archaeopteryx on a Branch", archaeopteryx,
     "Archaeopteryx had feathers, wings and teeth."),
    ("Dimorphodon Sits on a Cliff", dimorphodon,
     "Dimorphodon had a big head and a short beak."),
    ("Plesiosaurus Swims Along", plesiosaurus,
     "Plesiosaurus swam with four big flippers."),
    ("Mosasaurus Blows Bubbles", mosasaurus,
     "Mosasaurus was a giant sea lizard."),
    ("Ichthyosaurus Jumps the Waves", ichthyosaurus,
     "Ichthyosaurus was shaped a lot like a dolphin."),
    ("Elasmosaurus Says Hi", elasmosaurus,
     "Elasmosaurus had a super long neck."),
    ("Liopleurodon in the Deep Sea", liopleurodon,
     "Liopleurodon had a huge head and strong jaws."),
]

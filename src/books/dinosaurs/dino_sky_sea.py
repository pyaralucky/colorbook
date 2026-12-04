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


def paddle(x, y, length, width, rot=0):
    """Rounded flipper rooted at (x, y), pointing along angle rot (deg, 0 = right)."""
    L, w = length, width
    d = (f"M0,{-w/2:.1f} C{L*0.45:.1f},{-w*1.05:.1f} {L:.1f},{-w*0.55:.1f} {L:.1f},0 "
         f"C{L:.1f},{w*0.45:.1f} {L*0.45:.1f},{w*0.8:.1f} 0,{w/2:.1f} Z")
    return G(P(d), x, y, 1.0, rot=rot)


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
        cloud(820, 110, 0.6), cloud(160, 120, 0.55),
        volcano(700, 1010, 1.05), smoke(700, 730, 0.75), smoke(760, 640, 0.5),
        ground(1010), palm(170, 1015, 0.75),
        grass(380, 1050), grass(520, 1045), grass(900, 1050),
    ]
    q = [
        # far wing (up-left, behind)
        P("M520,430 Q470,250 560,90 Q580,150 570,180 Q610,200 600,240 Q640,260 620,300 "
          "Q650,330 620,360 Q630,400 590,430 Z"),
        # near wing (up-right)
        P("M540,420 Q640,250 880,130 Q860,190 840,220 Q800,240 790,280 Q750,300 740,340 "
          "Q700,360 690,400 Q650,420 640,460 Z"),
        Ln("M560,420 Q660,290 840,170", sw=SWD - 3),
        # trailing legs
        P("M630,450 Q720,470 790,470 Q808,480 796,494 Q720,500 620,480 Z", sw=SWD),
        # body
        E(560, 440, 110, 62, rot=-8),
        E(560, 460, 60, 30, rot=-8, sw=SWD),
        # long neck
        P("M480,430 Q420,400 380,330 L430,310 Q460,370 510,400 Z"),
        # crest
        P("M360,250 Q370,190 420,170 Q410,230 400,265 Z"),
        # very long beak
        P("M330,300 Q220,330 90,400 Q230,385 345,350 Z"),
        Ln("M335,328 Q220,360 110,396", sw=SWD - 3),
        C(380, 300, 60),
        eye(388, 288, 1.0), cheek(410, 322, 0.8), smile(372, 332, 12, 7),
    ]
    return page(scene + [G(q, -40, 0, 1.08)])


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
        P("M470,470 Q420,330 260,210 Q290,270 300,295 Q340,315 350,345 Q390,365 400,395 "
          "Q430,415 440,450 Z"),
        Ln("M460,460 Q400,350 300,260", sw=SWD - 3),
        # body
        E(470, 500, 95, 60, rot=-15),
        # legs
        E(420, 560, 34, 16, rot=-30), E(470, 565, 34, 16, rot=-20),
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
    return page(scene + [G(r, -17, 10, 1.1)])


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
        sun(840, 140, 56), cloud(230, 120, 0.75), cloud(560, 200, 0.5),
        waves(820, 560, 940, 16, 4), waves(900, 560, 940, 14, 4), waves(980, 560, 940, 12, 4),
        P("M60,1070 L60,690 Q80,650 160,640 Q320,628 460,640 Q540,650 560,720 "
          "Q580,800 530,860 Q580,960 550,1070 Z"),
        Ln("M120,780 Q200,770 260,790 M320,920 Q390,900 450,920 M140,980 Q190,970 230,990", sw=SWD - 2),
        grass(120, 645), flower(500, 560, 0.65), grass(470, 640),
        fish(780, 1040, 0.8, flip=True),
    ]
    d = [
        # tail
        Ln("M200,560 Q120,560 100,500", sw=SW),
        P("M100,500 L80,470 L110,450 L125,485 Z", sw=SWD),
        # body sitting
        E(290, 545, 120, 100),
        E(320, 575, 62, 55, sw=SWD),
        # feet resting on cliff top
        E(250, 636, 34, 14), E(340, 636, 34, 14),
        # folded wing (teardrop) on the side
        P("M220,480 Q150,520 170,600 Q220,630 280,600 Q300,540 260,480 Z"),
        Ln("M190,560 Q230,580 270,590", sw=SWD - 3),
        # big puffin-like head with a deep beak
        C(390, 380, 100),
        P("M470,330 Q620,340 680,385 Q620,440 470,430 Z"),
        Ln("M478,382 Q590,384 672,386", sw=SWD - 3),
        Ln("M540,345 Q552,382 540,420 M596,352 Q608,382 598,414", sw=SWD - 3),
        eye(395, 355, 1.2), cheek(430, 415), smile(380, 420, 16, 9),
    ]
    return page(scene + [G(d, 0, 0, 1.05)])


# --------------------------------------------------------------- 6 Plesiosaurus

def plesiosaurus():
    scene = [
        waves(120, 60, 940, 16, 8),
        sea_floor(1010), seaweed(120, 1010, 1.0, 260), seaweed(880, 1010, 0.9, 230),
        rock(720, 1010, 0.9), shell(300, 1020, 0.7), shell(560, 1030, 0.6, rot=15),
        fish(840, 300, 0.9, flip=True), fish(170, 640, 0.8),
        bubble(390, 210, 16), bubble(430, 160, 11), bubble(860, 500, 14),
    ]
    p_ = [
        # far flippers
        paddle(700, 690, 150, 60, 50), paddle(500, 700, 140, 56, 120),
        # tail
        P("M760,620 Q860,600 920,540 Q900,630 770,670 Z"),
        # body
        E(620, 640, 180, 105, rot=-5),
        E(600, 675, 115, 50, rot=-5, sw=SWD),
        # near flippers
        paddle(750, 680, 170, 66, 40), paddle(520, 690, 170, 66, 130),
        # neck (thicker)
        P("M490,600 Q380,560 360,440 Q356,410 372,390 L450,392 Q440,480 520,550 Z"),
        # head
        E(405, 330, 95, 75),
        smile(445, 362, 32, 15),
        eye(395, 308, 1.15), cheek(445, 335),
    ]
    return page(scene + p_)


# ----------------------------------------------------------------- 7 Mosasaurus

def mosasaurus():
    scene = [
        waves(120, 60, 940, 16, 8),
        sea_floor(1010), seaweed(150, 1010, 1.0, 250), seaweed(900, 1010, 0.8, 200),
        rock(330, 1010, 1.0), shell(820, 1020, 0.7),
        fish(200, 290, 0.8), fish(850, 850, 0.8, flip=True),
    ]
    m = [
        # tail fin
        P("M780,520 Q880,480 940,400 Q930,480 900,520 Q940,580 930,650 Q870,590 780,580 Z"),
        # far flippers
        paddle(500, 600, 120, 50, 120), paddle(690, 590, 110, 46, 80),
        # body
        P("M300,460 Q420,400 600,430 Q740,450 800,520 Q760,590 600,610 Q420,620 300,580 Z"),
        P("M330,560 Q450,600 600,590 Q720,580 770,545 Q700,560 600,565 Q450,570 330,540 Z", sw=SWD),
        # near flippers
        paddle(430, 590, 140, 58, 115), paddle(650, 595, 130, 54, 70),
        # big head
        E(260, 480, 140, 100),
        Ln("M140,520 Q240,580 360,530", sw=SWD),
        Ln("M175,542 L182,528 M215,556 L221,540 M255,562 L260,546 M295,558 L298,542", sw=SWD - 2),
        eye(260, 445, 1.25), cheek(300, 495), Dot(150, 470, 6),
    ]
    bubbles = [bubble(110, 420, 18), bubble(80, 340, 24), bubble(130, 260, 16), bubble(90, 190, 12)]
    return page(scene + m + bubbles)


# ------------------------------------------------------------- 8 Ichthyosaurus

def ichthyosaurus():
    scene = [
        sun(160, 150, 58), cloud(780, 130, 0.8), cloud(500, 220, 0.5),
        waves(830, 60, 940, 18, 8), waves(910, 60, 940, 16, 8), waves(990, 60, 940, 14, 8),
        splash(260, 830, 1.0),
        fish(700, 960, 0.9, flip=True), fish(250, 1050, 0.8),
        bubble(480, 1010, 14), bubble(860, 1060, 12),
    ]
    ich = G([
        # tail flukes
        P("M-300,40 Q-380,-30 -400,-120 Q-350,-60 -310,-40 Q-350,40 -380,150 Q-320,90 -270,70 Z"),
        # dorsal fin
        P("M-40,-120 Q10,-210 80,-215 Q60,-160 60,-110 Z"),
        # far flipper
        paddle(-150, 70, 90, 40, 120),
        # body
        P("M-310,40 Q-200,-130 40,-130 Q220,-130 270,-40 Q250,50 120,85 Q-60,125 -310,40 Z"),
        P("M-260,55 Q-80,105 100,75 Q200,55 245,5 Q180,45 100,55 Q-80,75 -260,55 Z", sw=SWD),
        # snout (shorter, rounded tip)
        P("M250,-60 Q320,-56 360,-34 Q366,-18 352,-10 Q310,4 255,4 Z"),
        Ln("M262,-24 L350,-24", sw=SWD - 3),
        # near flipper
        paddle(40, 60, 120, 50, 110),
        # huge eye
        C(170, -55, 38, sw=SWD), eye(172, -55, 1.35), cheek(210, 0),
    ], 540, 520, 1.05, rot=-22)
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
        P("M470,890 Q560,750 740,760 Q870,770 910,890 Z"),
        P("M900,880 Q940,840 960,860 Q940,880 930,890 Z", sw=SWD),
        # waving flipper with motion marks
        paddle(800, 790, 150, 60, -55),
        Ln("M920,610 Q945,600 960,580 M950,660 Q972,656 988,642", sw=SWD - 2),
        # extremely long S-shaped neck (thicker)
        P("M510,850 Q420,720 455,580 Q490,450 405,365 Q350,305 362,250 "
          "L450,250 Q450,300 490,335 Q590,440 560,585 Q530,720 620,830 Z"),
        Ln("M500,790 Q525,778 552,790 M470,650 Q495,638 522,650 M462,510 Q490,498 520,510 "
           "M420,390 Q446,378 474,390", sw=SWD - 3),
        # small cute head
        E(410, 205, 88, 66),
        smile(452, 230, 30, 15),
        eye(400, 186, 1.15), cheek(450, 208),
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
        # far flippers
        paddle(650, 640, 140, 56, 75), paddle(700, 560, 120, 48, -40),
        # body: chunky
        E(560, 580, 190, 110, rot=-5),
        E(540, 620, 120, 55, rot=-5, sw=SWD),
        # near flippers
        paddle(470, 640, 160, 62, 115), paddle(540, 500, 120, 48, -60),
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
     "Dimorphodon had a big head and two kinds of teeth."),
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

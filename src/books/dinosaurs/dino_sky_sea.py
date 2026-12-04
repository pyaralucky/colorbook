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

def ptero_wing(flip=False):
    """Leathery wing: shoulder -> wrist (with claws) -> long finger tip -> scalloped edge -> hip."""
    w = [P("M455,505 L240,405 Q150,415 60,480 Q150,500 200,540 Q270,555 310,598 "
           "Q380,606 455,650 Z"),
         Ln("M440,520 Q330,470 245,420", sw=SWD - 3),
         Ln("M240,405 Q232,372 212,362 M240,405 Q220,388 198,388", sw=SWD - 1)]
    return G(w, 1000, 0, 1.0, flip=True) if flip else "".join(w)


def pteranodon():
    scene = [sun(140, 140, 50), cloud(830, 150, 0.75), cloud(560, 90, 0.45),
             ground(1010, 150, 850), grass(260, 1050), grass(500, 1060), grass(740, 1050),
             flower(330, 1010, 0.6, stem=0), flower(680, 1015, 0.6, stem=0)]
    body = [
        ptero_wing(), ptero_wing(flip=True),
        E(470, 705, 18, 32, rot=15), E(530, 705, 18, 32, rot=-15),
        R(465, 410, 70, 90, rx=30),
        E(500, 585, 74, 120),
        E(500, 612, 42, 70, sw=SWD),
        # long swept-back crest
        P("M445,350 Q330,300 210,262 Q300,330 430,405 Z"),
        # long straight pointed beak
        P("M525,352 Q660,366 800,398 Q660,428 525,424 Z"),
        # elongated head
        E(482, 385, 72, 58),
        Ln("M530,402 Q640,406 760,401", sw=SWD - 2),
        eye(482, 372, 1.25), cheek(520, 410, 0.9),
    ]
    return page(scene + body)


# ------------------------------------------------------------ 2 Quetzalcoatlus

def quetzalcoatlus():
    scene = [sun(840, 140, 52), cloud(620, 110, 0.6),
             volcano(210, 1000, 0.55), smoke(215, 845, 0.42),
             ground(1000), grass(380, 1040), grass(880, 1040), grass(620, 1045)]
    q = [
        # far limbs (behind)
        P("M596,660 Q588,820 580,985 L634,985 Q640,820 652,680 Z"),
        P("M744,752 Q758,870 776,985 L832,985 Q816,866 806,746 Z"),
        # folded wing finger rising behind the shoulder
        P("M560,660 Q630,560 730,490 Q712,585 630,705 Z"),
        Ln("M585,650 Q650,580 712,520", sw=SWD - 3),
        # tiny tail
        P("M770,690 Q815,688 838,664 Q822,708 776,718 Z", sw=SWD),
        # body
        E(650, 712, 140, 90, rot=-12),
        Ln("M560,760 Q650,790 750,750", sw=SWD - 2),
        # near hind leg + foot
        P("M692,760 Q710,880 728,985 L798,985 Q780,868 768,750 Z"),
        E(770, 992, 40, 13),
        # near front limb (folded wing used as a walking arm) + knuckle
        P("M528,650 Q488,810 458,982 L534,986 Q562,824 612,684 Z"),
        E(492, 992, 44, 14),
        # long neck
        P("M532,690 Q446,500 386,330 L440,310 Q506,480 598,656 Z"),
        # small crest
        P("M412,262 Q442,186 506,172 Q486,232 452,276 Z"),
        # very long stiff beak
        P("M368,278 Q226,330 70,424 Q242,382 376,334 Z"),
        Ln("M372,306 Q240,350 100,416", sw=SWD - 3),
        E(404, 300, 62, 50),
        eye(410, 288, 1.0), cheek(430, 322, 0.8),
    ]
    return page(scene + q)


# ---------------------------------------------------------- 3 Rhamphorhynchus

def rhamphorhynchus():
    scene = [sun(120, 120, 46), cloud(400, 110, 0.6),
             waves(1010, 60, 940, 16, 7), waves(1070, 60, 940, 14, 7),
             splash(700, 1010, 0.7)]
    r = [
        # long tail curving down with a diamond vane
        Ln("M370,545 Q300,720 380,820 Q440,890 405,945", sw=SW),
        P("M405,945 L360,985 L405,1030 L450,985 Z"),
        # far wing (raised)
        P("M455,455 Q385,285 205,160 Q236,230 244,262 Q292,282 302,322 Q352,342 362,382 "
          "Q402,400 412,440 Z"),
        Ln("M445,450 Q380,330 260,220", sw=SWD - 3),
        # body
        E(470, 505, 122, 76, rot=-15),
        E(480, 530, 64, 34, rot=-15, sw=SWD),
        E(420, 578, 36, 16, rot=-30), E(470, 585, 36, 16, rot=-20),
        # near wing (lowered, scalloped)
        P("M450,522 Q300,520 90,600 Q150,620 180,632 Q222,662 262,652 Q292,690 342,672 "
          "Q382,692 425,640 Z"),
        Ln("M440,535 Q300,560 150,610", sw=SWD - 3),
        # long narrow toothy beak holding a fish
        G([P("M-50,0 Q-10,-34 34,0 Q-10,34 -50,0 Z"), P("M30,0 L66,-24 L60,0 L66,24 Z"),
           Ln("M-20,-20 Q-30,0 -20,20", sw=SWD - 3), Dot(-34, -6, 5)], 870, 455, 1.0, rot=75),
        P("M636,352 Q780,362 900,392 Q780,414 636,414 Z"),
        Ln("M680,412 l6,14 l6,-14 M722,410 l6,14 l6,-13 M764,405 l5,12 l5,-11", sw=SWD - 3),
        # elongated head
        E(600, 382, 74, 56),
        eye(598, 370, 1.15), cheek(632, 404, 0.85),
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
        P("M540,362 Q620,372 650,398 Q620,424 540,424 Z"),
        Ln("M548,398 L644,398", sw=SWD - 3),
        Ln("M570,400 l4,9 l4,-9 M596,400 l4,9 l4,-9", sw=SWD - 4),
        E(468, 384, 96, 82),
        # head feathers
        P("M420,300 Q410,250 440,250 Q450,280 460,292 Z", sw=SWD),
        P("M455,290 Q460,240 490,246 Q486,276 480,294 Z", sw=SWD),
        eye(490, 370, 1.15), cheek(520, 420),
    ]
    return page(scene + a)


# --------------------------------------------------------------- 5 Dimorphodon

def dimorphodon():
    scene = [sun(850, 130, 52), cloud(200, 110, 0.7),
             waves(820, 690, 940, 16, 3), waves(900, 690, 940, 14, 3), waves(980, 690, 940, 12, 3)]
    d = [
        # cliff
        P("M60,900 L60,690 Q80,650 160,640 Q320,628 460,640 Q540,650 560,720 "
          "Q580,800 540,900 Z"),
        Ln("M120,780 Q200,770 260,790 M330,860 Q390,845 440,860", sw=SWD - 2),
        grass(110, 645), grass(470, 640),
        # tail
        Ln("M200,560 Q120,560 100,500", sw=SW),
        P("M100,500 L80,470 L110,450 L125,485 Z", sw=SWD),
        # body
        E(290, 545, 120, 100),
        E(320, 575, 62, 55, sw=SWD),
        E(250, 636, 34, 14), E(340, 636, 34, 14),
        # folded wing
        P("M220,480 Q150,520 170,600 Q220,630 280,600 Q300,540 260,480 Z"),
        Ln("M190,560 Q230,580 270,590", sw=SWD - 3),
        # deep puffin-like beak
        P("M470,330 Q620,340 680,385 Q620,440 470,430 Z"),
        Ln("M478,382 Q590,384 672,386", sw=SWD - 3),
        Ln("M540,345 Q552,382 540,420 M596,352 Q608,382 598,414", sw=SWD - 3),
        # big boxy head
        P("M300,330 Q298,262 385,262 Q478,262 494,334 Q504,420 432,452 Q338,464 304,420 "
          "Q292,378 300,330 Z"),
        eye(398, 345, 1.25), cheek(440, 405), smile(388, 418, 16, 9),
    ]
    return page(scene + [G(d, -20, -50, 1.25)])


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
        P("M330,330 Q330,262 410,256 Q480,252 520,290 Q548,318 530,346 Q500,382 420,386 "
          "Q336,388 330,330 Z"),
        smile(468, 350, 36, 16),
        eye(400, 306, 1.15), cheek(452, 322),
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
    scene = [sun(840, 140, 54), cloud(600, 110, 0.55),
             fish(200, 1010, 0.8), fish(790, 1050, 0.8, flip=True)]
    e = [
        # rear flipper waving + tail
        paddle(790, 760, 170, 64, -40),
        Ln("M920,580 Q945,570 960,550 M950,630 Q972,626 988,612", sw=SWD - 2),
        P("M820,800 Q890,790 930,760 Q915,815 830,830 Z"),
        # rounded body at the surface
        P("M360,840 Q370,690 600,676 Q830,690 845,840 Z"),
        Ln("M450,800 Q600,760 760,800", sw=SWD - 2),
        # front flipper
        paddle(420, 800, 180, 66, 165),
        # thick-based neck tapering up, gentle S
        P("M400,790 Q326,610 396,460 Q446,350 372,250 L462,236 Q526,350 486,466 "
          "Q440,600 532,740 Z"),
        Ln("M410,700 Q446,690 480,700 M392,560 Q426,550 460,562 M404,420 Q434,412 462,424",
           sw=SWD - 3),
        # bigger head with snout
        P("M318,222 Q320,150 410,140 Q500,136 540,180 Q560,214 530,236 Q470,262 400,258 "
          "Q326,258 318,222 Z"),
        smile(468, 224, 40, 18),
        eye(408, 190, 1.25), cheek(462, 200),
        waves(842, 60, 940, 18, 8), waves(920, 60, 940, 16, 8), waves(1000, 60, 940, 14, 8),
    ]
    return page(scene + e)


# ---------------------------------------------------------------- 10 Liopleurodon

def liopleurodon():
    scene = [sea_floor(1010), rock(170, 1010, 1.0), rock(840, 1010, 0.8),
             seaweed(380, 1010, 0.7, 160), seaweed(640, 1010, 0.8, 180), shell(520, 1025, 0.7),
             jelly(170, 210, 0.9), jelly(830, 190, 0.75),
             bubble(110, 430, 14), bubble(140, 380, 10), bubble(880, 420, 13)]
    l_ = [
        # far flippers
        paddle(500, 462, 170, 64, -115), paddle(722, 474, 150, 58, -60),
        # short thick neck (behind body and head)
        R(320, 462, 110, 128, rx=40),
        # teardrop body with a short pointed tail (no tail fin)
        P("M360,450 Q520,395 690,448 Q800,492 905,520 Q800,556 690,602 Q520,655 360,604 Z"),
        Ln("M420,580 Q560,610 700,570", sw=SWD - 2),
        # near flippers
        paddle(470, 600, 220, 82, 110), paddle(700, 590, 185, 70, 72),
        # massive long crocodile-like head
        P("M100,520 Q110,465 210,452 Q330,438 392,470 L400,590 Q300,606 205,594 "
          "Q110,584 100,542 Z"),
        Ln("M112,536 Q250,560 394,544", sw=SWD),
        Ln("M150,540 l5,12 l5,-11 M200,548 l5,12 l5,-11 M250,552 l5,12 l5,-11 M300,552 l5,12 l5,-11",
           sw=SWD - 3),
        eye(322, 478, 1.2), Dot(128, 498, 6),
    ]
    return page(scene + l_)


# ======================================================================
# Redrawn pages (coordinator pass): one smooth silhouette per creature,
# species-correct heads, creature filling most of the page.
# ======================================================================

def _teeth_row(x0, x1, y, n, h=12, up=False):
    out = []
    w = (x1 - x0) / n
    for i in range(n):
        a = x0 + i * w
        tip = y - h if up else y + h
        out.append(P(f"M{a + w*0.2:.1f},{y} L{a + w*0.5:.1f},{tip} L{a + w*0.8:.1f},{y} Z", sw=SWD - 3))
    return "".join(out)


def pteranodon_v2():
    def wing(flip=False):
        w = [P("M468,560 Q380,470 255,420 Q170,450 70,540 Q160,548 205,590 Q280,592 320,640 "
               "Q400,640 468,690 Z"),
             Ln("M460,566 Q370,490 262,430", sw=SWD - 2),
             Ln("M255,420 Q246,392 226,384 M255,420 Q236,404 214,404", sw=SWD - 1)]
        return G(w, 1000, 0, 1.0, flip=True) if flip else "".join(w)
    head = [
        P("M478,400 Q420,320 300,280 Q380,350 452,440 Z"),                      # swept-back crest
        P("M440,445 Q438,382 500,374 Q545,370 566,396 L800,446 Q730,476 566,474 "
          "Q505,486 468,474 Q440,464 440,445 Z"),                             # head + long beak
        Ln("M566,452 Q680,456 770,450", sw=SWD - 2),                          # beak line
        smile(536, 452, 18, 10), eye(506, 416, 1.15), cheek(478, 448, 0.8),
    ]
    body = [
        wing(), wing(True),
        P("M500,470 Q578,480 582,600 Q576,712 500,730 Q424,712 418,600 Q422,480 500,470 Z"),
        E(500, 615, 44, 74, sw=SWD),
        E(468, 744, 22, 14), E(532, 744, 22, 14),
    ]
    scene = [sun(150, 150, 55), cloud(780, 150, 0.9), cloud(560, 230, 0.55),
             ground(980), palm(150, 990, 0.85), palm(860, 995, 0.75),
             grass(360, 1035), grass(640, 1040)]
    return page(scene + body + head)


def quetzalcoatlus_v2():
    far_arm = P("M470,652 Q540,720 550,800 Q560,880 580,948 L632,948 Q620,870 610,790 Q598,700 530,636 Z")
    hind_far = P("M320,740 Q290,820 300,860 Q318,900 314,950 L366,950 Q372,900 358,860 Q348,820 380,760 Z")
    body = P("M300,720 Q290,620 400,600 Q500,585 560,640 Q600,700 540,770 Q440,800 330,780 Q300,760 300,720 Z")
    neck = P("M478,684 Q540,470 668,326 L752,368 Q640,490 612,692 Z")
    near_arm = P("M540,650 Q612,720 622,800 Q632,880 652,948 L708,948 Q692,870 682,790 Q670,700 602,636 Z")
    flap = P("M560,650 L630,820 Q520,760 440,640 Z", sw=SWD)
    hind = P("M372,744 Q342,822 352,862 Q372,902 368,952 L422,952 Q426,902 412,862 Q402,822 442,764 Z")
    crest = P("M700,300 Q650,230 580,212 Q630,270 682,322 Z")
    head = P("M650,338 Q652,276 716,270 Q760,268 784,300 L960,388 Q890,398 784,370 "
             "Q742,378 704,370 Q656,362 650,338 Z")
    feet = [E(320, 958, 34, 13), E(400, 960, 36, 14), E(565, 956, 38, 13), E(670, 956, 40, 14)]
    face = [Ln("M784,334 Q870,360 950,386", sw=SWD - 2), smile(752, 336, 16, 9),
            eye(714, 306, 1.1), cheek(690, 340, 0.75)]
    scene = [sun(860, 140, 55), cloud(470, 120, 0.8), volcano(150, 980, 0.62), smoke(150, 800, 0.6),
             ground(985), grass(780, 1040), grass(240, 1045), flower(880, 1015, 0.7, stem=0)]
    return page(scene + [far_arm, hind_far, crest, neck, body, flap, hind, near_arm, head] + feet + face)


def rhamphorhynchus_v2():
    far_wing = P("M430,610 Q350,690 256,766 Q228,752 246,724 Q282,712 290,690 Q330,680 336,652 Q366,640 380,600 Z")
    tail = P("M392,604 Q270,660 156,724 L166,742 Q282,684 402,628 Z", sw=SWD)
    vane = P("M162,732 L104,702 L80,752 L136,780 Z")
    near_wing = [P("M455,545 Q380,440 300,330 Q236,300 196,324 Q236,372 256,414 Q300,430 302,466 Q342,482 342,520 Q374,540 372,600 Z"),
                 Ln("M448,548 L306,346", sw=SWD - 2),
                 Ln("M300,330 Q300,300 284,288 M300,330 Q284,312 262,310", sw=SWD - 1)]
    body = P("M380,600 Q384,530 470,522 Q560,518 572,572 Q570,630 480,642 Q396,648 380,600 Z")
    head = P("M540,548 Q538,494 592,488 Q626,486 646,504 L820,544 Q740,568 646,562 "
             "Q596,576 564,570 Q540,566 540,548 Z")
    teeth = _teeth_row(650, 800, 552, 6, 11)
    face = [Ln("M646,552 L812,548", sw=SWD - 2), eye(588, 518, 1.1), cheek(566, 548, 0.7)]
    legs = [Ln("M450,640 L436,690 M490,640 L486,692", sw=SWD), E(430, 696, 16, 9), E(482, 698, 16, 9)]
    catch = G(fish(0, 0, 1.25), 846, 568, 1.0, rot=80)
    scene = [sun(160, 150, 55), cloud(760, 150, 0.85), cloud(520, 250, 0.5),
             waves(900, 60, 940, 18, 8), waves(970, 90, 910, 16, 7), fish(300, 1040, 0.9), bubble(700, 1035, 14),
             splash(846, 900, 0.7)]
    return page(scene + [far_wing, tail, vane] + near_wing + [body] + legs + [head, teeth] + face + [catch])


def dimorphodon_v2():
    cliff = [P("M60,1060 L60,730 Q120,700 220,705 L560,705 Q610,712 622,770 L650,1060 Z"),
             Ln("M150,800 Q200,790 260,810 M380,880 Q430,870 500,890 M200,960 Q260,950 300,975", sw=SWD - 2)]
    sea = [waves(860, 660, 940, 16, 3), waves(930, 660, 940, 16, 3), waves(1000, 660, 940, 16, 3)]
    tail = [P("M300,640 Q200,610 120,560 L112,578 Q200,632 300,664 Z", sw=SWD),
            P("M118,568 L70,540 L72,600 Z")]
    legs = [P("M350,660 L344,700 L380,700 L384,660 Z", sw=SWD), P("M420,660 L418,700 L452,700 L454,660 Z", sw=SWD),
            E(360, 706, 30, 11), E(436, 706, 30, 11)]
    body = P("M290,610 Q300,520 400,515 Q500,512 500,600 Q496,680 400,685 Q300,688 290,610 Z")
    wing = P("M330,560 Q250,600 268,690 Q330,662 392,612 Q372,576 330,560 Z", sw=SWD)
    neck = P("M420,560 Q410,500 460,488 L500,540 Q470,580 440,600 Z")
    head = P("M430,520 Q414,404 510,392 Q574,388 604,424 L720,466 Q712,526 630,548 "
             "Q566,566 506,560 Q440,558 430,520 Z")
    face = [Ln("M604,470 Q656,490 716,476", sw=SWD - 1), _teeth_row(616, 700, 476, 4, 11),
            Ln("M604,424 Q614,446 604,470", sw=SWD - 2),
            eye(512, 454, 1.35), cheek(486, 506, 0.85)]
    scene = [sun(820, 150, 60), cloud(260, 150, 0.9), cloud(560, 250, 0.55), fish(800, 1030, 1.0)]
    return page(scene + cliff + sea + tail + legs + [body, wing, neck, head] + face)


def elasmosaurus_v2():
    neck = P("M388,886 C296,700 470,520 302,342 L394,306 C562,520 422,700 524,870 Z")
    head = P("M290,322 Q270,262 330,247 Q382,240 404,266 L486,288 Q476,318 404,324 "
             "Q340,348 300,338 Z")
    face = [Ln("M406,300 Q440,306 478,300", sw=SWD - 2), smile(380, 304, 14, 8), Dot(470, 285, 5),
            eye(344, 284, 1.05), cheek(326, 312, 0.7)]
    body = P("M380,890 Q404,786 600,780 Q790,786 820,890 Z")
    tail = P("M800,880 Q860,860 920,890 Q860,896 810,892 Z", sw=SWD)
    flipper_back = paddle(760, 850, 170, 70, rot=-40)
    flipper_front = paddle(470, 860, 150, 64, rot=200)
    spots = [C(560, 830, 16, sw=SWD - 2), C(640, 820, 12, sw=SWD - 2), C(700, 845, 14, sw=SWD - 2)]
    water = [f'<rect x="60" y="890" width="880" height="200" fill="#fff"/>',
             waves(890, 60, 940, 18, 8), waves(960, 90, 910, 16, 7), waves(1030, 60, 940, 16, 8)]
    scene = [sun(820, 150, 60), cloud(560, 130, 0.85), cloud(800, 330, 0.55), fish(230, 1000, 1.0),
             fish(760, 1065, 0.85, flip=True), bubble(330, 1060, 13)]
    motion = Ln("M880,760 Q900,740 910,710 M860,740 Q876,720 880,696", sw=SWD - 2)
    return page([scene[0], scene[1], scene[2]] + [flipper_front, flipper_back, neck, head, body, tail] + spots +
                face + water + scene[3:] + [motion])


ITEMS = [
    ("Pteranodon Flies High", pteranodon_v2,
     "Pteranodon was a flying reptile, not a dinosaur."),
    ("Quetzalcoatlus Over the Volcano", quetzalcoatlus_v2,
     "Quetzalcoatlus was as tall as a giraffe!"),
    ("Rhamphorhynchus Catches a Fish", rhamphorhynchus_v2,
     "Rhamphorhynchus had a long tail with a diamond tip."),
    ("Archaeopteryx on a Branch", archaeopteryx,
     "Archaeopteryx had feathers, wings and teeth."),
    ("Dimorphodon Sits on a Cliff", dimorphodon_v2,
     "Dimorphodon had a big head and two kinds of teeth."),
    ("Plesiosaurus Swims Along", plesiosaurus,
     "Plesiosaurus swam with four big flippers."),
    ("Mosasaurus Blows Bubbles", mosasaurus,
     "Mosasaurus was a giant sea lizard."),
    ("Ichthyosaurus Jumps the Waves", ichthyosaurus,
     "Ichthyosaurus was shaped a lot like a dolphin."),
    ("Elasmosaurus Says Hi", elasmosaurus_v2,
     "Elasmosaurus had a super long neck."),
    ("Liopleurodon in the Deep Sea", liopleurodon,
     "Liopleurodon had a huge head and strong jaws."),
]

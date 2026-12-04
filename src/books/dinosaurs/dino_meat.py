"""Meat-eaters (10) - cute and friendly theropods."""
import math
from lib import *

# ------------------------------------------------------------ local helpers


def volcano(x, y, s=1.0):
    """Little volcano with a puff of smoke; (x, y) = base centre."""
    return (P(f"M{x - 170*s},{y} L{x - 55*s},{y - 190*s} Q{x},{y - 205*s} {x + 55*s},{y - 190*s} "
              f"L{x + 170*s},{y} Z") +
            Ln(f"M{x - 55*s},{y - 190*s} Q{x - 20*s},{y - 150*s} {x - 30*s},{y - 110*s} "
               f"M{x + 55*s},{y - 190*s} Q{x + 30*s},{y - 140*s} {x + 45*s},{y - 100*s}", sw=SWD) +
            G(cloud(0, 0, 1), x + 10*s, y - 260*s, 0.55*s))


def palm(x, y, s=1.0, flip=False):
    """Palm tree; (x, y) = base of trunk."""
    parts = [P("M-18,0 Q-10,-150 22,-300 L48,-296 Q20,-150 18,0 Z"),
             Ln("M-12,-60 L16,-62 M-6,-130 L24,-128 M4,-200 L34,-196", sw=SWD - 2)]
    for rot in (-150, -105, -60, -15, 30):
        parts.append(G(P("M0,0 Q60,-40 150,-10 Q70,0 0,0 Z", sw=SWD), 35, -300, 1, rot=rot + 90))
    parts.append(C(30, -300, 16, sw=SWD))
    return G(parts, x, y, s, flip=flip)


def fern(x, y, s=1.0, flip=False):
    """Fern frond; (x, y) = base."""
    parts = [Ln("M0,0 Q10,-90 60,-170", sw=SWD)]
    for i in range(5):
        t = i / 5
        px, py = 4 + 50 * t * t + 8 * t, -30 - 130 * t
        sz = 1 - t * 0.55
        parts.append(G(P("M0,0 Q20,-22 52,-10 Q22,8 0,0 Z", sw=SWD - 1), px, py, sz, rot=-25))
        parts.append(G(P("M0,0 Q-20,-22 -52,-10 Q-22,8 0,0 Z", sw=SWD - 1), px, py, sz, rot=25))
    return G(parts, x, y, s, flip=flip)


def pebble(x, y, s=1.0):
    return E(x, y, 26*s, 14*s, sw=SWD)


def foot(x, y, s=1.0, toes=3):
    """Chunky dino foot with rounded toes; (x, y) = sole centre."""
    out = [E(x, y - 4*s, 62*s, 26*s)]
    for i in range(toes):
        tx = x + (i - (toes - 1) / 2) * 34*s + 18*s
        out.append(Ln(f"M{tx},{y + 18*s} L{tx},{y + 4*s}", sw=SWD - 2))
    return "".join(out)


def head_path(open_mouth=False):
    """Cute theropod head facing right, centred near (0, 0)."""
    if open_mouth:
        return ("M-90,40 Q-110,-60 -25,-95 Q60,-115 105,-62 Q175,-55 180,-10 "
                "L60,10 L175,30 Q170,70 110,78 Q10,90 -90,40 Z")
    return ("M-90,40 Q-110,-60 -25,-95 Q60,-115 105,-62 Q175,-52 180,-2 "
            "Q182,48 118,60 Q20,75 -90,40 Z")


def head(x, y, s=1.0, mouth="smile", eyes="open", rot=0, teeth=False):
    parts = [P(head_path(mouth == "open"))]
    if mouth == "open":
        parts.append(P("M60,10 L175,30 Q140,52 70,40 Z", sw=SWD))  # tongue area inside jaw
        parts.append(Ln("M80,24 Q120,30 150,32", sw=SWD - 3))
    elif mouth == "smile":
        parts.append(Ln("M55,22 Q115,52 170,14", sw=SWD))
        if teeth:
            parts.append(P("M95,34 L104,48 L113,38 Z", sw=SWD - 4))
            parts.append(P("M128,36 L136,49 L144,34 Z", sw=SWD - 4))
    elif mouth == "o":
        parts.append(E(140, 30, 18, 20, sw=SWD))
    elif mouth == "fish":
        pass
    parts.append(Dot(160, -22, 7))
    if eyes == "open":
        parts.append(eye(10, -35, 1.5))
    elif eyes == "closed":
        parts.append(closed_eye(10, -32, 1.6))
    elif eyes == "sleep":
        parts.append(sleepy_eye(10, -32, 1.6))
    elif eyes == "up":
        parts.append(f'<ellipse cx="18" cy="-48" rx="19" ry="25" fill="#000"/>'
                     f'<circle cx="24" cy="-58" r="7" fill="#fff"/>')
    parts.append(cheek(40, 12, 1.2))
    return G(parts, x, y, s, rot=rot)


def leg(x, top, length=150, w=74):
    return R(x - w/2, top, w, length, rx=w/2)


def thigh(x, y, rx=80, ry=100, rot=8):
    return E(x, y, rx, ry, rot=rot)


def arm(x, y, s=1.0, rot=30):
    """Tiny two-fingered arm."""
    return G([P("M0,-12 Q40,-16 52,4 Q44,16 30,10 Q12,14 0,12 Z", sw=SWD),
              Ln("M50,2 L62,-6 M48,10 L60,14", sw=SWD - 2)], x, y, s, rot=rot)


def scene_ground(y=930):
    return ground(y)


# ------------------------------------------------------------ the dinosaurs

def trex():
    """T. rex roaring a friendly hello, waving a tiny arm."""
    dino = [
        # tail
        P("M330,560 Q150,560 70,700 Q60,730 95,720 Q200,670 340,690 Z"),
        # far leg
        leg(560, 700, 190, 70), foot(575, 905, 0.9),
        # body
        E(460, 610, 190, 150, rot=-28),
        E(520, 660, 85, 105, rot=-28, sw=SWD),
        # back bumps
        Ln("M300,540 Q320,505 345,525 Q362,488 392,505 Q405,468 438,482", sw=SWD),
        # near leg
        thigh(400, 700, 95, 115, 6), leg(385, 760, 145, 84), foot(405, 915, 1.05),
        # neck
        P("M520,520 L585,395 L700,420 L640,560 Z"),
        # tiny arms
        arm(612, 600, 1.1, rot=20), arm(650, 470, 1.1, rot=-60),
        # head (roaring hello)
        head(650, 350, 1.55, mouth="open", eyes="open"),
    ]
    scene = [
        volcano(200, 930, 1.15), sun(850, 140, 55), cloud(560, 120, 0.8),
        palm(870, 930, 1.05, flip=True), fern(90, 935, 1.0), fern(760, 935, 0.8, flip=True),
        ground(930),
        pebble(250, 1010), pebble(620, 1040, 0.8), grass(470, 1030), grass(820, 1010),
        # roar lines (friendly 'hello' marks)
        Ln("M935,330 L985,305 M940,385 L995,385 M935,440 L985,465", sw=SW),
    ]
    return page(scene + dino)


def velociraptor():
    """Feathered velociraptor running fast (leaning forward, legs mid-stride)."""
    dino = [
        # feathery tail stretched back
        P("M330,560 Q200,520 80,470 Q120,500 70,520 Q130,540 95,575 Q190,590 330,620 Z"),
        # far leg back
        G([R(-30, 0, 56, 150, rx=28), foot(0, 160, 0.75)], 360, 640, 1, rot=35),
        # body
        E(430, 580, 150, 95, rot=-12),
        # wing feathers on arm
        P("M470,560 Q560,610 600,690 Q560,680 540,700 Q520,670 495,680 Q480,640 440,620 Z", sw=SWD),
        # near leg forward
        G([E(0, 20, 60, 80), R(-28, 40, 56, 140, rx=28), foot(10, 190, 0.85)], 460, 620, 1, rot=-25),
        # neck + head
        P("M500,520 L560,420 L650,450 L580,570 Z"),
        head(630, 390, 1.15, mouth="smile", eyes="open", teeth=True),
        # head feathers
        P("M545,330 Q520,280 560,290 Q560,250 595,275 Q610,240 630,280 L600,320 Z", sw=SWD),
        # body feather marks
        Ln("M380,540 Q395,560 410,540 M330,560 Q345,580 360,560", sw=SWD - 2),
    ]
    scene = [
        sun(160, 150, 55), cloud(780, 140, 0.9), cloud(450, 90, 0.55),
        # speed lines
        Ln("M60,640 L200,640 M40,700 L170,700 M80,760 L220,760", sw=SW),
        ground(930),
        fern(900, 935, 1.1, flip=True), fern(810, 935, 0.8),
        rock(160, 935, 1.0),
        pebble(400, 1010), grass(600, 1030), grass(250, 1040), pebble(780, 1040, 0.7),
    ]
    return page(scene + dino)


def spinosaurus():
    """Spinosaurus fishing with a rod from a riverbank."""
    dino = [
        # tail into water
        P("M300,640 Q170,640 80,720 Q70,745 105,738 Q200,700 320,720 Z"),
        # sail
        P("M300,560 Q290,330 380,300 Q430,250 480,300 Q540,280 570,330 Q620,360 600,540 Z"),
        Ln("M360,540 L370,340 M430,540 L435,300 M500,540 L505,320 M560,540 L572,370", sw=SWD - 1),
        # body (sitting)
        E(450, 640, 180, 135, rot=-10),
        E(520, 680, 80, 95, rot=-10, sw=SWD),
        # legs sitting: thigh + foot forward
        thigh(400, 730, 100, 80, 0), foot(470, 800, 1.1),
        # neck + long crocodile-like snout head
        P("M540,560 L600,450 L700,480 L640,600 Z"),
        G([P("M-90,40 Q-110,-60 -25,-95 Q60,-110 100,-70 Q230,-60 250,-20 Q256,20 220,30 "
             "Q60,60 -90,40 Z"),
           Ln("M60,18 Q150,40 240,8", sw=SWD), Dot(232, -24, 7), eye(5, -38, 1.5), cheek(40, 10, 1.2)],
          640, 430, 1.1),
        # arm holding rod
        arm(620, 650, 1.2, rot=-20),
    ]
    rod = [Ln("M660,640 L910,330", sw=SW), Ln("M910,330 Q930,520 905,700", sw=4)]
    fish = [G([E(0, 0, 50, 26), P("M45,0 L80,-22 L80,22 Z", sw=SWD), Dot(-28, -5, 5),
               Ln("M-50,0 Q-56,0 -58,4", sw=SWD - 3)], 860, 830, 1, flip=True)]
    scene = [
        sun(830, 140, 55), cloud(170, 130, 0.9), palm(130, 690, 0.8),
        Ln("M40,690 Q300,680 720,700", sw=SW),           # riverbank top
        Ln("M720,700 Q760,760 760,1000", sw=SW),           # bank edge
        waves(800, 760, 960, amp=12, n=2), waves(920, 760, 960, amp=12, n=2),
        waves(1040, 60, 960, amp=14, n=6),
        bubble(800, 760, 12), bubble(930, 890, 14),
        fern(220, 1000, 0.9), fern(560, 1010, 0.8, flip=True), rock(400, 1005, 0.9),
    ]
    return page(scene + rod + fish + dino)


def allosaurus():
    """Allosaurus curled up taking a nap."""
    dino = [
        # tail curling around front
        P("M300,760 Q120,780 130,880 Q160,950 380,935 Q560,930 640,890 Q520,895 380,895 "
          "Q220,895 220,850 Q230,820 320,820 Z"),
        # body lying
        E(470, 760, 230, 130),
        E(520, 800, 120, 70, sw=SWD),
        # back ridge bumps
        Ln("M300,660 Q320,625 350,645 Q370,610 405,630 Q425,600 460,620", sw=SWD),
        # folded leg
        E(380, 820, 95, 70), foot(470, 880, 1.0),
        # head resting on the ground
        G([P(head_path()), Ln("M55,22 Q115,52 170,14", sw=SWD), Dot(160, -22, 7),
           sleepy_eye(10, -32, 1.6), cheek(40, 12, 1.2),
           # allosaurus eyebrow horns
           P("M-20,-92 Q0,-130 30,-100 Z", sw=SWD), P("M30,-104 Q55,-138 78,-96 Z", sw=SWD)],
          700, 790, 1.35),
        arm(620, 820, 1.1, rot=10),
    ]
    zz = [Ln("M800,560 L840,560 L800,600 L840,600", sw=SW),
          Ln("M860,470 L910,470 L860,520 L910,520", sw=SW),
          Ln("M920,380 L970,380 L920,435 L970,435", sw=SW)]
    scene = [
        moon(150, 170, 65), star(330, 110, 26), star(520, 200, 20), star(700, 120, 24), star(260, 300, 18),
        palm(110, 960, 0.95), fern(900, 965, 0.9, flip=True),
        ground(960),
        pebble(330, 1040), grass(560, 1050), grass(780, 1040),
    ]
    return page(scene + zz + dino)


def carnotaurus():
    """Carnotaurus proudly showing off its horns (front-facing)."""
    cx = 500
    dino = [
        # tail behind (to the side)
        P("M600,700 Q800,690 900,600 Q920,640 880,680 Q800,760 620,790 Z"),
        # legs
        leg(415, 760, 150, 86), leg(585, 760, 150, 86),
        foot(400, 920, 1.05), foot(600, 920, 1.05),
        # body
        E(cx, 690, 170, 165),
        E(cx, 720, 100, 115, sw=SWD),
        Ln("M450,660 Q460,680 450,700 M550,660 Q540,680 550,700", sw=SWD - 3),
        # tiny arms (very tiny on carnotaurus)
        E(345, 640, 26, 16, rot=-30), E(655, 640, 26, 16, rot=30),
        # head front view
        P("M380,300 Q360,220 410,230 Q420,170 455,220 Z"),   # left horn
        P("M620,300 Q640,220 590,230 Q580,170 545,220 Z"),   # right horn
        E(cx, 400, 175, 150),
        E(cx, 470, 120, 70),                                  # muzzle
        Dot(465, 450, 8), Dot(535, 450, 8),
        Ln("M430,495 Q500,545 570,495", sw=SWD),
        P("M470,512 L480,530 L490,516 Z", sw=SWD - 4), P("M510,516 L520,530 L530,512 Z", sw=SWD - 4),
        eye(435, 370, 1.4), eye(565, 370, 1.4),
        cheek(385, 440, 1.2), cheek(615, 440, 1.2),
        # bumpy skin dots (outlined)
        C(380, 760, 14, sw=SWD - 2), C(620, 760, 14, sw=SWD - 2), C(500, 600, 12, sw=SWD - 2),
    ]
    scene = [
        sun(150, 140, 55), cloud(820, 130, 0.9), star(820, 330, 28), star(170, 360, 22),
        volcano(160, 930, 0.8), fern(870, 935, 1.0, flip=True), fern(90, 935, 0.7),
        ground(930),
        pebble(250, 1010), grass(700, 1020), grass(350, 1040), pebble(820, 1030, 0.7),
    ]
    return page(scene + dino)


def baryonyx():
    """Baryonyx splashing in the river, big thumb claws raised."""
    dino = [
        # tail out of the water (back)
        P("M330,700 Q170,640 100,560 Q90,600 120,640 Q180,720 320,760 Z"),
        # body in water
        E(470, 720, 190, 130, rot=-15),
        E(540, 740, 90, 80, rot=-15, sw=SWD),
        # neck + head with long snout
        P("M540,640 L600,520 L700,550 L640,680 Z"),
        G([P("M-90,40 Q-110,-60 -25,-95 Q60,-110 100,-70 Q240,-62 262,-26 Q268,14 236,24 "
             "Q60,60 -90,40 Z"),
           P("M248,-14 Q270,-20 268,6", sw=SWD - 3),
           Ln("M60,18 Q160,42 250,6", sw=SWD), Dot(246, -30, 7), eye(5, -38, 1.5), cheek(40, 10, 1.2),
           P("M10,-95 Q30,-120 55,-100 Z", sw=SWD)],
          640, 500, 1.05),
        # raised arms with big claws
        G([P("M0,-14 Q60,-30 90,-10 Q80,10 0,14 Z", sw=SWD),
           P("M85,-12 Q120,-40 110,-60 Q100,-30 80,-20 Z", sw=SWD - 1)], 600, 680, 1.2, rot=-40),
        G([P("M0,-14 Q60,-30 90,-10 Q80,10 0,14 Z", sw=SWD),
           P("M85,-12 Q120,-40 110,-60 Q100,-30 80,-20 Z", sw=SWD - 1)], 520, 650, 1.1, rot=-70),
    ]
    water = [
        # water surface covering lower body
        P("M40,780 q55,-24 110,0 q55,24 110,0 q55,-24 110,0 q55,24 110,0 q55,-24 110,0 "
          "q55,24 110,0 q55,-24 110,0 q55,24 110,0 L920,1060 L40,1060 Z"),
        waves(880, 100, 900, amp=14, n=5), waves(990, 120, 880, amp=14, n=5),
    ]
    splash = [
        P("M380,770 Q350,690 395,700 Q400,640 430,690 Q460,630 470,700 Q510,670 500,770 Z", sw=SWD),
        C(330, 640, 14, sw=SWD), C(500, 610, 12, sw=SWD), C(760, 640, 14, sw=SWD), C(800, 720, 10, sw=SWD),
    ]
    scene = [sun(830, 140, 55), cloud(220, 140, 0.9), cloud(520, 90, 0.55),
             palm(860, 780, 0.75, flip=True), fern(130, 785, 0.8)]
    return page(scene + dino + water + splash)


def giganotosaurus():
    """Giganotosaurus playing hide and seek, peeking from behind a big rock."""
    dino = [
        # tail sticking out at the left of the rock
        P("M300,700 Q160,680 70,560 Q60,610 90,650 Q160,740 300,770 Z"),
        # body (mostly hidden)
        E(500, 640, 200, 140, rot=-10),
        # head peeking over the rock top-right
        head(620, 400, 1.6, mouth="smile", eyes="open", teeth=True),
        # hands gripping rock edge
    ]
    rockbig = [P("M170,940 Q150,700 300,640 Q420,590 560,630 Q720,600 790,720 Q850,820 830,940 Z"),
               Ln("M320,760 Q360,740 400,760 M600,820 Q640,800 680,820 M450,880 Q480,865 510,880", sw=SWD)]
    hands = [G([E(0, 0, 32, 22), Ln("M-12,-18 L-12,-6 M4,-20 L4,-8 M20,-16 L20,-4", sw=SWD - 3)], 520, 640, 1.1),
             G([E(0, 0, 32, 22), Ln("M-12,-18 L-12,-6 M4,-20 L4,-8 M20,-16 L20,-4", sw=SWD - 3)], 700, 650, 1.1)]
    scene = [
        sun(160, 140, 55), cloud(800, 130, 0.9), cloud(480, 90, 0.5),
        palm(900, 945, 1.0, flip=True),
        ground(940),
        fern(110, 945, 0.9), fern(860, 1000, 0.7, flip=True),
        pebble(300, 1020), grass(540, 1030), grass(720, 1040),
        butterfly(860, 420, 1.0, rot=10),
    ]
    return page(scene + dino + rockbig + hands)


def dilophosaurus():
    """Dilophosaurus singing a song - twin head crests, no frill."""
    dino = [
        # tail
        P("M330,640 Q180,660 90,600 Q80,640 110,680 Q200,740 340,720 Z"),
        # far leg
        leg(520, 730, 170, 64), foot(530, 915, 0.85),
        # slim body
        E(450, 640, 160, 115, rot=-25),
        E(500, 670, 75, 85, rot=-25, sw=SWD),
        # near leg
        thigh(390, 730, 80, 95, 6), leg(380, 780, 135, 72), foot(395, 920, 0.95),
        # long neck
        P("M500,560 Q530,450 560,380 L660,400 Q600,500 590,600 Z"),
        # head tilted up singing
        G([P(head_path()),
           # twin crests
           P("M-40,-88 Q-30,-190 40,-160 Q20,-120 30,-100 Z", sw=SWD),
           P("M10,-100 Q40,-200 110,-160 Q80,-120 80,-80 Z", sw=SWD),
           E(140, 28, 20, 22, sw=SWD), Dot(160, -22, 7), closed_eye(10, -32, 1.6), cheek(40, 12, 1.2)],
          620, 340, 1.3, rot=-20),
        arm(590, 600, 1.1, rot=10),
    ]
    notes = []
    for nx, ny, s in [(830, 230, 1.0), (900, 380, 0.8), (760, 120, 0.7)]:
        notes.append(G([E(0, 0, 22, 16, rot=-20), Ln("M20,-4 L20,-80 Q40,-70 50,-50", sw=SWD)], nx, ny, s))
    scene = [
        sun(150, 140, 55), cloud(420, 110, 0.7),
        ground(930),
        palm(880, 935, 0.95, flip=True), fern(110, 935, 0.9),
        rock(700, 935, 0.8), pebble(260, 1010), grass(560, 1030), grass(780, 1010),
        flower(220, 980, 0.7, stem=0),
    ]
    return page(scene + notes + dino)


def compsognathus():
    """Tiny Compsognathus chasing a bug (dragonfly-like bug, cute)."""
    dino = [
        # long thin tail
        P("M380,690 Q230,660 120,590 Q110,620 130,640 Q240,720 380,740 Z"),
        # far leg back
        G([R(-24, 0, 46, 130, rx=23), foot(0, 140, 0.65)], 430, 720, 1, rot=30),
        # body
        E(470, 690, 120, 80, rot=-15),
        E(510, 705, 55, 50, rot=-15, sw=SWD),
        # near leg forward
        G([E(0, 20, 48, 62), R(-22, 40, 44, 120, rx=22), foot(10, 170, 0.7)], 470, 720, 1, rot=-30),
        # neck + head
        P("M520,640 L570,560 L640,580 L590,680 Z"),
        head(630, 520, 1.15, mouth="o", eyes="up"),
        arm(570, 700, 1.0, rot=-40),
    ]
    bug = [G([E(0, 0, 18, 40, rot=90), C(-46, 0, 16),
              E(-10, -30, 34, 16, rot=-20, sw=SWD), E(20, -30, 34, 16, rot=20, sw=SWD),
              Ln("M-56,-12 Q-66,-36 -76,-38 M-50,-14 Q-52,-40 -58,-46", sw=SWD - 3),
              Dot(-50, -4, 4)], 820, 330, 1.4, rot=-10)]
    trail = [Ln("M770,360 Q720,380 700,350 Q680,320 640,340", sw=SWD - 2)]
    scene = [
        sun(160, 140, 55), cloud(520, 120, 0.8),
        ground(930),
        fern(880, 935, 1.2, flip=True), fern(120, 935, 1.1), fern(220, 935, 0.8, flip=True),
        mushroom(760, 935, 1.0),
        pebble(340, 1010), grass(560, 1030), grass(760, 1040),
        flower(450, 1000, 0.7, stem=0),
    ]
    return page(scene + trail + bug + dino)


def troodon():
    """Troodon sitting on a hill, looking up at the stars."""
    dino = [
        # tail curled around
        P("M330,800 Q160,820 150,900 Q200,950 360,930 Q300,900 300,870 Q320,850 380,850 Z"),
        # body sitting upright
        E(450, 760, 130, 150, rot=10),
        E(480, 790, 70, 100, rot=10, sw=SWD),
        # feathery chest tuft
        Ln("M500,640 Q520,665 505,690 M520,660 Q540,685 525,710", sw=SWD - 2),
        # big thigh + foot
        E(420, 860, 100, 75), foot(500, 925, 1.0),
        # neck + head tilted up
        P("M450,640 Q470,540 500,480 L590,500 Q550,600 540,680 Z"),
        G([P(head_path()), Ln("M55,22 Q115,48 170,14", sw=SWD), Dot(160, -22, 7),
           f'<ellipse cx="22" cy="-40" rx="22" ry="27" fill="#000"/>'
           f'<circle cx="28" cy="-52" r="8" fill="#fff"/><circle cx="12" cy="-28" r="4" fill="#fff"/>',
           cheek(40, 12, 1.2),
           P("M-70,-60 Q-90,-110 -40,-90 Q-40,-130 0,-100 Z", sw=SWD)],
          560, 440, 1.3, rot=-30),
        arm(540, 740, 1.1, rot=-10),
    ]
    sky = [moon(820, 170, 70), star(170, 130, 34), star(380, 90, 26), star(620, 160, 30),
           star(260, 300, 22), star(760, 360, 24), star(900, 520, 20), star(120, 480, 22)]
    scene = [
        P("M40,940 Q300,860 520,880 Q760,900 960,950 L960,960 L40,960 Z"),  # hill
        fern(850, 945, 1.0, flip=True), fern(120, 950, 0.7),
        grass(640, 1030), grass(330, 1040), pebble(780, 1030),
    ]
    return page(sky + scene + dino)


ITEMS = [
    ("T. Rex Roars Hello", trex, "T. rex had tiny arms but a huge head."),
    ("Velociraptor Runs Fast", velociraptor, "Velociraptor had feathers, like a bird."),
    ("Spinosaurus Goes Fishing", spinosaurus, "Spinosaurus loved to eat fish."),
    ("Allosaurus Takes a Nap", allosaurus, "Allosaurus had little horns over its eyes."),
    ("Carnotaurus Shows Its Horns", carnotaurus, "Carnotaurus means 'meat-eating bull'."),
    ("Baryonyx Splashes in the River", baryonyx, "Baryonyx had a big claw on each thumb."),
    ("Giganotosaurus Plays Hide and Seek", giganotosaurus, "Giganotosaurus was as long as a bus."),
    ("Dilophosaurus Sings a Song", dilophosaurus, "Dilophosaurus had two crests on its head."),
    ("Compsognathus Chases a Bug", compsognathus, "Compsognathus was about the size of a chicken."),
    ("Troodon Looks at the Stars", troodon, "Troodon had very big eyes."),
]

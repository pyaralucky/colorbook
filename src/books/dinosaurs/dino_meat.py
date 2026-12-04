"""Meat-eaters (10) - cute and friendly theropods.

Bodies are drawn as one smooth outline (neck + torso + tail) with a separate
big round head on top, chubby tube legs and tiny arms, so every dinosaur
reads as a friendly chibi character.
"""
from lib import *

# ================================================================ helpers


def tube(d, w):
    """Outlined tube along a path (rounded ends) - used for limbs, necks, tails."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def body(nx=150, ny=-200, nw=75, tx=-400, ty=80, curl=-40):
    """Neck+torso+tail outline, facing right, torso centred near (0, 0).
    (nx, ny) = top of neck (hidden under the head); (tx, ty) = tail tip."""
    d = (f"M{nx-nw},{ny} Q{nx-nw-10},{ny+80} 20,-150 "
         f"Q-120,-185 -210,-70 "
         f"Q{(tx-210)/2},{(ty-70)/2 + curl} {tx},{ty} "
         f"Q{(tx-200)/2+20},{ty+40} -190,90 "
         f"Q-80,200 70,165 "
         f"Q200,120 {nx+nw+10},{ny+130} "
         f"Q{nx+nw+15},{ny+60} {nx+nw},{ny} Z")
    return P(d)


def belly(x=80, y=60, rx=85, ry=90, rot=0):
    return E(x, y, rx, ry, rot=rot, sw=SWD)


def head_path(snout=0, open_mouth=False):
    f = snout
    if open_mouth:
        return (f"M-95,20 Q-115,-85 -5,-105 Q95,-115 {125+f*0.6},-55 Q{182+f},-45 {184+f},-8 "
                f"L75,14 L{176+f},40 Q{172+f},72 {115+f*0.6},74 Q20,86 -60,66 Q-100,50 -95,20 Z")
    return (f"M-95,20 Q-115,-85 -5,-105 Q95,-115 {125+f*0.6},-55 Q{182+f},-45 {184+f},0 "
            f"Q{184+f},52 {115+f*0.6},64 Q20,82 -60,64 Q-100,50 -95,20 Z")


def head(x, y, s=1.0, rot=0, mouth="smile", eyes="open", snout=0, teeth=False, extra=(), flip=False, hy=1.0):
    """hy < 1 gives a slimmer, flatter skull; hy > 1 a deep, boxy jaw."""
    f = snout
    parts = list(extra) + [f'<g transform="scale(1 {hy})">', P(head_path(snout, mouth == "open"))]
    if mouth == "open":
        parts.append(Ln(f"M95,52 Q{125+f*0.5},40 {155+f},52", sw=SWD - 2))   # tongue
    elif mouth == "smile":
        parts.append(Ln(f"M55,24 Q{115+f*0.6},54 {174+f},14", sw=SWD))
        if teeth:
            parts.append(P(f"M{100+f*0.5},38 L{108+f*0.5},52 L{116+f*0.5},40 Z", sw=SWD - 4))
            parts.append(P(f"M{135+f*0.7},36 L{142+f*0.7},49 L{150+f*0.7},33 Z", sw=SWD - 4))
    elif mouth == "o":
        parts.append(E(140 + f, 34, 17, 19, sw=SWD))
    parts.append("</g>")
    parts.append(Dot(162 + f, -22 * hy, 7))
    if eyes == "open":
        parts.append(eye(5, -35 * hy, 1.5))
    elif eyes == "closed":
        parts.append(closed_eye(5, -32 * hy, 1.6))
    elif eyes == "sleep":
        parts.append(sleepy_eye(5, -30 * hy, 1.6))
    elif eyes == "up":
        parts.append('<ellipse cx="14" cy="-46" rx="20" ry="26" fill="#000"/>'
                     '<circle cx="20" cy="-57" r="7" fill="#fff"/><circle cx="7" cy="-33" r="3.5" fill="#fff"/>')
    parts.append(cheek(40, 16 * hy, 1.2))
    return G(parts, x, y, s, rot=rot, flip=flip)


def foot(x, y, s=1.0):
    return (E(x, y, 62*s, 26*s) +
            Ln(f"M{x-10*s},{y+20*s} L{x-10*s},{y+6*s} M{x+24*s},{y+20*s} L{x+24*s},{y+6*s} "
               f"M{x+50*s},{y+16*s} L{x+48*s},{y+4*s}", sw=SWD - 2))


def arm(d, w=28):
    return tube(d, w)


def claws(x, y, rot=0, s=1.0):
    return G(Ln("M0,0 L14,-10 M2,8 L18,8", sw=SWD - 2), x, y, s, rot=rot)


def volcano(x, y, s=1.0):
    return (P(f"M{x - 170*s},{y} L{x - 55*s},{y - 190*s} Q{x},{y - 205*s} {x + 55*s},{y - 190*s} "
              f"L{x + 170*s},{y} Z") +
            Ln(f"M{x - 55*s},{y - 190*s} Q{x - 20*s},{y - 150*s} {x - 30*s},{y - 110*s} "
               f"M{x + 55*s},{y - 190*s} Q{x + 30*s},{y - 140*s} {x + 45*s},{y - 100*s}", sw=SWD) +
            G(cloud(0, 0, 1), x + 10*s, y - 270*s, 0.55*s))


def palm(x, y, s=1.0, flip=False):
    """Palm tree with broad leaves; (x, y) = base of trunk."""
    parts = [P("M-24,0 Q-14,-150 18,-290 L52,-286 Q26,-150 24,0 Z"),
             Ln("M-16,-70 L20,-72 M-8,-150 L30,-148 M6,-225 L40,-222", sw=SWD - 2)]
    for rot in (-160, -115, -65, -20):
        parts.append(G([P("M0,0 Q70,-55 175,-20 Q150,-5 120,8 Q60,22 0,0 Z", sw=SWD),
                        Ln("M10,0 Q80,-20 160,-16", sw=SWD - 3)], 36, -290, 1, rot=rot + 90 - 90))
    parts.append(C(36, -288, 18, sw=SWD))
    return G(parts, x, y, s, flip=flip)


def fern(x, y, s=1.0, flip=False):
    """Simple fern: a curved stem with a few big leaflets; (x, y) = base."""
    parts = [Ln("M0,0 Q8,-90 50,-170", sw=SWD)]
    for i, (px, py, sz) in enumerate([(4, -40, 1.0), (14, -90, 0.85), (32, -135, 0.65)]):
        parts.append(G(P("M0,0 Q30,-34 74,-14 Q32,12 0,0 Z", sw=SWD - 1), px, py, sz, rot=-20))
        parts.append(G(P("M0,0 Q-30,-34 -74,-14 Q-32,12 0,0 Z", sw=SWD - 1), px, py, sz, rot=20))
    parts.append(G(P("M0,0 Q20,-30 0,-60 Q-20,-30 0,0 Z", sw=SWD - 1), 50, -168, 0.8, rot=30))
    return G(parts, x, y, s, flip=flip)


def pebble(x, y, s=1.0):
    return E(x, y, 26*s, 14*s, sw=SWD)


def note(x, y, s=1.0):
    """Outlined music note (no solid fill)."""
    return G([E(0, 0, 22, 16, rot=-20), Ln("M20,-4 L20,-80 Q42,-70 50,-48", sw=SWD)], x, y, s)


# ============================================================== dinosaurs

def trex():
    """T. rex roaring a friendly hello, waving a tiny arm."""
    dino = [
        tube("M70,100 L80,250", 64), foot(100, 268, 0.9),
        body(tx=-420, ty=40, curl=-60),
        belly(),
        # back bumps
        Ln("M-40,-170 Q-25,-200 0,-178 Q20,-205 45,-180", sw=SWD),
        E(-60, 80, 105, 120, rot=8), tube("M-60,150 L-55,255", 82), foot(-30, 275, 1.1),
        # tiny arms: one waving
        arm("M150,20 Q195,30 210,5"), claws(208, 2, -20),
        arm("M175,-40 Q215,-70 228,-110"), claws(226, -112, -80),
        head(175, -250, 1.42, mouth="open", hy=1.12),
    ]
    scene = [
        sun(850, 140, 55), cloud(560, 110, 0.8), cloud(200, 150, 0.8),
        fern(880, 935, 1.1, flip=True), fern(90, 935, 0.95),
        ground(930),
        pebble(260, 1010), pebble(640, 1040, 0.8), grass(470, 1030), grass(800, 1015),
    ]
    roar = [Ln("M895,345 L940,320 M902,400 L952,400 M895,455 L940,480", sw=SW)]
    return page(scene + roar + [G(dino, 420, 640, 1.05)])


def velociraptor():
    """Feathered velociraptor running fast."""
    feathers_head = P("M-60,-95 Q-80,-140 -40,-125 Q-40,-165 -5,-135 Q15,-170 30,-120 Z", sw=SWD)
    dino = [
        # far leg pushing back
        tube("M40,110 L-40,230", 56), foot(-60, 250, 0.8),
        # tail feathers
        P("M-320,0 Q-420,-70 -480,-46 Q-445,-12 -490,12 Q-445,32 -478,66 Q-410,76 -320,44 Z", sw=SWD),
        Ln("M-420,-34 L-370,0 M-440,12 L-370,16 M-420,52 L-370,32", sw=SWD - 3),
        body(nx=170, ny=-170, nw=62, tx=-380, ty=20, curl=-20),
        belly(80, 50, 70, 75),
        # feather marks
        Ln("M-120,-90 Q-105,-70 -90,-92 M-60,-110 Q-45,-90 -30,-112", sw=SWD - 2),
        # near leg forward
        E(-20, 70, 80, 95, rot=-20), tube("M10,130 L100,220", 64), foot(130, 245, 0.9),
        # feathered arm
        P("M130,20 Q150,80 185,78 Q205,62 222,40 Q200,30 180,22 Z", sw=SWD),
        arm("M140,15 Q190,30 222,15"), claws(220, 12, -20),
        head(200, -215, 1.25, snout=45, teeth=True, extra=[feathers_head], hy=0.8),
    ]
    scene = [
        sun(160, 150, 55), cloud(800, 130, 0.9), cloud(470, 90, 0.55),
        Ln("M60,560 L200,560 M40,630 L170,630 M80,700 L220,700", sw=SW),
        ground(930),
        fern(890, 935, 1.1, flip=True), fern(800, 935, 0.8),
        rock(170, 935, 1.0),
        pebble(400, 1010), grass(600, 1030), grass(250, 1040), pebble(780, 1040, 0.7),
    ]
    return page(scene + [G(dino, 560, 650, 1.0)])


def spinosaurus():
    """Spinosaurus sitting on the riverbank, fishing with a rod."""
    sail = [P("M-200,-80 Q-230,-260 -140,-290 Q-100,-350 -40,-300 Q20,-340 60,-280 Q120,-270 110,-140 Z"),
            Ln("M-150,-120 L-150,-270 M-90,-130 L-80,-300 M-20,-140 L-10,-300 M50,-140 L60,-260", sw=SWD - 1)]
    dino = sail + [
        body(nx=150, ny=-210, tx=-430, ty=150, curl=0),
        belly(),
        # sitting legs: big thigh, foot forward
        E(-40, 110, 120, 85), foot(80, 185, 1.15),
        head(175, -255, 1.25, snout=55, hy=0.85),
        arm("M150,30 Q200,40 230,10"), claws(228, 6, -20),
    ]
    rod = [Ln("M720,640 L900,330", sw=SW), Ln("M900,330 Q925,560 900,820", sw=4)]
    fish = [G([E(0, 0, 50, 26), P("M45,0 L80,-22 L80,22 Z", sw=SWD), Dot(-28, -5, 5)],
              900, 880, 1, flip=True),
            bubble(840, 790, 12), bubble(930, 940, 14)]
    scene = [
        sun(170, 140, 55), cloud(560, 110, 0.8),
        Ln("M40,770 Q300,745 600,755 Q700,760 730,820 Q750,900 740,1060", sw=SW),  # riverbank
        waves(760, 770, 960, amp=12, n=2), waves(930, 770, 960, amp=12, n=2), waves(1040, 770, 960, amp=12, n=2),
        palm(120, 770, 0.8), fern(300, 1010, 0.8), rock(560, 1030, 0.8), pebble(170, 1020),
        grass(420, 900), grass(620, 960), flower(220, 900, 0.7, stem=0),
    ]
    return page(scene + fish + [G(dino, 480, 615, 1.0)] + rod)


def allosaurus():
    """Allosaurus curled up taking a nap."""
    horns = [P("M-30,-98 Q-12,-140 22,-104 Z", sw=SWD), P("M22,-106 Q48,-142 74,-98 Z", sw=SWD)]
    dino = [
        # body lying down, neck stretched forward low
        P("M200,-30 Q120,-130 -20,-130 Q-180,-130 -250,-30 Q-330,10 -440,20 "
          "Q-330,70 -230,80 Q-80,110 120,90 Q190,70 230,40 Z"),
        Ln("M-120,-130 Q-105,-160 -80,-138 Q-60,-168 -30,-140 Q-10,-170 20,-138", sw=SWD),
        E(20, 40, 110, 50, sw=SWD),
        # folded leg + foot
        E(-120, 30, 100, 75), foot(-30, 92, 1.0),
        arm("M120,50 Q160,70 190,60"),
        head(300, 10, 1.4, eyes="sleep", extra=horns, snout=15, hy=1.0),
    ]
    zz = [Ln("M820,470 L860,470 L820,510 L860,510", sw=SW),
          Ln("M870,380 L920,380 L870,430 L920,430", sw=SW),
          Ln("M920,280 L970,280 L920,335 L970,335", sw=SW)]
    scene = [
        moon(150, 170, 65), star(330, 110, 26), star(520, 200, 20), star(700, 130, 24), star(250, 320, 18),
        palm(110, 960, 0.95), fern(900, 965, 0.9, flip=True),
        ground(960),
        pebble(330, 1040), grass(560, 1050), grass(780, 1040),
    ]
    return page(scene + zz + [G(dino, 470, 860, 1.05)])


def carnotaurus():
    """Carnotaurus proudly showing off its horns (front view)."""
    cx = 500
    dino = [
        P("M600,700 Q790,690 870,600 Q890,640 855,680 Q790,760 620,790 Z"),
        tube("M430,760 L425,880", 86), tube("M570,760 L575,880", 86),
        foot(400, 925, 1.05), foot(600, 925, 1.05),
        E(cx, 690, 175, 165),
        E(cx, 720, 100, 115, sw=SWD),
        arm("M345,640 L318,610", 26), arm("M655,640 L682,610", 26),
        P("M380,300 Q350,215 405,228 Q420,165 455,220 Z"),
        P("M620,300 Q650,215 595,228 Q580,165 545,220 Z"),
        E(cx, 400, 178, 150),
        E(cx, 472, 122, 72),
        Dot(465, 450, 8), Dot(535, 450, 8),
        Ln("M432,498 Q500,548 568,498", sw=SWD),
        P("M470,514 L480,532 L490,518 Z", sw=SWD - 4), P("M510,518 L520,532 L530,514 Z", sw=SWD - 4),
        eye(435, 370, 1.45), eye(565, 370, 1.45),
        cheek(385, 440, 1.2), cheek(615, 440, 1.2),
        C(390, 770, 14, sw=SWD - 2), C(610, 770, 14, sw=SWD - 2), C(500, 590, 12, sw=SWD - 2),
    ]
    dino = [G(dino, -75, -100, 1.15)]
    scene = [
        sun(150, 120, 55), cloud(830, 120, 0.9), star(850, 330, 28), star(140, 360, 22),
        volcano(150, 962, 0.75), fern(890, 962, 0.9, flip=True),
        ground(962),
        pebble(250, 1040), grass(700, 1045), grass(350, 1055), pebble(820, 1050, 0.7),
    ]
    return page(scene + dino)


def baryonyx():
    """Baryonyx splashing in the river with its big thumb claws."""
    claw_arm = lambda: [arm("M0,0 Q50,-20 80,-60", 30),
                        P("M74,-66 Q110,-100 96,-122 Q90,-92 66,-80 Z", sw=SWD - 1)]
    dino = [
        body(nx=150, ny=-200, tx=-420, ty=-60, curl=-40),
        belly(),
        G(claw_arm(), 150, 20, 1.1), G(claw_arm(), 100, -20, 1.0, rot=-20),
        head(175, -250, 1.35, snout=80, mouth="open",
             extra=[P("M-10,-100 Q20,-135 50,-104 Z", sw=SWD)]),
    ]
    def reed(x, y, h=150, s=1.0):
        return G([Ln(f"M0,0 Q6,{-h/2} 0,{-h}", sw=SWD), E(2, -h - 22, 12, 30, sw=SWD),
                  P(f"M0,{-h*0.3} Q34,{-h*0.6} 40,{-h*0.75} Q20,{-h*0.5} 0,{-h*0.4} Z", sw=SWD - 2)], x, y, s)
    water = [
        # white water body hides the dinosaur's lower half (no outline)
        '<path d="M30,805 q55,-22 110,0 q55,22 110,0 q55,-22 110,0 q55,22 110,0 q55,-22 110,0 '
        'q55,22 110,0 q55,-22 110,0 q55,22 110,0 q55,-22 110,0 L970,1090 L30,1090 Z" fill="#fff"/>',
        # water surface
        Ln("M60,805 q55,-22 110,0 q55,22 110,0 q55,-22 110,0 q55,22 110,0 q55,-22 110,0 "
           "q55,22 110,0 q55,-22 110,0 q55,22 110,0", sw=SW),
        waves(895, 140, 520, amp=12, n=3), waves(905, 600, 880, amp=12, n=2),
        waves(975, 230, 760, amp=12, n=4),
        # near bank (curved, open at the sides)
        Ln("M40,1060 Q260,1010 480,1030 Q720,1050 960,1005", sw=SW),
        rock(150, 1045, 0.8), rock(820, 1030, 0.6), pebble(470, 1060, 0.9),
        reed(90, 800, 160), reed(130, 805, 120), reed(900, 800, 150), reed(860, 805, 110),
    ]
    splash = [
        P("M330,800 Q300,720 345,728 Q350,668 382,716 Q410,656 422,724 Q462,694 452,800 Z", sw=SWD),
        P("M640,800 Q620,740 652,746 Q660,700 684,738 Q712,706 716,800 Z", sw=SWD),
        bubble(300, 650, 14), bubble(760, 620, 14), bubble(820, 700, 10), bubble(240, 730, 10),
    ]
    scene = [sun(830, 140, 55), cloud(220, 140, 0.9), cloud(520, 90, 0.55),
             Ln("M40,770 Q200,740 330,760 M660,760 Q800,735 960,765", sw=SW),   # far bank
             fern(200, 770, 0.8), fern(820, 770, 0.8, flip=True)]
    return page(scene + [G(dino, 470, 720, 1.0)] + water + splash)


def giganotosaurus():
    """Giganotosaurus playing hide and seek behind a big rock."""
    dino = [
        body(nx=150, ny=-200, tx=-470, ty=-20, curl=-60),
        head(175, -250, 1.65, teeth=True, hy=1.15),
    ]
    rockbig = [P("M170,960 Q150,720 300,660 Q420,610 560,650 Q720,620 790,740 Q850,840 830,960 Z"),
               Ln("M320,780 Q360,760 400,780 M600,840 Q640,820 680,840 M450,900 Q480,885 510,900", sw=SWD)]
    hand = lambda x, y: G([E(0, 0, 34, 24), Ln("M-14,-20 L-14,-8 M4,-22 L4,-10 M22,-18 L22,-6", sw=SWD - 3)], x, y)
    scene = [
        sun(160, 140, 55), cloud(830, 130, 0.9), cloud(480, 90, 0.5),
        palm(900, 960, 1.0, flip=True),
        ground(960),
        fern(110, 960, 0.9),
        pebble(300, 1040), grass(540, 1045), grass(720, 1050),
        butterfly(850, 440, 1.0, rot=10),
    ]
    return page(scene + [G(dino, 560, 720, 1.0)] + rockbig + [hand(560, 662), hand(720, 680)])


def dilophosaurus():
    """Dilophosaurus singing a song - twin head crests, no frill."""
    crests = [P("M-50,-90 Q-40,-200 30,-170 Q15,-130 25,-100 Z", sw=SWD),
              P("M5,-102 Q35,-210 105,-168 Q78,-130 80,-84 Z", sw=SWD)]
    dino = [
        tube("M70,100 L80,250", 60), foot(100, 268, 0.85),
        body(nx=190, ny=-300, nw=62, tx=-420, ty=60, curl=-40),
        belly(80, 50, 75, 85),
        E(-60, 80, 100, 115, rot=8), tube("M-60,150 L-55,255", 76), foot(-30, 275, 1.05),
        arm("M150,20 Q195,30 210,5"), claws(208, 2, -20),
        head(210, -345, 1.35, rot=-20, mouth="o", eyes="closed", extra=crests),
    ]
    notes = [note(820, 240, 1.0), note(900, 400, 0.8), note(760, 120, 0.7)]
    scene = [
        sun(150, 140, 55), cloud(420, 110, 0.7),
        ground(930),
        palm(890, 935, 0.95, flip=True), fern(110, 935, 0.9),
        rock(720, 935, 0.8), pebble(260, 1010), grass(560, 1030), grass(800, 1010),
        flower(210, 985, 0.7, stem=0),
    ]
    return page(scene + notes + [G(dino, 470, 660, 1.0)])


def compsognathus():
    """Tiny Compsognathus mid-leap (facing left) after a bug, among towering ferns."""
    dino = [
        # far leg tucked up under the body
        tube("M40,110 Q100,160 60,205", 44), foot(70, 220, 0.6),
        body(nx=165, ny=-200, nw=52, tx=-430, ty=-110, curl=-10),
        belly(80, 50, 64, 70),
        # near leg stretched back (pushing off)
        E(-20, 70, 72, 86, rot=-20), tube("M-10,130 L-120,215", 50), foot(-140, 232, 0.65),
        arm("M150,10 Q195,-25 215,-70", 24), claws(213, -72, -70),
        head(190, -240, 1.25, rot=-25, mouth="o", eyes="up", snout=25, hy=0.82),
    ]
    bug = [G([E(0, 0, 20, 42, rot=90), C(-48, 0, 17),
              E(-10, -32, 36, 17, rot=-20, sw=SWD), E(22, -32, 36, 17, rot=20, sw=SWD),
              Ln("M-58,-12 Q-68,-36 -78,-38 M-50,-14 Q-52,-40 -58,-46", sw=SWD - 3),
              Dot(-52, -4, 4)], 150, 140, 1.3, rot=10, flip=True)]
    trail = [Ln("M215,180 Q250,230 280,200 Q310,170 330,215", sw=SWD - 2)]
    leap = [Ln("M760,925 Q740,870 690,850", sw=SWD - 1), Ln("M810,925 Q795,880 755,862", sw=SWD - 1)]
    scene = [
        sun(830, 130, 55), cloud(560, 100, 0.7),
        fern(90, 935, 2.4), fern(930, 935, 2.2, flip=True),
        tulip(300, 845, 1.3), flower(250, 650, 1.3, stem=220),
        ground(935),
        E(560, 960, 110, 16, fill="none", sw=SWD - 2),   # little shadow on the ground
        pebble(380, 1020), grass(620, 1040), grass(250, 1040), flower(470, 1010, 0.7, stem=0),
    ]
    return page(scene + trail + bug + leap + [G(dino, 560, 600, 0.95, flip=True)])


def troodon():
    """Troodon sitting on a hill, gazing up at the stars."""
    tuft = P("M-80,-60 Q-110,-110 -55,-92 Q-55,-135 -10,-104 Z", sw=SWD)
    dino = [
        body(nx=170, ny=-290, nw=62, tx=-380, ty=170, curl=10),
        belly(80, 50, 75, 90),
        Ln("M110,-40 Q130,-15 112,10 M135,-20 Q155,5 138,30", sw=SWD - 2),
        E(-40, 110, 115, 85), foot(80, 185, 1.1),
        arm("M150,30 Q195,40 220,15"), claws(218, 12, -20),
        head(195, -330, 1.35, rot=-28, eyes="up", extra=[tuft], snout=25, hy=0.85),
    ]
    sky = [moon(150, 170, 70), star(830, 120, 34), star(380, 90, 26), star(620, 170, 30),
           star(250, 310, 22), star(760, 360, 24), star(910, 520, 20), star(110, 470, 22)]
    scene = [
        P("M40,950 Q300,870 520,890 Q760,910 960,955 L960,960 L40,960 Z"),
        fern(860, 950, 1.0, flip=True), fern(120, 955, 0.7),
        grass(640, 1035), grass(330, 1040), pebble(780, 1030),
    ]
    return page(sky + scene + [G(dino, 460, 720, 1.0)])


ITEMS = [
    ("T. Rex Roars Hello", trex, "T. rex had tiny arms but a huge head."),
    ("Velociraptor Runs Fast", velociraptor, "Velociraptor had feathers, like a bird."),
    ("Spinosaurus Goes Fishing", spinosaurus, "Spinosaurus loved to eat fish."),
    ("Allosaurus Takes a Nap", allosaurus, "Allosaurus had little horns over its eyes."),
    ("Carnotaurus Shows Its Horns", carnotaurus, "Carnotaurus means 'meat-eating bull'."),
    ("Baryonyx Splashes in the River", baryonyx, "Baryonyx had a big claw on each thumb."),
    ("Giganotosaurus Plays Hide and Seek", giganotosaurus, "Giganotosaurus was as long as a bus."),
    ("Dilophosaurus Sings a Song", dilophosaurus, "Dilophosaurus had two crests on its head."),
    ("Compsognathus Chases a Bug", compsognathus, "Compsognathus was about the size of a turkey."),
    ("Troodon Looks at the Stars", troodon, "Troodon had very big eyes."),
]

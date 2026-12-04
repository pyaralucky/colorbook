"""Full-colour cartoon dinosaurs for the cover (original artwork).

Same outline style as the interior. Each character is drawn around (0, 0)
at roughly 400-600 units tall.
"""
import math
from lib import C, E, R, P, Ln, Dot, G, eye, smile, SW, SWD, cloud
from cover_art import blush, YELLOW, ORANGE, DKORANGE, PINK, LTPINK, GREEN, DKGREEN, BLUE, PURPLE, \
    TAN, WHITE, RED, BROWN, SKY

LIME = "#A7D948"
TEAL = "#3CC5B4"
LILAC = "#C7A6F2"
LAVA = "#FF6B35"
ROCK = "#9C7A5B"
DKROCK = "#7A5C44"


def _teeth(x0, y0, x1, n, h=12):
    """Row of small rounded triangle teeth hanging down from a line."""
    out = []
    w = (x1 - x0) / n
    for i in range(n):
        a = x0 + i * w
        out.append(P(f"M{a + w*0.15:.1f},{y0} L{a + w*0.5:.1f},{y0 + h} L{a + w*0.85:.1f},{y0} Z",
                     fill=WHITE, sw=SWD - 3))
    return "".join(out)


def trex():
    """Happy T. rex, three-quarter view facing right."""
    return "".join([
        # tail
        P("M-60,40 Q-220,40 -300,150 Q-200,120 -70,150 Z", fill=GREEN),
        # back leg
        E(-40, 175, 70, 90, fill=GREEN), E(-30, 255, 70, 24, fill=GREEN),
        # body
        E(20, 70, 125, 150, fill=GREEN),
        E(50, 100, 72, 110, fill=YELLOW, sw=SWD),
        Ln("M10,40 Q50,50 92,40 M5,90 Q50,100 98,90 M12,140 Q50,150 92,140", sw=SWD - 3),
        # spots on back
        C(-60, 20, 16, fill=DKGREEN, sw=SWD - 2), C(-75, 75, 12, fill=DKGREEN, sw=SWD - 2),
        # front leg
        E(80, 195, 60, 80, fill=GREEN), E(100, 262, 66, 22, fill=GREEN),
        # tiny arms
        E(120, 40, 34, 16, rot=30, fill=GREEN, sw=SWD), E(98, 62, 30, 14, rot=40, fill=GREEN, sw=SWD),
        # head spikes (behind head)
        P("M-46,-150 L-86,-170 L-40,-120 Z", fill=ORANGE, sw=SWD),
        P("M-30,-205 L-66,-236 L-14,-196 Z", fill=ORANGE, sw=SWD),
        P("M10,-240 L-6,-282 L40,-246 Z", fill=ORANGE, sw=SWD),
        # head
        P("M-40,-140 Q-40,-250 80,-250 Q210,-250 230,-150 Q240,-90 190,-70 "
          "L60,-70 Q-40,-60 -40,-140 Z", fill=GREEN),
        # open smiling mouth
        P("M60,-100 Q140,-96 216,-110 Q200,-40 120,-40 Q70,-44 60,-100 Z", fill=RED, sw=SWD),
        _teeth(80, -103, 200, 6, 12),
        E(130, -58, 40, 14, fill=PINK, sw=0),
        # nostril, eye, cheek
        Dot(205, -190, 7), eye(70, -175, 1.25), blush(20, -120),
        # head spikes
    ])


def triceratops():
    """Triceratops facing left."""
    return "".join([
        # tail
        P("M150,40 Q260,50 300,110 Q220,100 150,100 Z", fill=ORANGE),
        # back legs (far)
        R(90, 110, 52, 90, rx=24, fill=DKORANGE), R(-90, 110, 52, 90, rx=24, fill=DKORANGE),
        # body
        E(40, 60, 175, 110, fill=ORANGE),
        C(90, 20, 18, fill=YELLOW, sw=SWD - 2), C(140, 60, 13, fill=YELLOW, sw=SWD - 2), C(40, 0, 14, fill=YELLOW, sw=SWD - 2),
        # front legs
        R(120, 120, 58, 100, rx=26, fill=ORANGE), R(-50, 120, 58, 100, rx=26, fill=ORANGE),
        Ln("M128,205 L170,205 M-42,205 L0,205", sw=SWD - 2),
        # frill
        "".join(C(-150 + math.cos(a) * 125, -40 + math.sin(a) * 125, 26, fill=YELLOW)
                for a in [math.radians(d) for d in range(-170, 60, 28)]),
        C(-150, -40, 125, fill=YELLOW),
        C(-150, -40, 85, fill=LTPINK, sw=SWD),
        # head
        P("M-120,-60 Q-90,40 -180,60 Q-280,70 -300,10 Q-310,-40 -250,-60 Z", fill=ORANGE),
        # horns
        P("M-205,-80 Q-240,-170 -258,-200 Q-200,-160 -175,-82 Z", fill=TAN),
        P("M-130,-82 Q-150,-170 -150,-210 Q-110,-160 -102,-80 Z", fill=TAN),
        P("M-290,-20 Q-320,-60 -322,-80 Q-290,-60 -268,-30 Z", fill=TAN, sw=SWD),
        eye(-185, -20, 1.1), Dot(-290, 10, 6), smile(-235, 30, 30, 16), blush(-150, 15),
    ])


def stego():
    """Stegosaurus facing left with back plates."""
    plates = [(-90, -70, 0.8), (-30, -110, 1.0), (40, -120, 1.1), (110, -100, 1.0), (170, -60, 0.8)]
    out = []
    for x, y, s in plates:
        out.append(P(f"M{x - 34*s},{y + 60*s} L{x - 30*s},{y} L{x},{y - 40*s} L{x + 30*s},{y} L{x + 34*s},{y + 60*s} Z",
                     fill=ORANGE))
    return "".join(out + [
        # tail with spikes
        P("M190,30 Q300,10 340,-40 Q320,40 200,90 Z", fill=PURPLE),
        P("M300,-10 L330,-70 L315,-5 Z", fill=TAN, sw=SWD), P("M325,-30 L375,-70 L335,-10 Z", fill=TAN, sw=SWD),
        R(110, 80, 52, 110, rx=24, fill=PURPLE), R(-80, 80, 52, 110, rx=24, fill=PURPLE),
        P("M-120,20 Q-210,-20 -250,-20 Q-320,-15 -320,40 Q-315,90 -250,85 Q-200,80 -120,100 Z", fill=PURPLE),
        P("M-170,40 Q-150,-80 40,-80 Q220,-80 230,60 Q220,110 40,110 Q-150,110 -170,40 Z", fill=PURPLE),
        E(30, 80, 130, 30, fill=LILAC, sw=SWD),
        R(150, 90, 56, 110, rx=24, fill=PURPLE), R(-40, 90, 56, 110, rx=24, fill=PURPLE),
        # head
        eye(-265, 20, 1.0), smile(-290, 58, 22, 12), Dot(-310, 30, 5), blush(-235, 55, 0.8),
    ])


def brachio():
    """Brachiosaurus: tall neck. Origin near the body; head reaches about y=-560."""
    return "".join([
        P("M150,80 Q280,90 330,170 Q240,150 150,140 Z", fill=BLUE),
        R(80, 120, 60, 130, rx=26, fill=TEAL), R(-110, 120, 60, 130, rx=26, fill=TEAL),
        P("M-120,80 Q-150,-250 -110,-480 L-40,-470 Q-60,-250 -10,60 Z", fill=BLUE),
        E(20, 80, 180, 115, fill=BLUE),
        C(60, 40, 20, fill=SKY, sw=SWD - 2), C(110, 90, 15, fill=SKY, sw=SWD - 2), C(0, 20, 14, fill=SKY, sw=SWD - 2),
        R(110, 130, 64, 130, rx=28, fill=BLUE), R(-70, 130, 64, 130, rx=28, fill=BLUE),
        Ln("M-100,-80 Q-80,-84 -60,-80 M-108,-180 Q-88,-184 -66,-180 M-110,-280 Q-90,-284 -70,-280", sw=SWD - 3),
        # head
        P("M-160,-480 Q-160,-570 -70,-575 Q20,-575 25,-510 Q25,-450 -60,-450 Q-150,-448 -160,-480 Z", fill=BLUE),
        P("M-90,-560 Q-70,-610 -30,-590 Q-30,-560 -50,-548 Z", fill=BLUE, sw=SWD),
        eye(-60, -515, 1.0), smile(-10, -478, 22, 12), blush(-110, -478, 0.8), Dot(10, -535, 5),
    ])


def pteranodon():
    """Pteranodon gliding, wings spread."""
    return "".join([
        P("M-30,0 Q-160,-90 -330,-40 Q-250,-10 -210,40 Q-120,10 -30,40 Z", fill=PINK),
        P("M30,0 Q160,-90 330,-40 Q250,-10 210,40 Q120,10 30,40 Z", fill=PINK),
        Ln("M-80,10 Q-150,-30 -250,-30 M80,10 Q150,-30 250,-30", sw=SWD - 3),
        E(0, 30, 55, 70, fill=RED),
        E(0, 45, 30, 42, fill=LTPINK, sw=SWD),
        # head with crest and long beak
        P("M-10,-60 Q-30,-150 40,-140 Q90,-130 80,-80 Z", fill=RED),
        P("M30,-110 L140,-150 L90,-100 Z", fill=RED, sw=SWD),
        C(10, -60, 52, fill=RED),
        P("M40,-60 L190,-40 L45,-30 Z", fill=YELLOW),
        eye(5, -70, 1.0), blush(-25, -40, 0.7),
        Ln("M-20,95 L-25,120 M20,95 L25,120", sw=SWD),
    ])


def egg_baby():
    """Baby dinosaur hatching out of a spotted egg."""
    return G([
        # baby head + arms
        E(0, -60, 95, 85, fill=LIME),
        P("M-30,-140 L-15,-175 L0,-142 Z", fill=ORANGE, sw=SWD), P("M5,-145 L25,-178 L38,-140 Z", fill=ORANGE, sw=SWD),
        eye(-32, -70, 1.05), eye(34, -70, 1.05), blush(-60, -30, 0.8), blush(60, -30, 0.8),
        smile(0, -22, 26, 16),
        E(-95, 0, 28, 18, rot=-30, fill=LIME, sw=SWD), E(95, 0, 28, 18, rot=30, fill=LIME, sw=SWD),
    ], 0, -35) + "".join([
        # egg bottom
        P("M-115,0 L-80,-30 L-45,5 L-10,-30 L25,5 L60,-30 L95,5 L118,-15 "
          "Q140,120 0,150 Q-140,120 -115,0 Z", fill=WHITE),
        C(-50, 70, 16, fill=SKY, sw=SWD - 2), C(40, 95, 20, fill=SKY, sw=SWD - 2), C(70, 40, 12, fill=SKY, sw=SWD - 2),
        # shell cap on head
        G(P("M-60,-130 Q0,-190 60,-130 L35,-118 L15,-138 L-10,-115 L-35,-135 Z", fill=WHITE, sw=SWD), 0, -35),
    ])


def volcano():
    return "".join([
        C(-20, -200, 26, fill=WHITE, sw=SWD), C(15, -228, 32, fill=WHITE, sw=SWD), C(-8, -268, 22, fill=WHITE, sw=SWD),
        P("M-260,120 L-70,-170 L70,-170 L260,120 Z", fill=ROCK),
        P("M-70,-170 Q-40,-140 -30,-100 Q-10,-60 0,-110 Q20,-150 40,-90 Q55,-60 70,-170 Z", fill=LAVA, sw=SWD),
        Ln("M-150,60 L-110,10 M120,40 L150,80 M-40,40 L-20,10", sw=SWD - 3),
    ])


def fern(rot=0, s=1.0, col=DKGREEN):
    out = [Ln("M0,0 Q10,-120 0,-240", sw=SWD)]
    for i in range(6):
        y = -40 - i * 36
        L = 70 - i * 9
        out.append(E(-L / 2 - 4, y, L / 2, 14, rot=-25, fill=col, sw=SWD - 2))
        out.append(E(L / 2 + 4, y, L / 2, 14, rot=25, fill=col, sw=SWD - 2))
    return G(out, 0, 0, s, rot)


def palm(s=1.0):
    trunk = P("M-14,0 Q-30,-150 10,-300 L34,-296 Q0,-150 16,0 Z", fill=BROWN)
    leaves = [G(P("M0,0 Q70,-40 150,10 Q70,-10 0,20 Z", fill=GREEN, sw=SWD), 22, -298, 1, rot=r)
              for r in (-40, 0, 35, 150, 190, 220)]
    return G([trunk] + leaves + [C(16, -290, 18, fill=BROWN, sw=SWD)], 0, 0, s)


def front_scene(fx, Wf, b, cx):
    """Characters + scenery for the lower part of the front cover."""
    from cover import hills  # local import avoids a cycle
    return "".join([
        G(volcano(), fx + 300, b + 760, 0.62),
        G(brachio(), fx + 150, b + 1020, 0.62),
        G(pteranodon(), fx + 470, b + 610, 0.4),
        hills(fx, fx + Wf + 12.5, b + 860, b * 2 + 1100),
        G(palm(0.85), fx + Wf - 100, b + 905),
        G(fern(-20, 0.7), fx + 260, b + 1060), G(fern(15, 0.8, GREEN), fx + Wf - 300, b + 1080),
        G(trex(), cx - 30, b + 850, 0.7),
        G(triceratops(), fx + Wf - 165, b + 975, 0.47),
        G(egg_baby(), fx + 140, b + 985, 0.5),
    ])

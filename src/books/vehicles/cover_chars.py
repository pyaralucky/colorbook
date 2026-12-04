"""Full-colour vehicles for the cover (original artwork, same outline style).

Each vehicle is drawn facing right, centred on x = 0, with the ground at y = 0.
Drivers are the series' cover animals (cover_art) peeking out of the windows.
"""
from lib import C, E, R, P, Ln, Dot, G, SW, SWD
import cover_art as A
from cover_art import YELLOW, ORANGE, DKORANGE, PINK, GREEN, DKGREEN, BLUE, PURPLE, GREY, LTGREY, \
    WHITE, RED, SKY, BROWN

GLASS = "#D6F3FF"
TYRE = "#3D4250"
STEEL = "#8C99A8"
FIRE = "#E63946"
ROAD = "#6B7280"


def tube(d, w, fill):
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" stroke-linecap="round" '
            f'stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def wheel(x, y, r=60):
    return C(x, y, r, fill=TYRE) + C(x, y, r * 0.5, fill=LTGREY, sw=SWD) + C(x, y, r * 0.17, fill=STEEL, sw=SWD - 3)


def headlight(x, y, r=20):
    return C(x, y, r, fill=YELLOW, sw=SWD)


def head(kind, x, y, s):
    f = {"panda": A.panda, "lion": A.lion, "bunny": A.bunny, "elephant": A.elephant}[kind]
    return G(f(), x, y, s)


# ------------------------------------------------------------------ vehicles

def fire_engine():
    rungs = "".join(f"M{x},-282 L{x},-252 " for x in range(-250, 80, 46))
    return "".join([
        R(-310, -235, 420, 175, rx=22, fill=FIRE),                                   # back body
        R(-275, -205, 120, 105, rx=14, fill=LTGREY, sw=SWD), R(-135, -205, 120, 105, rx=14, fill=LTGREY, sw=SWD),
        Ln("M-215,-205 L-215,-100 M-75,-205 L-75,-100", sw=SWD - 3),
        C(45, -150, 45, fill=YELLOW, sw=SWD), C(45, -150, 20, fill=ORANGE, sw=SWD - 2),  # hose reel
        R(-290, -290, 400, 46, rx=12, fill=LTGREY, sw=SWD), Ln(rungs, sw=SWD - 2),   # ladder
        R(-300, -258, 30, 24, rx=4, fill=STEEL, sw=SWD - 3), R(70, -258, 30, 24, rx=4, fill=STEEL, sw=SWD - 3),
        P("M95,-60 L95,-290 Q95,-310 118,-310 L230,-310 Q262,-310 278,-280 L312,-170 "
          "Q318,-150 318,-125 L318,-60 Z", fill=FIRE),                                # cab
        head("panda", 185, -205, 0.36),
        P("M125,-280 L228,-280 Q248,-280 258,-258 L285,-180 L125,-180 Z", fill="none", sw=SWD),
        P("M125,-180 L285,-180 L285,-170 L125,-170 Z", fill=FIRE, sw=SWD - 2),
        Ln("M140,-150 L140,-75", sw=SWD - 3), R(160, -132, 34, 12, rx=6, fill=LTGREY, sw=SWD - 4),
        P("M170,-310 Q170,-350 200,-350 Q230,-350 230,-310 Z", fill=BLUE, sw=SWD),   # siren
        Ln("M150,-345 L130,-365 M250,-345 L270,-365 M200,-360 L200,-388", sw=SWD),
        R(-320, -78, 650, 34, rx=14, fill=LTGREY, sw=SWD),                           # bumper strip
        R(-310, -126, 405, 22, rx=8, fill=WHITE, sw=SWD - 3),
        headlight(300, -110, 17),
        wheel(-185, -20, 64), wheel(205, -20, 64),
    ])


def digger():
    arm = "M-30,-190 Q120,-420 240,-330 L300,-150"
    return "".join([
        tube(arm, 46, YELLOW),
        R(-240, -40, 380, 74, rx=37, fill=TYRE),                                      # track
        C(-200, -3, 26, fill=STEEL, sw=SWD - 2), C(100, -3, 26, fill=STEEL, sw=SWD - 2),
        C(-100, -3, 20, fill=STEEL, sw=SWD - 2), C(0, -3, 20, fill=STEEL, sw=SWD - 2),
        R(-230, -170, 300, 132, rx=22, fill=YELLOW),                                  # body
        R(-210, -330, 170, 170, rx=26, fill=YELLOW),                                  # cab
        head("lion", -125, -248, 0.3),
        R(-188, -308, 126, 112, rx=18, fill="none", sw=SWD),
        R(-230, -120, 300, 22, rx=8, fill=ORANGE, sw=SWD - 3),
        C(-30, -190, 20, fill=STEEL, sw=SWD - 2), C(240, -330, 20, fill=STEEL, sw=SWD - 2),
        P("M250,-175 Q260,-90 330,-60 L370,-60 L360,-200 Q320,-210 250,-175 Z", fill=STEEL),  # bucket
        P("M330,-60 L338,-34 L348,-60 M352,-60 L360,-34 L368,-60", fill=WHITE, sw=SWD - 3),
        R(-250, -210, 34, 50, rx=8, fill=STEEL, sw=SWD - 3),                         # exhaust
    ])


def car():
    return "".join([
        P("M-250,-60 Q-262,-150 -190,-160 L-110,-165 Q-60,-245 30,-245 Q110,-245 160,-165 "
          "L220,-160 Q275,-150 270,-60 Z", fill=PINK),
        P("M-80,-170 Q-40,-225 20,-225 Q85,-225 125,-170 Z", fill=GLASS, sw=SWD),
        Ln("M20,-160 L20,-70", sw=SWD - 2),
        head("bunny", 25, -185, 0.3),
        P("M-90,-168 L135,-168", sw=SWD),
        R(40, -140, 34, 12, rx=6, fill=WHITE, sw=SWD - 4),
        headlight(250, -120, 16), R(-262, -108, 26, 26, rx=8, fill=RED, sw=SWD - 3),
        R(-270, -72, 545, 28, rx=14, fill=LTGREY, sw=SWD),
        wheel(-150, -20, 56), wheel(170, -20, 56),
    ])


def plane():
    return "".join([
        P("M30,-70 L-80,-200 L-30,-200 L110,-70 Z", fill=YELLOW),                    # far wing
        P("M-250,-20 L-300,-150 L-245,-150 L-170,-40 Z", fill=RED),                   # tail fin
        P("M-280,-40 Q-280,-80 -200,-80 L210,-80 Q320,-80 330,0 Q320,60 210,60 L-180,60 Q-260,50 -280,-40 Z",
          fill=BLUE),
        P("M215,-70 Q290,-66 312,-20 L230,-20 Q215,-20 215,-36 Z", fill=GLASS, sw=SWD),
        *[C(x, -10, 20, fill=GLASS, sw=SWD) for x in (-150, -80, -10, 60, 130)],
        Ln("M-250,20 Q30,32 320,14", sw=SWD - 3),
        P("M20,30 L-110,190 L-50,190 L130,30 Z", fill=YELLOW),                        # near wing
        head("panda", 262, -40, 0.16),
        P("M215,-70 Q290,-66 312,-20 L230,-20 Q215,-20 215,-36 Z", fill="none", sw=SWD),
    ])


def balloon():
    stripes = [RED, YELLOW, BLUE, YELLOW, RED]
    out = [Ln("M-70,150 L-50,250 M70,150 L50,250 M-20,160 L-15,250 M20,160 L15,250", sw=SWD)]
    out.append(P("M0,-260 Q190,-260 190,-60 Q190,60 70,150 L-70,150 Q-190,60 -190,-60 Q-190,-260 0,-260 Z",
                 fill=RED))
    out.append(P("M0,-260 Q110,-250 112,-60 Q112,70 40,150 L-40,150 Q-112,70 -112,-60 Q-110,-250 0,-260 Z",
                 fill=YELLOW, sw=SWD))
    out.append(P("M0,-260 Q36,-240 36,-60 Q36,80 14,150 L-14,150 Q-36,80 -36,-60 Q-36,-240 0,-260 Z",
                 fill=BLUE, sw=SWD))
    out.append(head("lion", 0, 212, 0.24))
    out.append(R(-62, 240, 124, 80, rx=14, fill=BROWN))
    out.append(Ln("M-62,268 L62,268 M-30,240 L-30,320 M0,240 L0,320 M30,240 L30,320", sw=SWD - 4))
    return "".join(out)


def rocket():
    return "".join([
        P("M-30,190 Q0,330 30,190 Z", fill=YELLOW, sw=SWD), P("M-50,180 Q0,280 50,180 Z", fill=ORANGE, sw=SWD),
        P("M-80,90 L-150,200 L-60,170 Z", fill=RED), P("M80,90 L150,200 L60,170 Z", fill=RED),
        P("M0,-260 Q100,-170 90,40 L80,180 L-80,180 L-90,40 Q-100,-170 0,-260 Z", fill=WHITE),
        P("M0,-260 Q60,-205 76,-150 L-76,-150 Q-60,-205 0,-260 Z", fill=RED),
        C(0, -40, 58, fill=STEEL), C(0, -40, 42, fill=GLASS, sw=SWD), head("panda", 0, -34, 0.2),
        R(-84, 110, 168, 30, rx=10, fill=BLUE, sw=SWD - 2),
        P("M-12,180 L12,180 L12,240 L-12,240 Z", fill=RED, sw=SWD - 2),
    ])


def road_band(x0, x1, y, h):
    dashes = "".join(R(x, y + h / 2 - 8, 70, 16, rx=8, fill=WHITE, sw=0) for x in range(int(x0) + 30, int(x1), 150))
    return R(x0, y, x1 - x0, h, fill=ROAD, sw=0) + Ln(f"M{x0},{y} L{x1},{y}", sw=SWD) + dashes


def front_scene(fx, Wf, b, cx):
    from cover import hills  # local import avoids a cycle
    from lib import cloud
    return "".join([
        G(balloon(), fx + 120, b + 720, 0.5),
        G(plane(), fx + 470, b + 660, 0.48),
        hills(fx - 12.5, fx + Wf + 12.5, b + 880, b * 2 + 1100),
        road_band(fx - 12.5, fx + Wf + 12.5, b + 1010, 1100 + b - 1010 + 12.5),
        G(digger(), fx + 190, b + 1000, 0.55),
        G(fire_engine(), cx + 170, b + 1075, 0.66),
    ])


def back_scene(x0, b):
    return (G(car(), x0 + 140, b + 1035, 0.38) + G(rocket(), x0 + 360, b + 990, 0.3) +
            G(digger(), x0 + 560, b + 1035, 0.32))

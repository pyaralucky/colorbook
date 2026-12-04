"""Mermaids (10) - cute chibi mermaids built on mag_common.girl().

Each mermaid = girl() head/hair/arms (same face style as the rest of the book)
on top of a local, bigger curving tail drawn from a cubic centre line, so the
tails can sit, swim, curl or leap.
"""
import math
from lib import *
from mag_common import *


# ================================================================ helpers

def _bez(c, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = c
    u = 1 - t
    x = u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3
    y = u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3
    dx = 3*u*u*(x1-x0) + 6*u*t*(x2-x1) + 3*t*t*(x3-x2)
    dy = 3*u*u*(y1-y0) + 6*u*t*(y2-y1) + 3*t*t*(y3-y2)
    L = math.hypot(dx, dy) or 1
    return x, y, dx / L, dy / L


def fin(x, y, ang, s=1.0):
    """Two-lobed tail fin pointing along angle ang (degrees)."""
    return G([P("M-10,0 Q30,-18 62,-82 Q112,-74 112,-28 Q92,0 112,28 Q112,74 62,82 Q30,18 -10,0 Z"),
              Ln("M8,0 Q50,-20 74,-56 M8,0 Q50,20 74,56", sw=SWD - 3)], x, y, s, rot=ang)


def tail(c, w0=116, w1=34, finsize=1.0, scales=True):
    """Mermaid tail along cubic centre line c (starts at the waist)."""
    n = 40
    left, right, pts = [], [], []
    for i in range(n + 1):
        t = i / n
        x, y, tx, ty = _bez(c, t)
        w = w0 + (w1 - w0) * t + 26 * math.sin(math.pi * min(t * 1.6, 1)) * (1 - t)
        nx, ny = -ty, tx
        left.append((x + nx*w/2, y + ny*w/2))
        right.append((x - nx*w/2, y - ny*w/2))
        pts.append((x, y, tx, ty, w))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in left + right[::-1]) + " Z"
    out = []
    x, y, tx, ty, w = pts[-1]
    out.append(fin(x - tx*8, y - ty*8, math.degrees(math.atan2(ty, tx)), finsize))
    out.append(P(d))
    if scales:
        for t in (0.34, 0.48, 0.62):
            x, y, tx, ty, w = pts[int(t * n)]
            nx, ny = -ty, tx
            for a, b in ((-0.34, 0.0), (0.0, 0.34)):
                ax, ay = x + nx*w*a, y + ny*w*a
                bx, by_ = x + nx*w*b, y + ny*w*b
                mx, my = (ax + bx)/2 + tx*w*0.16, (ay + by_)/2 + ty*w*0.16
                out.append(Ln(f"M{ax:.1f},{ay:.1f} Q{mx:.1f},{my:.1f} {bx:.1f},{by_:.1f}", sw=SWD - 3))
    return "".join(out)


def scallop_shell(x, y, s=1.0, rot=0):
    """Fan shell (outlined, with ribs)."""
    return G([P("M0,34 L-40,-6 Q-38,-44 0,-46 Q38,-44 40,-6 Z", sw=SWD),
              P("M-10,34 L10,34 L6,44 L-6,44 Z", sw=SWD - 3),
              Ln("M0,30 L0,-40 M0,30 L-22,-34 M0,30 L22,-34", sw=SWD - 3)], x, y, s, rot)


def top(kind):
    """Mermaid top, drawn over the torso (torso spans y -224..-122)."""
    if kind == "shells":
        return scallop_shell(-26, -180, 0.62) + scallop_shell(26, -180, 0.62)
    if kind == "band":
        return P("M-56,-212 L56,-212 L58,-168 Q44,-150 29,-168 Q15,-150 0,-168 Q-15,-150 -29,-168 "
                 "Q-44,-150 -58,-168 Z", sw=SWD)
    if kind == "star":
        return (P("M-56,-206 L56,-206 L58,-166 L-58,-166 Z", sw=SWD) + star(0, -186, 26, sw=SWD - 2))
    return ""


def mermaid(x=0, y=0, s=1.0, hair="bob", arms="down", topk="shells",
            c=((0, -128), (0, 0), (60, 70), (175, 40)), finsize=1.0, eyes="open",
            extra_head="", mouth=None, rot=0, flip=False, custom_arms=""):
    """Mermaid: head centre (0,-330); waist (0,-128); tail follows cubic c."""
    p = []
    if hair == "long":                       # long hair falls behind the shoulders
        p.append(girl(hair="long", body="none", arms="none", eyes=eyes))
    p.append(tail(c, finsize=finsize))
    p.append(P("M-50,-226 Q-64,-176 -58,-122 L58,-122 Q64,-176 50,-226 Z"))   # torso
    p.append(top(topk))
    AD = {"down": ["M-52,-205 Q-92,-165 -90,-128", "M52,-205 Q92,-165 90,-128"]}
    AU = {"wave": ["M52,-205 Q140,-225 172,-330"],
          "up": ["M52,-205 Q150,-235 182,-345", "M-52,-205 Q-150,-235 -182,-345"],
          "dive": ["M52,-205 Q120,-250 150,-370", "M-48,-210 Q40,-290 92,-390"]}
    if arms in ("down", "wave"):
        p.append(tube(AD["down"][0], 30))
    if arms == "down":
        p.append(tube(AD["down"][1], 30))
    p.append(custom_arms)
    p.append(girl(hair="bob" if hair == "long" else hair, body="none", arms="none", eyes=eyes,
                  extra_head=extra_head))
    for d in AU.get(arms, []):
        p.append(tube(d, 30))
    if mouth == "sing":
        p.append(E(0, -276, 26, 14, fill=PAPER, sw=0))
        p.append(P("M-16,-282 Q0,-244 16,-282 Z", sw=SWD))
    return G(p, x, y, s, rot=rot, flip=flip)


def starfish(x, y, r=34, rot=0):
    return star(x, y, r, sw=SWD, rot=rot) + C(x, y, r*0.18, sw=SWD - 3)


def fish(x, y, s=1.0, flip=False):
    return G([P("M-40,0 L-70,-26 L-66,26 Z", sw=SWD), E(0, 0, 48, 32, sw=SWD),
              Ln("M-12,-26 Q-2,0 -12,26", sw=SWD - 3), Dot(24, -6, 5),
              Ln("M26,12 Q34,16 40,10", sw=SWD - 3)], x, y, s, flip=flip)


def coral(x, y, s=1.0, flip=False):
    """Branching coral, base at (x, y)."""
    return G([tube("M0,0 L0,-120 M0,-70 Q-50,-90 -60,-150 M0,-95 Q45,-110 55,-175 "
                   "M-60,-150 L-62,-185 M55,-175 Q70,-200 80,-210", 26, sw=SWD)], x, y, s, flip=flip)


def kelp(x, y, s=1.0, h=420):
    return seaweed(x, y, s * 1.6, h)


def seafloor(y, x0=40, x1=960, bumps=((0.25, -22), (0.6, 18), (0.85, -12))):
    d = f"M{x0},{y}"
    prev = x0
    for f, dy in bumps:
        xb = x0 + (x1 - x0) * f
        d += f" Q{(prev + xb)/2},{y + dy} {xb},{y}"
        prev = xb
    d += f" Q{(prev + x1)/2},{y - 10} {x1},{y}"
    return Ln(d, sw=SW)


def note(x, y, s=1.0):
    return G([E(0, 0, 20, 15, rot=-20, sw=SWD), Ln("M18,-4 L18,-74 Q40,-64 46,-44", sw=SWD)], x, y, s)


def seahorse(x, y, s=1.0, flip=False):
    """Cute seahorse facing left, about 360 tall."""
    return G([
        P("M10,140 Q60,170 50,210 Q30,240 0,220 Q-14,206 6,196 Q24,200 28,212"),     # curly tail (open)
        P("M-40,-60 Q-80,40 -20,130 Q20,170 50,140 Q70,90 40,40 Q70,-10 40,-60 Z"),   # body
        Ln("M-30,0 Q0,10 30,0 M-28,40 Q4,50 36,40 M-20,80 Q8,90 38,82", sw=SWD - 3),
        P("M40,-40 Q90,-30 92,10 Q70,0 50,10 Z", sw=SWD),                              # back fin
        Ln("M50,-30 L60,0 M66,-30 L74,2", sw=SWD - 4),
        C(-10, -110, 70),                                                             # head
        P("M-60,-130 Q-96,-122 -120,-104 Q-140,-90 -130,-74 Q-120,-62 -102,-74 Q-84,-88 -60,-90 Z"),  # snout
        P("M-30,-172 Q-24,-214 12,-222 Q46,-224 50,-196 Q50,-174 30,-176 Q16,-178 20,-192 "
          "Q24,-200 32,-196 Q20,-190 30,-186 Q40,-190 38,-200 Q32,-212 14,-206 Q-4,-198 0,-168 Z", sw=SWD),  # curly crest
        Ln("M-40,-30 Q-50,-14 -44,4 M-42,20 Q-52,36 -44,54 M-34,70 Q-42,86 -32,102", sw=SWD - 3),     # belly ridges
        eye(-20, -116, 1.0), cheek(-30, -78), Ln("M-130,-84 Q-124,-80 -118,-86", sw=SWD - 3),
    ], x, y, s, flip=flip)


def dolphin(x, y, s=1.0, rot=0, flip=False):
    """Smiling dolphin facing right, ~520 long, centre (0,0)."""
    return G([
        P("M-140,10 Q-200,0 -250,-40 Q-240,10 -260,60 Q-210,30 -150,40 Z"),          # tail fluke
        P("M-40,-60 Q-20,-120 30,-130 Q20,-90 30,-62 Z"),                              # dorsal fin
        P("M-160,30 Q-120,-60 20,-70 Q150,-75 200,-10 L262,8 Q266,26 240,30 L190,34 "
          "Q120,90 0,80 Q-110,70 -160,30 Z"),
        Ln("M196,32 Q150,50 90,46", sw=SWD - 2),
        P("M20,60 Q10,120 -50,130 Q-20,90 -20,62 Z"),                                 # flipper
        eye(150, -18, 1.0), cheek(150, 14), Ln("M202,22 Q222,30 240,24", sw=SWD - 3),
        C(70, -50, 8, sw=SWD - 3),
    ], x, y, s, rot=rot, flip=flip)


def turtle(x, y, s=1.0, rot=0, flip=False):
    """Sea turtle swimming right, centre (0,0), ~460 wide."""
    return G([
        P("M-80,30 Q-150,80 -200,70 Q-170,30 -100,10 Z"),                              # back flipper
        P("M60,10 Q150,-70 210,-50 Q180,10 90,40 Z"),                                  # front flipper (far)
        P("M-150,20 Q-160,-110 0,-120 Q150,-110 150,20 Q0,60 -150,20 Z"),              # shell
        P("M-60,-40 L0,-80 L60,-40 L40,10 L-40,10 Z", sw=SWD - 2),
        Ln("M-60,-40 L-130,-20 M60,-40 L130,-20 M-40,10 L-60,40 M40,10 L60,40 M0,-80 L0,-118", sw=SWD - 2),
        P("M-150,20 Q0,70 150,20 Q140,50 0,62 Q-140,50 -150,20 Z", sw=SWD),
        C(205, -10, 62),                                                                # head
        eye(222, -22, 0.9), cheek(222, 14, 0.8), Ln("M236,22 Q250,30 262,20", sw=SWD - 3),
        P("M40,40 Q90,120 40,150 Q20,100 0,56 Z"),                                     # front flipper (near)
        P("M-120,40 L-150,60 L-128,30 Z", sw=SWD - 2),
    ], x, y, s, rot=rot, flip=flip)


def jellyfish(x, y, s=1.0):
    return G([P("M-50,0 Q-50,-60 0,-62 Q50,-60 50,0 Q25,12 0,0 Q-25,12 -50,0 Z", sw=SWD),
              Ln("M-30,6 Q-40,40 -26,70 M0,8 Q10,44 -4,80 M30,6 Q40,40 26,70", sw=SWD - 2),
              Dot(-14, -26, 4), Dot(14, -26, 4), Ln("M-8,-14 Q0,-8 8,-14", sw=SWD - 4)], x, y, s)


def clam(x, y, s=1.0):
    """Open clam shell seat, hinge at (x, y)."""
    return G([P("M-200,0 Q-210,-170 0,-200 Q210,-170 200,0 Z"),
              Ln("M0,-6 L0,-190 M0,-6 L-100,-176 M0,-6 L100,-176 M0,-6 L-170,-110 M0,-6 L170,-110", sw=SWD - 3),
              P("M-210,0 " + " ".join(f"Q{-210 + 35*(2*i+1)},26 {-210 + 70*(i+1)},0" for i in range(6)) +
                " Q200,90 0,110 Q-200,90 -210,0 Z"),
              Ln("M-140,14 Q-110,60 -70,84 M0,22 L0,100 M140,14 Q110,60 70,84", sw=SWD - 3)], x, y, s)


# ================================================================ pages

def wave_hello():
    return page([
        kelp(120, 1000, 1.0, 470), kelp(880, 1000, 1.0, 420),
        coral(200, 1000, 1.2), coral(800, 1000, 1.1, flip=True),
        bubble(250, 300, 22), bubble(290, 240, 15), bubble(760, 280, 26), bubble(720, 210, 16),
        fish(820, 560, 1.0, flip=True), fish(150, 640, 0.8),
        mermaid(470, 840, 1.4, hair="pigtails", arms="wave", topk="band",
                c=((0, -128), (-10, 10), (60, 80), (190, 50)),
                extra_head=starfish(-70, -95, 24, rot=10)),
        seafloor(1000), shell(380, 1000, 0.8), starfish(640, 985, 30, rot=15), rock(900, 1000, 0.9),
    ])


def seashell_sing():
    return page([
        kelp(110, 1010, 1.0, 380),
        coral(860, 1010, 1.2, flip=True),
        note(170, 320, 1.1), note(820, 280, 1.2), note(740, 420, 0.9), note(260, 200, 0.8),
        clam(500, 960, 1.6),
        mermaid(520, 900, 1.25, hair="curly", arms="none", topk="shells",
                c=((0, -128), (30, -20), (160, 10), (260, -40)), finsize=0.9,
                extra_head=starfish(78, -88, 26, rot=-10), mouth="sing",
                custom_arms=(tube("M-52,-205 Q-130,-190 -165,-240", 30) +
                             scallop_shell(-190, -270, 1.0, rot=-30) +
                             tube("M50,-200 Q90,-160 80,-130", 30))),
        seafloor(1010), bubble(400, 470, 16), bubble(630, 440, 20),
    ])


def baby_seahorse():
    return page([
        kelp(100, 1000, 0.9, 520), kelp(900, 1000, 0.9, 480),
        bubble(520, 230, 22), bubble(560, 170, 14), bubble(180, 330, 18),
        seahorse(700, 600, 1.35, flip=True),
        mermaid(340, 800, 1.2, hair="bun", arms="wave", topk="star",
                c=((0, -128), (0, -40), (30, 20), (110, 30)), finsize=0.85,
                extra_head=heart(0, -120, 0.8)),
        seafloor(1000), shell(560, 1000, 0.7), starfish(800, 985, 28),
        rock(220, 1000, 0.8),
    ])


def treasure_chest():
    chest = G([
        P("M-150,-100 Q-150,-210 0,-215 Q150,-210 150,-100 Z"),                       # open lid (back)
        Ln("M-150,-140 Q0,-160 150,-140", sw=SWD - 2),
        C(-60, -105, 30), C(0, -118, 34), C(60, -105, 30), C(-100, -96, 22), C(100, -96, 22),
        R(-160, -100, 320, 160, rx=14),
        R(-160, -60, 320, 26, rx=6, sw=SWD), R(-30, -84, 60, 64, rx=10, sw=SWD),
        C(0, -52, 10, sw=SWD - 3),
        R(-120, -100, 26, 160, sw=SWD - 2), R(94, -100, 26, 160, sw=SWD - 2),
    ])
    ship = G([P("M-200,0 Q-180,-110 0,-120 L220,-140 L180,0 Z"),
              C(-100, -60, 24, sw=SWD), C(0, -66, 24, sw=SWD), C(100, -74, 24, sw=SWD),
              R(-30, -380, 22, 270, sw=SWD), P("M-8,-370 L150,-300 L-8,-240 Z", sw=SWD)],
             0, 0, 1, rot=-12)
    return page([
        G(ship, 780, 760, 1.0),
        kelp(110, 1000, 0.9, 420),
        bubble(560, 220, 22), bubble(610, 160, 14),
        G(chest, 720, 960, 1.05),
        mermaid(330, 820, 1.3, hair="long", arms="none", topk="band",
                c=((0, -128), (0, 0), (-40, 70), (-150, 60)), finsize=0.9,
                custom_arms=(tube("M50,-200 Q120,-230 150,-290", 30) + C(165, -320, 44) +
                             Ln("M150,-340 Q160,-350 175,-345", sw=SWD - 3) +
                             tube("M-50,-200 Q-90,-160 -88,-128", 30))),
        seafloor(1000), starfish(520, 990, 28), shell(900, 1000, 0.6),
    ])


def dolphin_friends():
    return page([
        waves(150, amp=20, n=7), waves(205, x0=80, x1=920, amp=12, n=8, sw=SWD),
        sun(860, 70, 34, rays=8),
        bubble(140, 420, 20), bubble(180, 360, 13), bubble(880, 760, 22), bubble(850, 700, 14),
        fish(170, 880, 0.9), fish(860, 330, 0.8, flip=True),
        dolphin(520, 660, 1.35, rot=-8),
        mermaid(470, 650, 1.15, hair="pigtails", arms="up", topk="shells",
                c=((0, -128), (-20, -40), (-120, -20), (-220, -90)), finsize=0.85),
        coral(120, 1010, 1.0), coral(900, 1010, 1.0, flip=True), seafloor(1010),
    ])


def coral_castle():
    def tower(x, w, h):
        return (R(x - w/2, 960 - h, w, h, sw=SW) +
                P(f"M{x - w/2 - 16},{960 - h} L{x},{960 - h - 120} L{x + w/2 + 16},{960 - h} Z") +
                Ln(f"M{x - w/4},{960 - h - 4} L{x - 6},{960 - h - 100} M{x + w/4},{960 - h - 4} L{x + 6},{960 - h - 100}",
                   sw=SWD - 3) +
                P(f"M{x - 20},{960 - h + 60} Q{x - 20},{960 - h + 30} {x},{960 - h + 30} "
                  f"Q{x + 20},{960 - h + 30} {x + 20},{960 - h + 60} L{x + 20},{960 - h + 100} L{x - 20},{960 - h + 100} Z",
                  sw=SWD))
    return page([
        tower(200, 120, 520), tower(800, 120, 520), tower(500, 160, 640),
        R(240, 600, 520, 360, sw=SW),
        P("M440,960 L440,860 Q440,800 500,800 Q560,800 560,860 L560,960 Z"),
        shell(320, 700, 0.8), shell(680, 700, 0.8), starfish(500, 650, 30),
        bubble(110, 300, 20), bubble(890, 260, 22), bubble(860, 200, 14),
        kelp(80, 1000, 0.8, 380), kelp(920, 1000, 0.8, 380),
        mermaid(500, 1010, 1.15, hair="long", arms="wave", topk="star",
                c=((0, -128), (10, -20), (100, 20), (210, -10)), finsize=0.85,
                extra_head=crown(0, -100, 0.85)),
        seafloor(1010),
    ])


def bubbles():
    def wand(x, y):
        return (tube(f"M{x},{y} L{x + 60},{y - 110}", 14, sw=SWD) + C(x + 76, y - 140, 34, sw=SWD))
    return page([
        kelp(110, 1000, 1.0, 480), rock(820, 1000, 1.6), rock(700, 1000, 0.9),
        C(700, 300, 120, sw=SW), fish(700, 300, 1.1, flip=True),
        Ln("M630,240 Q640,200 680,195", sw=SWD - 2),
        bubble(560, 520, 56), bubble(860, 520, 44), bubble(500, 200, 36), bubble(860, 140, 30),
        bubble(380, 140, 22),
        mermaid(330, 830, 1.25, hair="bob", arms="none", topk="shells",
                c=((0, -128), (20, -10), (120, 60), (240, 30)), finsize=0.9,
                extra_head=heart(-70, -92, 0.7),
                custom_arms=(tube("M50,-200 Q110,-210 130,-260", 30) + wand(120, -250) +
                             tube("M-50,-200 Q-90,-160 -88,-128", 30))),
        seafloor(1000), shell(520, 1000, 0.7), starfish(620, 990, 26),
    ])


def lagoon_rock():
    palm = G([P("M-14,0 Q-10,-160 30,-300 L52,-296 Q16,-160 18,0 Z"),
              Ln("M-8,-60 L16,-62 M-4,-130 L22,-130 M8,-200 L34,-196", sw=SWD - 3),
              P("M40,-300 Q-40,-360 -120,-320 Q-40,-330 40,-300 Z"),
              P("M40,-300 Q120,-370 200,-320 Q110,-330 40,-300 Z"),
              P("M40,-300 Q-20,-280 -60,-220 Q0,-270 40,-300 Z"),
              P("M40,-300 Q110,-280 140,-210 Q80,-270 40,-300 Z")], 0, 0, 1)
    return page([
        sun(150, 140, 50, rays=10), cloud(780, 150, 0.8),
        Ln("M600,260 Q620,240 640,260 Q660,240 680,260", sw=SWD),
        P("M560,700 Q600,620 700,610 Q800,600 860,700 Z"),
        G(palm, 720, 640, 0.9),
        P("M140,1010 Q120,820 260,760 Q400,700 520,770 Q600,820 580,1010 Z"),            # big rock
        Ln("M220,860 Q260,840 300,860 M430,820 Q470,810 500,840", sw=SWD - 2),
        mermaid(370, 790, 1.15, hair="curly", arms="wave", topk="band",
                c=((0, -128), (40, -20), (200, 10), (300, 160)), finsize=0.9,
                extra_head=starfish(80, -90, 24)),
        waves(900, x0=40, x1=960, amp=16, n=8), waves(970, x0=40, x1=960, amp=12, n=9, sw=SWD),
        Ln("M60,1040 Q120,1028 180,1040 M700,1050 Q760,1038 820,1050", sw=SWD),
    ])


def turtle_friend():
    return page([
        waves(130, amp=16, n=8, sw=SWD),
        jellyfish(150, 300, 1.0), jellyfish(860, 240, 0.8),
        bubble(520, 230, 18), bubble(560, 180, 12),
        turtle(560, 760, 1.25, rot=-6),
        mermaid(400, 560, 1.2, hair="bun", arms="wave", topk="band", rot=0,
                c=((0, -128), (-30, -40), (-140, -10), (-260, -70)), finsize=0.85),
        coral(130, 1020, 1.0), coral(860, 1020, 1.0, flip=True), kelp(250, 1020, 0.7, 260),
        seafloor(1020), shell(700, 1020, 0.7),
    ])


def splash_jump():
    def drop(x, y, rot=0):
        return G(P("M0,-22 Q-14,0 -10,10 Q0,22 10,10 Q14,0 0,-22 Z", sw=SWD), x, y, 1, rot=rot)
    crest = P("M20,880 Q100,660 250,535 Q330,480 395,535 Q410,575 375,592 Q345,560 312,577 "
              "Q280,600 300,655 Q340,770 520,880 Z")
    foam = "".join(C(x, y, r, sw=SWD) for x, y, r in
                   [(232, 552, 20), (268, 522, 22), (308, 502, 22), (348, 500, 20), (382, 516, 18)])
    return page([
        sun(840, 130, 54, rays=10), cloud(600, 130, 0.7), Ln("M110,230 Q130,210 150,230 Q170,210 190,230", sw=SWD),
        mermaid(640, 700, 1.15, hair="pigtails", arms="up", topk="band", rot=22,
                c=((0, -128), (10, 30), (-50, 150), (-185, 140)), finsize=0.95,
                extra_head=starfish(70, -95, 22)),
        crest, foam,
        Ln("M150,760 Q190,660 270,600 M210,830 Q250,750 320,700", sw=SWD - 2),
        # splash ring where the tail leaves the water
        P("M430,880 Q440,840 465,862 Q480,820 505,858 Q525,826 545,862 Q565,838 580,880 Z", sw=SWD),
        waves(880, x0=20, x1=980, amp=16, n=8), waves(960, x0=20, x1=980, amp=12, n=9, sw=SWD),
        waves(1040, x0=20, x1=980, amp=10, n=10, sw=SWD),
        drop(420, 790, -20), drop(470, 740, -10), drop(600, 800, 15), drop(560, 740, 10),
        drop(860, 640, 20), drop(900, 720, 25), drop(440, 640, -15),
        fish(800, 1000, 0.6, flip=True),
    ])


ITEMS = [
    ("Mermaid Waves Hello", wave_hello, "Go with the flow!"),
    ("Seashell Mermaid Sings a Song", seashell_sing, "Your voice matters!"),
    ("Baby Mermaid and the Seahorse", baby_seahorse, "Little ones can do big things!"),
    ("Pearl Mermaid and the Treasure Chest", treasure_chest, "Kindness is the best treasure!"),
    ("Dolphin Friends Swim Together", dolphin_friends, "Teamwork makes dreams work!"),
    ("Coral Castle Mermaid", coral_castle, "Make your dreams come true!"),
    ("Bubble Mermaid Blows Bubbles", bubbles, "Every day is a fresh start!"),
    ("Lagoon Mermaid Sits on a Rock", lagoon_rock, "Be proud of who you are!"),
    ("Turtle Friend and the Mermaid", turtle_friend, "Slow and steady is just fine!"),
    ("Splash Mermaid Jumps the Waves", splash_jump, "Jump in and have fun!"),
]

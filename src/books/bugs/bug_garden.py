"""Garden Bugs (10): ladybird, snail, worm, ant, grasshopper, spider, slug,
woodlouse, centipede and millipede, each in its own garden setting."""
import math
from lib import *
from books.bugs.bug_common import *


# ------------------------------------------------------------------ helpers

def raindrop(x, y, s=1.0):
    return P(f"M{x},{y - 30*s} Q{x + 20*s},{y} {x},{y + 10*s} Q{x - 20*s},{y} {x},{y - 30*s} Z", sw=SWD - 1)


def stone(x, y, rx, ry):
    return E(x, y, rx, ry) + Ln(f"M{x - rx*0.5},{y - ry*0.2} Q{x - rx*0.2},{y - ry*0.5} {x + rx*0.1},{y - ry*0.45}",
                                sw=SWD - 3)


def tall_grass(x, y, s=1.0, h=200, lean=30):
    return P(f"M{x - 12*s},{y} Q{x - 8*s},{y - h*0.6*s} {x + lean*s},{y - h*s} "
             f"Q{x + 8*s},{y - h*0.55*s} {x + 12*s},{y} Z", sw=SWD)


def quad_pts(p0, p1, p2, n):
    out = []
    for i in range(n):
        t = i / (n - 1)
        x = (1 - t)**2 * p0[0] + 2*(1 - t)*t * p1[0] + t*t * p2[0]
        y = (1 - t)**2 * p0[1] + 2*(1 - t)*t * p1[1] + t*t * p2[1]
        out.append((x, y))
    return out


def acorn(x, y, s=1.0, rot=0):
    return G([E(0, 10, 26, 32, sw=SWD), P("M-32,-8 Q-30,-38 0,-40 Q30,-38 32,-8 Q0,4 -32,-8 Z", sw=SWD),
              Ln("M0,-40 L4,-58", sw=SWD)], x, y, s, rot)


# ------------------------------------------------------------------ characters

def ant(x=0, y=0, s=1.0, flip=False, carry=False, eyes="open"):
    """Ant facing right, base y=0, ~330 wide. carry=True balances a crumb on its head."""
    p = []
    for x0, y0, x1, y1 in ((-35, -85, -95, -2), (-15, -85, -20, -2), (5, -85, 55, -2)):
        p.append(tube(f"M{x0},{y0} Q{(x0 + x1) / 2},{y0 - 40} {x1},{y1}", 13))
    if carry:
        p.append(tube("M0,-110 Q10,-200 30,-250", 12))                 # arm reaching up behind head
    p.append(E(-120, -95, 78, 60))                                     # abdomen
    p.append(Ln("M-150,-148 Q-135,-95 -150,-42 M-105,-153 Q-90,-95 -105,-37", sw=SWD - 2))
    p.append(E(-15, -100, 46, 36))                                     # thorax
    p.append(antenna(62, -178, 30, -235, bend=-20))
    p.append(antenna(115, -175, 160, -225, bend=20))
    p.append(C(88, -118, 64))
    p.append(bug_face(96, -122, 0.8, eyes=eyes))
    if carry:
        p.append(crumb(85, -255, 0.85))
        p.append(tube("M150,-105 Q205,-180 165,-250", 12))            # arm in front holding the crumb
    return G(p, x, y, s, flip=flip)


def crumb(x, y, s=1.0):
    """Round cookie with a bite out of it and chocolate-chip circles."""
    return G([P("M-95,0 A95,95 0 1,1 60,74 Q40,40 70,20 Q50,-10 82,-40 Q60,-60 70,-80 A95,95 0 0,0 -95,0 Z"),
              C(-40, -35, 13, sw=SWD - 1), C(10, -55, 11, sw=SWD - 1), C(-50, 25, 12, sw=SWD - 1),
              C(5, 10, 14, sw=SWD - 1), C(-5, 60, 10, sw=SWD - 1), C(40, -15, 9, sw=SWD - 1)], x, y, s)


def loose_crumbs(pts):
    return "".join(P(f"M{x - 14},{y} Q{x - 10},{y - 18} {x + 2},{y - 16} Q{x + 16},{y - 10} {x + 12},{y} Z", sw=SWD - 1)
                   for x, y in pts)


def worm_body(pts, w=70):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out = tube(d, w)
    for i in range(2, len(pts) - 2, 3):
        (xa, ya), (xb, yb) = pts[i - 1], pts[i + 1]
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * w * 0.5, dx / L * w * 0.5
        x, y = pts[i]
        out += Ln(f"M{x + nx:.1f},{y + ny:.1f} Q{x + dx/L*8:.1f},{y + dy/L*8:.1f} {x - nx:.1f},{y - ny:.1f}", sw=SWD - 3)
    return out


def grasshopper(x=0, y=0, s=1.0, flip=False, rot=0):
    """Chunky grasshopper facing right, feet on y=0, ~430 wide."""
    p = [tube("M-70,-140 L-130,-245", 36), tube("M-130,-245 L-175,-12", 16),     # far hind leg (behind)
         E(-185, -8, 20, 10, sw=SWD),
         tube("M30,-95 L10,-8", 14), tube("M80,-98 L105,-8", 14)]
    p.append(E(-40, -125, 135, 66))                                              # chunky abdomen
    for bx in (-130, -90, -50, -10):
        p.append(Ln(f"M{bx},-68 Q{bx - 10},-125 {bx},-182", sw=SWD - 2))         # segment lines
    p.append(E(85, -130, 62, 54))                                                # thorax
    p.append(P("M-150,-150 Q-40,-215 100,-170 Q0,-160 -150,-150 Z", sw=SWD))    # folded wing
    p.append(tube("M-50,-130 L-150,-260", 44))                                   # near thigh (up)
    p.append(tube("M-150,-260 L-205,-14", 20) + E(-218, -8, 24, 11, sw=SWD))     # near shin (down) + foot
    p.append(tube("M130,-105 L160,-8", 15))
    p.append(Ln("M165,-215 Q135,-300 55,-330", sw=SWD) + Ln("M197,-218 Q190,-310 130,-355", sw=SWD))
    p.append(C(185, -160, 64))
    p.append(bug_face(195, -164, 0.8, mouth="open"))
    return G(p, x, y, s, rot=rot, flip=flip)


def spider(x=0, y=0, s=1.0):
    """Round friendly spider, body centre at (x, y)."""
    p = []
    for side in (-1, 1):
        for i, (ya, yb) in enumerate(((-40, -120), (-10, -40), (20, 50), (45, 120))):
            p.append(tube(f"M{side*60},{ya} Q{side*(150 + i*6)},{yb - 60} {side*(190 + (i % 2)*20)},{yb}", 18))
            p.append(C(side*(190 + (i % 2)*20), yb, 12, sw=SWD - 2))
    p.append(C(0, 0, 100))
    p.append(bug_face(0, -10, 1.1))
    return G(p, x, y, s)


def slug(x=0, y=0, s=1.0, flip=False):
    p = [P("M-240,0 Q-260,-50 -170,-62 Q-60,-150 50,-115 Q95,-195 160,-200 Q232,-202 232,-122 "
           "Q236,-35 202,-6 Q182,0 150,0 Z")]
    p.append(Ln("M-120,-78 Q-30,-70 70,-95", sw=SWD - 2))                                  # mantle edge
    p.append(Ln("M-40,-30 Q20,-40 80,-30", sw=SWD - 3))
    p.append(Ln("M160,-195 Q145,-240 138,-275", sw=SWD) + Ln("M196,-192 Q208,-236 220,-268", sw=SWD))
    p.append(C(136, -285, 20, sw=SWD) + C(222, -278, 20, sw=SWD))
    p.append(eye(138, -285, 0.6) + eye(223, -278, 0.6))
    p.append(smile(190, -128, 15, sw=SWD - 1) + cheek(212, -150, 0.7))
    return G(p, x, y, s, flip=flip)


def woodlouse(x=0, y=0, s=1.0, flip=False):
    p = []
    for lx in range(-140, 160, 40):
        p.append(tube(f"M{lx},-12 L{lx - 8},6", 12))
    p.append(P("M-185,-8 Q-195,-160 0,-168 Q195,-160 188,-8 Q0,6 -185,-8 Z"))
    for bx in (-130, -80, -30, 20, 70, 120):
        top = -150 * math.sqrt(max(0.0, 1 - (bx / 195) ** 2)) - 8
        p.append(Ln(f"M{bx},{top:.0f} Q{bx + 14},-80 {bx},-6", sw=SWD - 2))
    p.append(antenna(200, -80, 260, -150, bend=-10))
    p.append(C(195, -55, 50))
    p.append(bug_face(205, -58, 0.6))
    return G(p, x, y, s, flip=flip)


def woodlouse_ball(x, y, r=80):
    return (C(x, y, r) + Ln(f"M{x - r*0.5},{y - r*0.86} Q{x - r*0.2},{y} {x - r*0.5},{y + r*0.86}", sw=SWD - 2) +
            Ln(f"M{x},{y - r} Q{x + r*0.25},{y} {x},{y + r}", sw=SWD - 2) +
            Ln(f"M{x + r*0.5},{y - r*0.86} Q{x + r*0.7},{y} {x + r*0.5},{y + r*0.86}", sw=SWD - 2) +
            closed_eye(x - r*0.55, y - 5, 0.55) + Ln(f"M{x - r*0.75},{y + 22} Q{x - r*0.62},{y + 30} {x - r*0.5},{y + 22}",
                                                       sw=SWD - 3))


def pot(x, y, s=1.0):
    return G([P("M-150,0 L-185,-260 L185,-260 L150,0 Z"), R(-205, -320, 410, 70, rx=14),
              Ln("M-120,-160 Q0,-140 120,-160", sw=SWD - 3)], x, y, s)


# ------------------------------------------------------------------ pages

def ladybird_leaf():
    items = [sun(840, 150, 70), cloud(190, 170, 1.0)]
    items.append(Ln("M40,1000 Q300,980 500,930 Q760,860 960,760", sw=SW + 8))        # twig
    items.append(G([P("M0,0 Q330,-300 820,-110 Q380,90 0,0 Z"),
                    Ln("M20,-6 Q380,-90 790,-110", sw=SWD - 2),
                    Ln("M170,-50 L250,-150 M340,-80 L430,-190 M520,-100 L610,-190 "
                       "M190,-40 L270,20 M370,-74 L450,-6 M550,-96 L630,-40", sw=SWD - 3)], 120, 960, 1.0, rot=-6))
    items.append(ladybird(500, 830, 1.65))
    items.append(G(big_leaf(0, 0, 0.9), 880, 780, 1.0, rot=35))
    items.append(raindrop(220, 520, 1.5) + raindrop(800, 470, 1.3) + raindrop(110, 700, 1.2))
    items.append(flower(150, 380, 1.4, stem=0) + flower(890, 1000, 1.2, stem=0))
    return page(items)


def snail_walk():
    items = [cloud(200, 140, 0.9), sun(820, 140, 60)]
    items.append(Ln("M40,700 L960,700", sw=SW))
    items.append(stone(180, 1010, 140, 46) + stone(820, 1020, 130, 44))
    items.append(Ln("M70,935 Q160,905 250,925 Q300,935 330,930", sw=SWD - 2))      # slime trail
    items.append(snail(560, 950, 1.75))
    items.append(tulip(90, 560, 1.5) + tulip(210, 600, 1.2) + tulip(900, 560, 1.4))
    items.append(grass(360, 700, 1.2) + grass(640, 700, 1.0))
    return page(items)


def worm_soil():
    items = [sun(150, 140, 60), cloud(800, 150, 0.9)]
    items.append(P("M40,520 Q260,490 500,520 Q740,550 960,510 L960,1100 L40,1100 Z"))   # soil block
    for px, py, rx, ry in ((150, 700, 52, 32), (830, 650, 44, 28), (720, 990, 60, 36), (220, 1010, 40, 26),
                           (880, 860, 34, 22), (420, 1050, 44, 26)):
        items.append(E(px, py, rx, ry, sw=SWD))
    items.append(Ln("M740,525 Q720,600 760,660 Q790,700 770,760 M760,660 Q820,680 840,720", sw=SWD - 2))   # roots
    items.append(Ln("M90,860 Q160,830 240,860 Q320,890 380,860 M90,910 Q160,880 240,910 Q320,940 380,910",
                    sw=SWD - 2))
    pts = quad_pts((260, 960), (580, 920), (470, 430), 24)
    items.append(worm_body(pts, 84))
    items.append(E(470, 522, 80, 18, fill="none", sw=SWD))                                            # hole rim
    items.append(C(470, 390, 88))
    items.append(bug_face(470, 382, 1.0))
    items.append(tulip(740, 400, 1.5) + grass(250, 510, 1.2) + grass(880, 510, 1.0))
    items.append(daisy(140, 515, 0.75, stem=220))
    return page(items)


def ant_crumb():
    items = [cloud(180, 150, 0.9), sun(830, 150, 60)]
    items.append(P("M720,770 L960,730 L960,1040 L820,1055 Z"))                                      # blanket
    for i in range(1, 3):
        t = i / 3
        items.append(Ln(f"M{720 + 240*t:.0f},{770 - 40*t:.0f} L{820 + 140*t:.0f},{1055 - 15*t:.0f}", sw=SWD - 2))
        items.append(Ln(f"M{720 + 100*t:.0f},{770 + 285*t:.0f} L960,{730 + 310*t:.0f}", sw=SWD - 2))
    items.append(ground(1040, 40, 960, 10))
    items.append(ant(370, 1010, 1.75, carry=True))
    items.append(ant(110, 1030, 0.6, eyes="closed"))
    items.append(loose_crumbs([(560, 1040), (610, 1046), (240, 1044)]))
    items.append(grass(660, 1040, 1.1) + flower(120, 560, 1.3, stem=0))
    return page(items)


def grasshopper_jump():
    items = [sun(830, 150, 70), cloud(180, 160, 0.9)]
    for i in range(6):                                                         # jump arc dashes
        t = i / 6
        x = 80 + 220 * t
        yy = 900 - 240 * math.sin(t * math.pi * 0.6)
        items.append(Ln(f"M{x:.0f},{yy:.0f} l20,-12", sw=SWD))
    items.append(grasshopper(560, 640, 1.35, rot=-12))
    for gx, h, lean in ((60, 340, 30), (120, 260, -20), (840, 300, -30), (900, 250, 25), (950, 200, -15),
                        (400, 190, 20), (470, 150, -18), (680, 170, 22)):
        items.append(tall_grass(gx, 1060, 1.0, h, lean))
    items.append(Ln("M40,1060 L960,1060", sw=SW))
    items.append(daisy(260, 1060, 0.8, stem=230) + daisy(760, 1060, 0.7, stem=210))
    return page(items)


def spider_web():
    cx, cy = 500, 470
    items = []
    spokes = [(cx + 420*math.cos(math.radians(a)), cy + 380*math.sin(math.radians(a))) for a in range(0, 360, 45)]
    for x, y in spokes:
        items.append(Ln(f"M{cx},{cy} L{x:.0f},{y:.0f}", sw=SWD - 2))
    for k in (0.32, 0.55, 0.78, 1.0):
        d = ""
        for i in range(9):
            a = math.radians(45 * (i % 8))
            x, y = cx + 420*k*math.cos(a), cy + 380*k*math.sin(a)
            d += (f"M{x:.0f},{y:.0f}" if i == 0 else f" Q{cx + 360*k*math.cos(a - math.radians(22.5)):.0f},"
                  f"{cy + 325*k*math.sin(a - math.radians(22.5)):.0f} {x:.0f},{y:.0f}")
        items.append(Ln(d, sw=SWD - 2))
    items.append(Ln("M40,60 Q300,40 520,90", sw=SW + 4))                        # branch
    items.append(G(leaf(0, 0, 1.0), 200, 60, 1.0, rot=160) + G(leaf(0, 0, 1.0), 400, 75, 1.0, rot=200))
    items.append(spider(cx, cy + 10, 1.05))
    items.append(Ln("M40,1000 Q300,980 500,1000 Q720,1020 960,995", sw=SW))
    items.append(daisy(160, 1000, 0.7, stem=190) + tulip(820, 890, 1.0) + tulip(900, 910, 0.8))
    items.append(grass(420, 1000) + grass(620, 1005, 0.8))
    return page(items)


def slug_rain():
    items = [cloud(250, 150, 1.3), cloud(700, 130, 1.1)]
    for rx, ry in ((180, 330), (330, 400), (520, 320), (700, 380), (860, 310), (420, 520), (780, 540), (120, 520)):
        items.append(raindrop(rx, ry, 1.4))
    items.append(Ln("M40,880 Q300,860 520,880 Q760,900 960,875", sw=SW))
    items.append(E(220, 990, 150, 40) + E(220, 990, 80, 20, fill="none", sw=SWD - 3))      # puddles
    items.append(E(800, 1020, 130, 34) + E(800, 1020, 64, 16, fill="none", sw=SWD - 3))
    items.append(slug(480, 880, 1.6))
    items.append(mushroom(880, 880, 2.0) + G(big_leaf(0, 0, 0.9), 90, 880, 1.0, rot=-20))
    items.append(grass(380, 880, 0.9))
    return page(items)


def woodlouse_ball_page():
    items = [sun(840, 150, 60), cloud(200, 170, 0.8)]
    items.append(P("M100,720 L780,690 L780,950 L100,965 Z"))                     # log resting on the ground
    items.append(E(780, 820, 76, 130))
    items.append(E(780, 820, 44, 80, fill="none", sw=SWD - 2) + E(780, 820, 18, 34, fill="none", sw=SWD - 2))
    items.append(Ln("M200,770 Q400,750 600,760 M260,860 Q420,850 560,860", sw=SWD - 3))
    items.append(mushroom(240, 720, 1.4) + mushroom(340, 712, 1.0))
    items.append(Ln("M40,960 Q300,950 520,962 Q760,975 960,955", sw=SW))
    items.append(woodlouse(400, 1070, 1.25))
    items.append(woodlouse_ball(820, 1000, 80))
    items.append(acorn(110, 1050, 1.2, -20))
    items.append(G(leaf(0, 0, 1.3), 900, 640, 1.0, rot=30) + G(leaf(0, 0, 1.2), 950, 690, 1.0, rot=80))
    return page(items)


def centipede_page():
    items = [cloud(420, 150, 0.9), sun(830, 150, 60)]
    items.append(pot(150, 760, 0.55))
    items.append(tube("M150,585 Q145,520 150,470", 14))
    items.append(G(big_leaf(0, 0, 0.45), 150, 560, 1.0, rot=-50) + G(big_leaf(0, 0, 0.45), 150, 540, 1.0, rot=50))
    items.append(daisy(150, 480, 0.6, stem=1))
    items.append(Ln("M40,1060 L960,1060", sw=SW))
    segs = []
    for i in range(12):
        sx = 110 + i * 64
        sy = 900 - 70 * math.sin((sx - 110) / 700 * 2 * math.pi)
        segs.append((sx, sy))
    for sx, sy in segs:
        items.append(tube(f"M{sx - 18},{sy + 30} Q{sx - 30},{sy + 80} {sx - 32},1056", 13) +
                     tube(f"M{sx + 18},{sy + 30} Q{sx + 30},{sy + 80} {sx + 32},1056", 13))
    items.append(Ln(f"M{segs[0][0] - 50},{segs[0][1] - 10} Q{segs[0][0] - 80},{segs[0][1] - 60} "
                    f"{segs[0][0] - 95},{segs[0][1] - 70}", sw=SWD))
    for sx, sy in segs:
        items.append(E(sx, sy, 56, 50))
        items.append(Ln(f"M{sx - 20},{sy - 30} Q{sx},{sy - 40} {sx + 20},{sy - 30}", sw=SWD - 3))
    hx, hy = segs[-1][0] + 70, segs[-1][1] - 60
    items.append(antenna(hx - 25, hy - 60, hx - 60, hy - 140, bend=-20) + antenna(hx + 25, hy - 62, hx + 55, hy - 140, bend=20))
    items.append(C(hx, hy, 80))
    items.append(bug_face(hx + 4, hy - 6, 0.95))
    items.append(grass(560, 1060, 0.9) + grass(940, 1060, 0.8))
    return page(items)


def millipede_page():
    items = [cloud(200, 150, 0.9), sun(830, 150, 60)]
    items.append(P("M600,1000 Q590,820 720,780 Q860,740 930,860 Q960,940 950,1000 Z"))        # big rock
    items.append(Ln("M680,840 Q730,810 790,815", sw=SWD - 3))
    items.append(Ln("M40,1000 L960,1000", sw=SW))
    cx, cy = 360, 845
    segs = []
    for i in range(16):
        t = 0.6 + i * 0.36
        r = 40 + 30 * t
        segs.append((cx + r * math.cos(t), cy + r * math.sin(t), 34 + i * 2.0))
    for x, y, rr in segs:
        a = math.atan2(y - cy, x - cx)
        items.append(tube(f"M{x + math.cos(a)*rr*0.6:.0f},{y + math.sin(a)*rr*0.6:.0f} "
                          f"L{x + math.cos(a)*(rr + 26):.0f},{y + math.sin(a)*(rr + 26):.0f}", 10))
    for x, y, rr in segs:
        items.append(C(x, y, rr))
    hx, hy = segs[-1][0] + 40, segs[-1][1] - 60
    items.append(antenna(hx - 22, hy - 60, hx - 55, hy - 130, bend=-15) + antenna(hx + 22, hy - 62, hx + 55, hy - 130, bend=15))
    items.append(C(hx, hy, 70))
    items.append(bug_face(hx + 4, hy - 4, 0.85))
    items.append(acorn(880, 720, 1.3, 15) + G(leaf(0, 0, 1.4), 120, 1000, 1.0, rot=70) +
                 G(leaf(0, 0, 1.3), 70, 1000, 1.0, rot=110) + grass(560, 1000, 1.0))
    return page(items)


ITEMS = [
    ("Ladybird on a Leaf", ladybird_leaf, "Ladybirds help gardens by eating tiny greenflies."),
    ("Snail Takes a Slow Walk", snail_walk, "A snail carries its house on its back."),
    ("Worm Wiggles Out of the Soil", worm_soil, "Earthworms help plants grow by mixing up the soil."),
    ("Ant Carries a Crumb", ant_crumb, "An ant can carry something much heavier than itself."),
    ("Grasshopper Jumps High", grasshopper_jump, "Grasshoppers can jump twenty times their own length."),
    ("Spider Spins a Web", spider_web, "Spiders spin silk to make their sticky webs."),
    ("Slug After the Rain", slug_rain, "Slugs come out to play when it is wet."),
    ("Woodlouse Rolls Into a Ball", woodlouse_ball_page, "Some woodlice roll into a ball to stay safe."),
    ("Centipede Counts Its Legs", centipede_page, "Centipedes have one pair of legs on each body part."),
    ("Millipede Curls Up", millipede_page, "Millipedes have two pairs of legs on most body parts."),
]

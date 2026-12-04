"""Baby dinosaurs (10): big heads, chubby bodies, cosy props."""
import math
from lib import *


# ------------------------------------------------------------------ helpers

def egg(x, y, rx=60, ry=78, rot=0):
    return E(x, y, rx, ry, rot=rot)


def zigzag(x0, x1, y, amp=22, n=7):
    """Points for a zig-zag crack edge from x0 to x1 (left to right)."""
    pts = []
    for i in range(n + 1):
        xx = x0 + (x1 - x0) * i / n
        yy = y + (amp if i % 2 else -amp)
        pts.append((xx, yy))
    return pts


def shell_piece(x, y, s=1.0, rot=0):
    """Broken top of an egg shell (dome with zig-zag bottom)."""
    zz = zigzag(-60, 60, 0, 12, 6)
    d = "M-60,0 Q-60,-75 0,-78 Q60,-75 60,0 " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in reversed(zz)) + " Z"
    return G(P(d, sw=SWD), x, y, s, rot)


def twigs(x, y, w, n=6, seed=0):
    out = []
    for i in range(n):
        xx = x - w / 2 + w * (i + 0.5) / n
        a = (-1) ** (i + seed) * 14
        out.append(Ln(f"M{xx - 40},{y + a * 0.3} L{xx + 40},{y - a}", sw=SWD - 1))
    return "".join(out)


def berry(x, y, r=20):
    return C(x, y, r, sw=SWD) + Ln(f"M{x - r*0.3},{y - r*0.45} Q{x},{y - r*0.6} {x + r*0.2},{y - r*0.5}", sw=SWD - 3)


def snowflake(x, y, r=22):
    out = []
    for i in range(3):
        a = math.pi * i / 3
        dx, dy = math.cos(a) * r, math.sin(a) * r
        out.append(Ln(f"M{x - dx:.1f},{y - dy:.1f} L{x + dx:.1f},{y + dy:.1f}", sw=SWD - 2))
    return "".join(out)


def raindrop(x, y, s=1.0):
    return P(f"M{x},{y - 22*s} Q{x + 16*s},{y + 2*s} {x},{y + 12*s} Q{x - 16*s},{y + 2*s} {x},{y - 22*s} Z", sw=SWD - 2)


def pine(x, y, s=1.0):
    return (R(x - 14*s, y - 50*s, 28*s, 50*s, rx=4, sw=SWD) +
            P(f"M{x - 90*s},{y - 50*s} L{x},{y - 170*s} L{x + 90*s},{y - 50*s} Z", sw=SWD) +
            P(f"M{x - 70*s},{y - 130*s} L{x},{y - 240*s} L{x + 70*s},{y - 130*s} Z", sw=SWD))


def fern(x, y, s=1.0, rot=0):
    parts = [Ln("M0,0 Q10,-90 0,-180", sw=SWD)]
    for i in range(5):
        yy = -30 - i * 30
        L = 55 - i * 8
        parts.append(E(-L * 0.55, yy, L * 0.55, 14, rot=-25, sw=SWD - 1))
        parts.append(E(L * 0.55, yy - 8, L * 0.55, 14, rot=25, sw=SWD - 1))
    return G(parts, x, y, s, rot)


def scallop_edge(p0, p1, n, depth, outward):
    """Return path segments of n bumps from p0 to p1 bulging toward `outward` (+1/-1 normal side)."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * outward, dx / L * outward
    seg = ""
    for i in range(n):
        ax = x0 + dx * (i + 0.5) / n + nx * depth
        ay = y0 + dy * (i + 0.5) / n + ny * depth
        bx = x0 + dx * (i + 1) / n
        by = y0 + dy * (i + 1) / n
        seg += f" Q{ax:.1f},{ay:.1f} {bx:.1f},{by:.1f}"
    return seg


def feather_wing(root_top, tip, root_bot, n=4, depth=34, ctrl=None):
    """Wing: smooth leading edge root_top->tip, scalloped trailing edge tip->root_bot."""
    cx, cy = ctrl if ctrl else ((root_top[0] + tip[0]) / 2, min(root_top[1], tip[1]) - 40)
    d = f"M{root_top[0]},{root_top[1]} Q{cx},{cy} {tip[0]},{tip[1]}"
    # bulge away from the body: choose side by cross product sign
    side = 1 if (tip[0] - root_bot[0]) * 1 > 0 else -1
    d += scallop_edge(tip, root_bot, n, depth, side) + " Z"
    return P(d)


def frill(cx, cy, rx, ry, a0, a1, n, r=18):
    """Row of rounded bumps along an ellipse edge (draw BEFORE the body)."""
    out = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        out.append(C(cx + (rx - 2) * math.cos(a), cy + (ry - 2) * math.sin(a), r, sw=SWD))
    return "".join(out)


def sky(sun_xy=(850, 140), clouds=((200, 130, 0.9), (560, 90, 0.55))):
    out = [sun(sun_xy[0], sun_xy[1], 55)] if sun_xy else []
    for x, y, s in clouds:
        out.append(cloud(x, y, s))
    return out


# ------------------------------------------------------------- 1 Maiasaura

def maiasaura():
    scene = sky() + [fern(110, 900, 1.5, rot=-8), fern(905, 905, 1.4, rot=8),
                     ground(1000, 60, 940)]
    nest_back = E(500, 800, 335, 55)
    eggs = [egg(285, 815, 62, 80, rot=-18), egg(735, 820, 60, 78, rot=16)]
    tail = P("M350,760 Q220,700 210,610 Q275,690 375,700 Z")
    bumps = frill(490, 745, 170, 140, 168, 222, 4, 20)
    body = E(490, 745, 170, 140)
    belly = E(540, 770, 85, 95, sw=SWD)
    bill = P("M590,525 Q720,500 820,535 Q865,575 815,620 Q710,640 600,618 Z")
    head = C(510, 500, 165)
    crest = P("M470,345 Q500,300 540,342 Z", sw=SWD)
    face = [eye(470, 470, 1.6), eye(575, 465, 1.6), cheek(445, 555), cheek(590, 570),
            Dot(805, 552, 7), Ln("M640,600 Q720,618 812,596", sw=SWD)]
    arms = [E(600, 700, 36, 20, rot=40)]
    nest_front = P("M165,800 Q500,862 835,800 Q815,995 500,1005 Q185,995 165,800 Z")
    twig = [Ln("M230,860 L340,900 M300,940 L420,915 M450,960 L560,930 M600,955 L700,915 "
               "M690,870 L790,880 M250,900 L330,955 M520,880 L640,895", sw=SWD - 1)]
    extra = [shell_piece(905, 1035, 0.7, rot=15), shell_piece(95, 1040, 0.6, rot=-20)]
    return page(scene + [nest_back] + eggs + [tail, bumps, body, belly, crest, bill, head] + face + arms +
                [nest_front] + twig + extra)


# -------------------------------------------------------------- 2 Oviraptor

def oviraptor():
    scene = sky(sun_xy=(140, 150), clouds=((800, 130, 0.9), (480, 85, 0.5))) + \
        [fern(105, 960, 1.5, rot=-10), fern(905, 960, 1.4, rot=10)]
    nest = [E(500, 1000, 360, 62), Ln("M190,990 L300,1015 M330,1030 L450,1005 M520,1030 L640,1008 "
                                      "M680,1025 L790,1000 M240,1020 L330,985", sw=SWD - 1)]
    crest = P("M420,340 Q400,150 540,160 Q650,180 610,330 Z")
    crest_line = Ln("M455,320 Q450,205 535,205 Q600,215 585,315", sw=SWD - 2)
    head = C(500, 465, 172)
    beak = P("M462,540 Q500,515 538,540 Q530,600 500,615 Q470,600 462,540 Z")
    face = [eye(440, 455, 1.6), eye(560, 455, 1.6), cheek(405, 540), cheek(595, 540),
            Ln("M478,575 Q500,585 522,575", sw=SWD - 2)]
    zz = zigzag(285, 715, 650, 24, 8)
    eggd = (f"M{zz[0][0]},{zz[0][1]} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in zz[1:]) +
            " C770,820 705,995 500,995 C295,995 230,820 285,626 Z")
    egg_bottom = P(eggd)
    egg_spots = [E(420, 820, 34, 24, sw=SWD - 1), E(600, 870, 28, 20, sw=SWD - 1), E(520, 940, 24, 16, sw=SWD - 1)]
    hands = []
    for hx, flip in ((350, 1), (650, -1)):
        hands.append(E(hx, 640, 42, 30))
        hands.append(Ln(f"M{hx - 18},{652} L{hx - 18},{668} M{hx},{656} L{hx},{672} M{hx + 18},{652} L{hx + 18},{668}",
                        sw=SWD - 2))
    extra = [shell_piece(830, 1040, 0.85, rot=18), egg(175, 1015, 48, 62, rot=-12),
             star(250, 520, 26), star(760, 470, 22), star(800, 600, 16)]
    return page(scene + nest + [crest, crest_line, head, beak, C(420, 360, 14, sw=SWD - 2), C(585, 365, 11, sw=SWD - 2), C(470, 330, 9, sw=SWD - 2)] + face + [egg_bottom] + egg_spots + hands + extra)


# ---------------------------------------------------------- 3 Psittacosaurus

def psittacosaurus():
    scene = sky(sun_xy=(140, 140), clouds=((780, 120, 0.9),)) + [ground(990, 50, 950),
                                                                  flower(860, 880, 1.0), tulip(930, 900, 0.9)]
    tail = P("M350,720 Q170,790 95,975 Q235,900 395,830 Z")
    bristles = []
    for (x, y) in ((262, 762), (196, 815), (150, 880), (305, 742)):
        bristles.append(Ln(f"M{x},{y} L{x - 30},{y - 52}", sw=SWD))
    leg_back = [E(395, 880, 58, 80, rot=10), E(395, 965, 62, 25)]
    body = E(480, 720, 150, 185)
    belly = Ln("M560,600 Q620,720 560,860", sw=SWD - 2)
    leg = [E(490, 860, 78, 98, rot=-8), E(525, 965, 78, 28), Ln("M490,965 L490,985 M525,968 L525,990 M560,965 L560,985", sw=SWD - 2)]
    ball = [C(735, 640, 88), Ln("M650,630 Q735,590 822,632 M735,552 Q700,640 735,728", sw=SWD)]
    arm_back = E(640, 600, 50, 24, rot=20)
    arm = E(650, 690, 55, 26, rot=-15)
    jaw = P("M680,470 Q735,500 715,520 Q690,515 670,505 Z", sw=SWD)
    beak = P("M650,385 Q760,380 765,450 Q760,495 735,500 Q735,470 700,470 Q670,470 655,455 Z")
    head = C(555, 420, 150)
    horn = P("M625,505 L680,545 L640,495 Z", sw=SWD)
    face = [eye(585, 395, 1.6), cheek(560, 480), Dot(735, 418, 6), Ln("M670,472 Q690,482 712,478", sw=SWD - 2)]
    return page(scene + [tail] + bristles + leg_back + [body, belly] + leg + [arm_back] + ball +
                [arm, jaw, beak, head, horn] + face)


# -------------------------------------------------------------- 4 Mussaurus

def mussaurus():
    scene = [cloud(170, 120, 0.85), ground(965, 50, 950),
             E(500, 1010, 380, 48, fill="none", sw=SWD),   # puddle
             Ln("M330,1010 Q360,995 390,1010 M600,1012 Q630,997 660,1012", sw=SWD - 3)]
    drops = [raindrop(x, y) for x, y in ((130, 330), (220, 480), (110, 640), (870, 640), (930, 480),
                                          (180, 820), (880, 820), (300, 240), (800, 280))]
    tail = P("M300,760 Q150,770 90,860 Q190,830 310,830 Z")
    legs_back = [R(300, 810, 62, 130, rx=28), R(560, 810, 62, 130, rx=28)]
    body = E(440, 770, 200, 125)
    legs_front = [R(360, 820, 66, 135, rx=30), R(620, 815, 66, 135, rx=30),
                  Ln("M365,930 L421,930 M625,925 L681,925 M305,915 L357,915 M565,915 L617,915", sw=SWD - 2)]
    neck = P("M540,720 Q600,620 610,540 L720,560 Q705,660 630,770 Z")
    snout = E(785, 500, 70, 50)
    head = C(680, 470, 112)
    face = [eye(690, 445, 1.4), cheek(650, 520), Dot(830, 482, 6), Ln("M760,528 Q800,538 838,515", sw=SWD - 2)]
    # big leaf umbrella held in the mouth
    stem = Ln("M845,500 Q900,400 760,250", sw=SW)
    leafp = P("M760,250 Q600,110 390,180 Q330,205 360,232 Q560,300 760,250 Z")
    veins = Ln("M750,250 Q560,212 375,212 M680,228 L640,168 M600,222 L560,158 M520,216 L490,166 "
               "M680,244 L650,280 M590,238 L560,272", sw=SWD - 2)
    return page(scene + drops + [tail] + legs_back + [body] + legs_front + [neck, snout, head] + face +
                [stem, leafp, veins])


# ----------------------------------------------------------- 5 Hypsilophodon

def hypsilophodon():
    scene = sky(sun_xy=(860, 140), clouds=((190, 120, 0.9), (520, 80, 0.5))) + [
        ground(960, 50, 950), rock(250, 960, 1.2), bush(830, 960, 1.0),
        E(520, 985, 170, 22, fill="none", sw=SWD - 2),   # shadow
        flower(110, 1010, 0.7, stem=0), flower(660, 1030, 0.7, stem=0), grass(420, 1040)]
    arcs = [Ln("M170,900 Q230,720 330,660", sw=SWD - 2), Ln("M225,925 Q285,780 360,730", sw=SWD - 2)]
    tail = P("M405,515 Q230,560 70,660 Q250,650 420,615 Z")
    stripes_t = Ln("M300,560 L318,618 M220,600 L238,640", sw=SWD - 2)
    def leg(dx, dy):
        return [E(445 + dx, 625 + dy, 55, 75, rot=20),
                P(f"M{430+dx},{680+dy} Q{410+dx},{745+dy} {375+dx},{775+dy} Q{350+dx},{800+dy} {385+dx},{808+dy} "
                  f"L{450+dx},{800+dy} Q{470+dx},{790+dy} {452+dx},{776+dy} L{418+dx},{778+dy} "
                  f"Q{450+dx},{735+dy} {468+dx},{690+dy} Z")]
    body = E(520, 545, 145, 112, rot=-15)
    belly = Ln("M560,640 Q640,610 655,540", sw=SWD - 2)
    arm = [E(625, 600, 42, 18, rot=45), Ln("M650,628 L662,646 M640,634 L648,652", sw=SWD - 3)]
    snout = E(800, 420, 72, 50)
    head = C(695, 395, 118)
    face = [eye(705, 368, 1.5), cheek(690, 450), Dot(850, 405, 6), Ln("M780,455 Q820,462 850,440", sw=SWD - 2)]
    return page(scene + arcs + [tail, stripes_t] + leg(-55, 10) + [body, belly] + leg(25, 25) + arm +
                [snout, head] + face)


# ------------------------------------------------------------- 6 Microraptor

def microraptor():
    scene = [cloud(800, 150, 0.9), cloud(820, 900, 0.7), cloud(170, 960, 0.6),
             # branch the baby jumped from
             P("M40,250 Q200,230 330,265 L325,295 Q200,265 40,290 Z", sw=SW),
             leaf(120, 255, 1.0, rot=-60), leaf(230, 248, 0.9, rot=-120), leaf(300, 285, 0.8, rot=160)]
    tail_fan = P("M470,760 L420,950 Q500,990 580,950 L530,760 Z")
    tail_lines = Ln("M500,800 L500,950 M470,820 L450,940 M530,820 L550,940", sw=SWD - 2)
    leg_wings = [feather_wing((440, 700), (250, 900), (470, 760), n=3, depth=28, ctrl=(320, 760)),
                 feather_wing((560, 700), (750, 900), (530, 760), n=3, depth=28, ctrl=(680, 760))]
    arm_wings = [feather_wing((430, 520), (90, 480), (440, 640), n=5, depth=36, ctrl=(250, 420)),
                 feather_wing((570, 520), (910, 480), (560, 640), n=5, depth=36, ctrl=(750, 420))]
    wing_lines = Ln("M410,545 L170,500 M560,545 L830,500", sw=SWD - 2)
    body = E(500, 600, 110, 150)
    belly = E(500, 630, 60, 95, sw=SWD)
    feet = [Ln("M455,735 L430,775 M440,740 L410,765 M545,735 L570,775 M560,740 L590,765", sw=SWD)]
    crest = P("M470,250 Q480,190 510,230 Q530,180 540,240 Z", sw=SWD)
    head = C(500, 370, 130)
    beak = P("M478,410 Q500,395 522,410 Q510,445 500,450 Q490,445 478,410 Z", sw=SWD)
    face = [eye(455, 360, 1.5), eye(545, 360, 1.5), cheek(430, 420), cheek(570, 420)]
    return page(scene + [tail_fan, tail_lines] + leg_wings + arm_wings + [wing_lines, body, belly] + feet +
                [crest, head, beak] + face)


# ------------------------------------------------------------ 7 Corythosaurus

def corythosaurus():
    scene = sky(sun_xy=(860, 140), clouds=((170, 130, 0.85),)) + [
        fern(90, 800, 1.3, rot=-10), fern(915, 800, 1.25, rot=10)]
    crest = P("M375,330 Q370,140 500,128 Q630,140 625,330 Z")
    crest_line = Ln("M420,300 Q420,190 500,180 Q580,190 580,300", sw=SWD - 2)
    body = E(500, 720, 165, 140)
    head = C(500, 420, 160)
    bill = P("M410,505 Q500,480 590,505 Q615,545 580,570 Q500,590 420,570 Q385,545 410,505 Z")
    face = [eye(445, 400, 1.5), eye(555, 400, 1.5), cheek(400, 470), cheek(600, 470),
            Dot(475, 510, 6), Dot(525, 510, 6), Ln("M445,548 Q500,565 555,548", sw=SWD - 2)]
    pond = E(500, 880, 395, 155)
    water = Ln("M190,870 q40,-16 80,0 q40,16 80,0 M600,900 q40,-16 80,0 q40,16 80,0 "
               "M380,960 q40,-16 80,0 q40,16 80,0", sw=SWD - 2)
    hands = [E(310, 738, 40, 28, rot=-15), E(690, 738, 40, 28, rot=15),
             Ln("M290,752 L284,770 M310,758 L308,776 M330,752 L334,770 "
                "M670,752 L666,770 M690,758 L692,776 M710,752 L716,770", sw=SWD - 2)]
    splash = [raindrop(240, 600, 1.1), raindrop(205, 680, 0.9), raindrop(760, 600, 1.1), raindrop(795, 680, 0.9)]
    rocks = [rock(140, 1030, 0.9), rock(860, 1035, 0.85)]
    bubbles = [bubble(300, 520, 26), bubble(720, 470, 20), bubble(690, 300, 16), bubble(270, 380, 18),
               bubble(250, 930, 18), bubble(760, 960, 22)]
    lily = [E(770, 850, 62, 22, sw=SWD), Ln("M770,850 L812,836", sw=SWD - 2)]
    return page(scene + [crest, crest_line, body, head, bill] + face + [pond, water] + hands + splash +
                lily + bubbles + rocks)


# ----------------------------------------------------------- 8 Edmontosaurus

def edmontosaurus():
    scene = sky(sun_xy=(860, 140), clouds=((480, 110, 0.75),)) + [ground(975, 50, 950)]
    bushp = P("M60,975 Q30,860 110,830 Q100,720 210,720 Q260,640 330,710 Q400,720 390,820 Q440,880 400,975 Z")
    berries = [berry(x, y, 19) for x, y in ((130, 790), (210, 760), (300, 770), (170, 880), (260, 850),
                                             (340, 880), (110, 930), (220, 940), (330, 950))]
    tail = P("M690,820 Q850,840 950,960 Q820,920 680,905 Z")
    bumps = frill(575, 740, 150, 175, 280, 345, 5, 20)
    haunch = E(640, 850, 115, 95)
    foot = E(640, 960, 95, 30)
    toes = Ln("M600,962 L600,985 M640,966 L640,990 M680,962 L680,985", sw=SWD - 2)
    body = E(575, 740, 150, 175)
    belly = Ln("M470,700 Q450,800 520,880", sw=SWD - 2)
    bill = P("M380,470 Q290,450 240,478 Q205,515 245,548 Q300,565 390,545 Z")
    head = C(480, 450, 150)
    face = [eye(445, 420, 1.5), eye(540, 420, 1.5), cheek(420, 500), cheek(560, 495),
            Dot(258, 495, 6), Ln("M258,542 Q320,556 382,538", sw=SWD - 2)]
    arm = E(450, 625, 62, 28, rot=-35)
    held = berry(395, 590, 26)
    ground_berries = [berry(470, 1000, 18), berry(780, 1010, 16)]
    return page(scene + [bushp] + berries + [tail, bumps, haunch, foot, toes, body, belly, bill, head] + face +
                [arm, held] + ground_berries)


# ------------------------------------------------------------- 9 Gallimimus

def gallimimus():
    scene = sky(sun_xy=(140, 140), clouds=((780, 110, 0.9), (480, 90, 0.5))) + [
        ground(985, 40, 960), grass(700, 1030), grass(880, 1010), flower(940, 900, 0.9)]
    speed = Ln("M60,470 L210,470 M30,550 L180,550 M80,630 L210,630", sw=SW)
    dust = [cloud(150, 960, 0.45), cloud(285, 995, 0.35)]
    tail = P("M360,540 Q200,520 60,450 Q200,600 380,620 Z")
    def leg(x, y, ang):
        return G([E(0, 0, 56, 82), P("M-30,55 L-52,200 Q-54,218 -32,218 L4,218 L22,62 Z"),
                  P("M-50,196 L-104,220 Q-112,244 -88,246 L6,236 L6,204 Z", sw=SWD)], x, y, 1, rot=ang)
    body = E(470, 590, 145, 105, rot=-12)
    neck = P("M545,550 Q605,460 620,375 L700,392 Q690,500 610,610 Z")
    arm = [E(575, 640, 42, 17, rot=55), Ln("M596,668 L604,686 M584,674 L588,692", sw=SWD - 3)]
    beak = P("M730,312 Q820,316 830,342 Q808,368 730,362 Z", sw=SWD)
    head = C(665, 315, 108)
    face = [eye(690, 292, 1.45), cheek(665, 365), Ln("M735,350 Q770,356 812,348", sw=SWD - 3)]
    return page(scene + [speed] + dust + [tail, leg(390, 660, 35), body, neck, leg(480, 670, -20)] + arm +
                [beak, head] + face)


# -------------------------------------------------------- 10 Leaellynasaura

def leaellynasaura():
    flakes = [snowflake(x, y, r) for x, y, r in ((150, 140, 26), (380, 90, 20), (620, 130, 24), (860, 100, 28),
                                                  (110, 400, 20), (900, 360, 22), (790, 560, 18), (210, 600, 18))]
    trees = [pine(150, 860, 1.25), pine(860, 860, 1.15)]
    snow = P("M40,880 Q250,800 500,820 Q760,800 960,880 L960,1080 L40,1080 Z")
    tail = P("M590,850 Q840,880 830,975 Q800,1060 520,1055 Q260,1050 190,1010 Q170,985 205,975 "
             "Q330,1010 520,1005 Q730,1000 745,960 Q755,920 580,915 Z")
    tail_bands = Ln("M700,890 L690,925 M790,940 L750,955 M640,1050 L650,1008 M420,1052 L425,1007", sw=SWD - 2)
    feet = [E(420, 905, 55, 28), E(580, 905, 55, 28)]
    body = E(500, 760, 130, 155)
    belly = E(500, 790, 70, 105, sw=SWD)
    arms = [E(400, 720, 24, 46, rot=25), E(600, 720, 24, 46, rot=-25)]
    head = E(500, 450, 165, 150)
    spots = [C(400, 350, 14, sw=SWD - 2), C(600, 350, 12, sw=SWD - 2), C(500, 320, 10, sw=SWD - 2)]
    face = [eye(440, 440, 1.9), eye(560, 440, 1.9), cheek(395, 515), cheek(605, 515),
            Dot(485, 505, 4), Dot(515, 505, 4), smile(500, 535, 45, 28)]
    scarf = [P("M375,590 Q500,640 625,590 L630,630 Q500,685 370,630 Z"),
             P("M560,640 L600,760 L650,745 L610,628 Z"),
             Ln("M580,690 L630,676 M592,725 L640,712", sw=SWD - 3)]
    snowballs = [C(840, 1000, 34), C(895, 1025, 26)]
    return page(flakes + trees + [snow, tail, tail_bands] + feet + [body, belly] + arms + [head] + spots + face +
                scarf + snowballs)


ITEMS = [
    ("Baby Maiasaura and the Nest", maiasaura, "Maiasaura means ‘good mother lizard’."),
    ("Baby Oviraptor Hatches", oviraptor, "Oviraptor sat on its eggs to keep them warm."),
    ("Baby Psittacosaurus Plays", psittacosaurus, "Psittacosaurus had a beak like a parrot."),
    ("Baby Mussaurus and the Leaf", mussaurus, "Mussaurus babies could fit in your hands."),
    ("Baby Hypsilophodon Hops", hypsilophodon, "Hypsilophodon was a small, speedy runner."),
    ("Baby Microraptor Learns to Glide", microraptor, "Microraptor had feathery wings on all four limbs."),
    ("Baby Corythosaurus Takes a Bath", corythosaurus, "Corythosaurus had a crest shaped like a helmet."),
    ("Baby Edmontosaurus Eats Berries", edmontosaurus, "Edmontosaurus had a wide bill like a duck."),
    ("Baby Gallimimus Races", gallimimus, "Gallimimus could run fast, like an ostrich."),
    ("Baby Leaellynasaura in the Snow", leaellynasaura, "Leaellynasaura had big eyes and a very long tail."),
]

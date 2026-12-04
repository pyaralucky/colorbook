"""Sea animals (10)."""
import math
from lib import *


# ------------------------------------------------------------ local helpers

def mask(d):
    """White fill with no outline - hides things behind (e.g. under water)."""
    return f'<path d="{d}" fill="#fff" stroke="none"/>'


def sea(y, x0=70, x1=930, n=7, amp=18, bottom=1090, sw=SW):
    """Water surface: wavy line with the area beneath it masked white."""
    step = (x1 - x0) / n
    top = f"M{x0},{y}"
    for i in range(n):
        top += f" q{step/4:.1f},{-amp} {step/2:.1f},0 q{step/4:.1f},{amp} {step/2:.1f},0"
    return mask(top + f" L{x1},{bottom} L{x0},{bottom} Z") + Ln(top, sw=sw)


def crspline(pts, n=10):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            pt = []
            for j in (0, 1):
                pt.append(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t +
                                 (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 +
                                 (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3))
            out.append(tuple(pt))
    out.append(tuple(pts[-1]))
    return out


def _frame(pts, w0, w1, n):
    c = crspline(pts, n)
    N = len(c)
    left, right, norms = [], [], []
    for i, (x, y) in enumerate(c):
        a = c[max(i - 1, 0)]
        b = c[min(i + 1, N - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(tx, ty) or 1
        nx, ny = -ty / ln, tx / ln
        w = w0 + (w1 - w0) * (i / (N - 1))
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
        norms.append((nx, ny, w))
    return c, left, right, norms


def tube(pts, w0, w1, sw=SW, n=10, fill=PAPER):
    """Tapered rounded tube along a smooth curve (tentacles, tails, legs)."""
    c, left, right, _ = _frame(pts, w0, w1, n)
    d = f"M{left[0][0]:.1f},{left[0][1]:.1f} "
    d += " ".join(f"L{x:.1f},{y:.1f}" for x, y in left[1:])
    d += f" A{w1:.1f},{w1:.1f} 0 0 0 {right[-1][0]:.1f},{right[-1][1]:.1f} "
    d += " ".join(f"L{x:.1f},{y:.1f}" for x, y in reversed(right[:-1]))
    d += f" A{w0:.1f},{w0:.1f} 0 0 0 {left[0][0]:.1f},{left[0][1]:.1f} Z"
    return P(d, fill=fill, sw=sw)


def tube_ribs(pts, w0, w1, every=3, start=1, stop=None, sw=SWD - 1, n=10, inset=0.95):
    """Short lines across a tube (seahorse belly rings etc.)."""
    c, _, _, norms = _frame(pts, w0, w1, n)
    out = []
    end = stop if stop is not None else len(c) - 1
    for i in range(start, end, every):
        x, y = c[i]
        nx, ny, w = norms[i]
        w *= inset
        out.append(Ln(f"M{x + nx*w:.1f},{y + ny*w:.1f} Q{x:.1f},{y:.1f} {x - nx*w:.1f},{y - ny*w:.1f}", sw=sw))
    return "".join(out)


def tube_point(pts, frac, n=10):
    c = crspline(pts, n)
    return c[int(frac * (len(c) - 1))]


def round_star(cx, cy, r, ri, rot=0, sw=SW, bulge=1.12):
    outer, inner = [], []
    for i in range(5):
        a = math.radians(rot - 90 + 72 * i)
        outer.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        b = math.radians(rot - 90 + 72 * i + 36)
        inner.append((cx + math.cos(b) * ri, cy + math.sin(b) * ri))
    d = f"M{inner[-1][0]:.1f},{inner[-1][1]:.1f}"
    for i in range(5):
        a, t, b = inner[i - 1], outer[i], inner[i]
        c1 = (a[0] + (t[0] - a[0]) * bulge, a[1] + (t[1] - a[1]) * bulge)
        c2 = (b[0] + (t[0] - b[0]) * bulge, b[1] + (t[1] - b[1]) * bulge)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {b[0]:.1f},{b[1]:.1f}"
    return P(d + " Z", sw=sw), outer


def splash(x, y, s=1.0):
    """Rounded crown of water where something leaves the sea."""
    crown = P(f"M{x - 110*s},{y} Q{x - 100*s},{y - 50*s} {x - 70*s},{y - 50*s} "
              f"Q{x - 50*s},{y - 50*s} {x - 40*s},{y - 20*s} Q{x - 30*s},{y - 70*s} {x},{y - 70*s} "
              f"Q{x + 30*s},{y - 70*s} {x + 40*s},{y - 20*s} Q{x + 50*s},{y - 50*s} {x + 70*s},{y - 50*s} "
              f"Q{x + 100*s},{y - 50*s} {x + 110*s},{y} Z", sw=SWD)
    return crown + C(x - 130*s, y - 70*s, 13*s, sw=SWD - 1) + C(x + 135*s, y - 75*s, 12*s, sw=SWD - 1)


def sand(y, x0=70, x1=930):
    """Sea floor / beach line with a few gentle bumps."""
    d = f"M{x0},{y}"
    pts = [(x0 + (x1 - x0) * k / 5, y + (-12 if k % 2 else 10)) for k in range(1, 6)]
    prev = x0
    for i, (px, py) in enumerate(pts):
        d += f" Q{(prev + px)/2:.1f},{py:.1f} {px:.1f},{y}"
        prev = px
    return Ln(d, sw=SW)


def pebble(x, y, s=1.0):
    return E(x, y, 26 * s, 16 * s, sw=SWD)


def small_fish(x, y, s=1.0, flip=False):
    """A simple, generic little fish (no recognisable character)."""
    return G([
        P("M30,0 L70,-30 Q62,0 70,30 Z", sw=SWD),
        P("M-60,0 Q-30,-42 20,-30 Q42,-16 40,0 Q42,16 20,30 Q-30,42 -60,0 Z", sw=SWD),
        Ln("M-4,-30 Q8,0 -4,30", sw=SWD - 2),
        Dot(-32, -6, 7), Ln("M-52,10 Q-44,16 -36,12", sw=SWD - 3),
    ], x, y, s, flip=flip)


def snail_shell(x, y, s=1.0):
    return G([
        P("M-50,10 Q-60,-50 -10,-60 Q45,-62 50,-10 Q52,30 10,34 Q-30,36 -50,10 Z", sw=SWD),
        Ln("M5,-2 Q-10,-20 6,-30 Q30,-30 28,-6 Q24,18 -4,20 Q-36,18 -34,-14", sw=SWD - 2),
    ], x, y, s)


def coral(x, y, s=1.0, flip=False):
    parts = [
        tube([(0, 0), (-6, -70), (-40, -130), (-70, -170)], 26, 16, sw=SWD),
        tube([(-4, -60), (30, -120), (40, -190)], 20, 14, sw=SWD),
        tube([(-36, -124), (-20, -170), (-10, -210)], 15, 11, sw=SWD),
        tube([(0, 0), (8, -60), (70, -110), (90, -150)], 24, 14, sw=SWD),
    ]
    return G(parts, x, y, s, flip=flip)


# ------------------------------------------------------------- the animals

def whale():
    tail = P("M720,610 Q800,560 815,450 Q770,420 735,360 Q800,365 845,410 "
             "Q885,350 950,345 Q905,400 880,455 Q870,560 790,680 Z")
    body = P("M120,650 C110,450 290,380 470,390 C640,400 760,470 800,590 "
             "C825,670 770,740 650,750 L270,750 C175,748 125,715 120,650 Z")
    belly = [Ln("M135,668 C300,630 560,640 795,640", sw=SWD),
             Ln("M200,700 Q260,712 320,708", sw=SWD - 2),
             Ln("M380,712 Q450,720 520,714", sw=SWD - 2)]
    face = [eye(300, 545, 1.35), smile(240, 595, 42, 28, sw=SWD + 1), cheek(345, 595, 1.2)]
    flipper = P("M500,640 Q520,560 610,520 Q630,560 580,620 Q550,650 500,640 Z")
    spout = [Ln("M330,385 Q320,300 250,270", sw=SW), Ln("M330,385 L332,260", sw=SW),
             Ln("M330,385 Q345,300 415,270", sw=SW),
             P("M240,265 Q228,240 240,222 Q252,240 240,265 Z", sw=SWD),
             P("M332,248 Q318,222 332,200 Q346,222 332,248 Z", sw=SWD),
             P("M424,265 Q412,240 424,222 Q436,240 424,265 Z", sw=SWD)]
    spots = [C(470, 440, 16, sw=SWD - 1), C(530, 470, 12, sw=SWD - 1), C(590, 445, 14, sw=SWD - 1)]
    scene_back = [sun(810, 160, 58), cloud(170, 140, 0.8), cloud(560, 180, 0.6)]
    water = [sea(735, x0=70, x1=930, n=6, amp=20),
             waves(840, 120, 880, amp=14, n=6, sw=SWD), waves(950, 80, 920, amp=14, n=7, sw=SWD),
             small_fish(250, 1010, 0.9), small_fish(730, 880, 0.8, flip=True),
             bubble(140, 880, 18), bubble(860, 1010, 22), bubble(470, 1040, 14)]
    return page(scene_back + [tail, body] + belly + spots + face + [flipper] + spout + water)


def dolphin():
    d = [
        P("M-10,-152 Q25,-245 90,-250 Q60,-195 80,-145 Z"),                       # dorsal fin
        P("M-262,14 C-315,0 -350,-55 -392,-80 C-378,-28 -356,4 -326,16 "
          "C-352,30 -370,62 -380,108 C-345,84 -315,48 -262,30 Z"),                 # tail
        P("M-290,22 C-210,-80 -50,-175 110,-158 C220,-146 285,-92 305,-40 "
          "C340,-40 378,-26 386,-4 C392,18 366,34 332,32 L292,32 "
          "C240,104 110,126 -20,98 C-140,72 -235,46 -290,22 Z"),
        Ln("M-225,40 C-90,52 110,78 262,48", sw=SWD),                             # belly line
        Ln("M380,2 Q336,26 286,4 Q276,-2 272,-14", sw=SWD + 1),                                    # smile
        eye(205, -62, 1.6), cheek(250, -6, 1.15),
        Ln("M30,-160 Q48,-178 68,-160", sw=SWD - 1),                               # blowhole
        P("M85,62 Q80,150 5,178 Q25,115 20,66 Z"),                                # flipper
    ]
    dol = G(d, 505, 495, 1.12, rot=-24)
    water = [sea(820, n=6, amp=20), splash(170, 822, 1.25),
             waves(915, 110, 890, amp=14, n=6, sw=SWD), waves(1010, 80, 920, amp=14, n=7, sw=SWD),
             bubble(700, 980, 20), bubble(770, 940, 12), bubble(360, 1040, 16)]
    sky = [sun(170, 170, 60), cloud(700, 110, 0.8)]
    return page(sky + [dol] + water)


def octopus():
    back = [
        tube([(400, 620), (330, 720), (240, 770), (160, 740), (150, 670), (210, 650)], 46, 16),
        tube([(600, 620), (670, 720), (760, 770), (840, 740), (850, 670), (790, 650)], 46, 16),
        tube([(450, 640), (420, 770), (360, 870), (290, 890), (250, 850), (280, 800)], 44, 15),
        tube([(550, 640), (580, 770), (640, 870), (710, 890), (750, 850), (720, 800)], 44, 15),
        tube([(500, 650), (500, 790), (480, 900), (530, 950), (580, 920)], 42, 15),
    ]
    wave_arm = [(640, 520), (740, 460), (800, 350), (790, 240), (720, 205), (670, 250)]
    raised = [tube(wave_arm, 44, 17)]
    cups = [C(*tube_point(wave_arm, f), r, sw=SWD - 2) for f, r in ((0.2, 13), (0.35, 12), (0.5, 11))]
    other = [tube([(360, 520), (270, 470), (200, 400), (195, 320), (255, 290), (300, 320)], 44, 16)]
    head = [P("M300,560 C260,330 380,180 500,180 C620,180 740,330 700,560 "
              "C690,640 310,640 300,560 Z"),
            eye(440, 450, 1.45), eye(560, 450, 1.45), smile(500, 515, 38, 30, sw=SWD + 1),
            cheek(395, 515, 1.2), cheek(605, 515, 1.2),
            C(430, 290, 26, sw=SWD - 1), C(520, 255, 18, sw=SWD - 1), C(590, 320, 30, sw=SWD - 1),
            C(375, 370, 14, sw=SWD - 1)]
    floor = [sand(985), seaweed(110, 985, 1.0, 300), seaweed(890, 985, 0.9, 260),
             shell(250, 1030, 0.8, rot=-10), snail_shell(760, 1020, 0.8), pebble(600, 1040),
             bubble(150, 300, 22), bubble(200, 220, 14), bubble(860, 470, 20), bubble(880, 140, 26),
             bubble(820, 90, 14)]
    return page(floor + back + other + raised + cups + head)


def turtle():
    back_flip = E(280, 600, 95, 40, rot=-25)
    front_low = E(560, 650, 110, 44, rot=60)
    shell_ = P("M240,560 C240,380 400,320 540,330 C700,340 790,440 790,560 "
               "C700,620 330,620 240,560 Z")
    under = P("M250,565 C340,640 690,640 780,565 C700,605 330,605 250,565 Z", sw=SWD)
    plates = [P("M455,415 L565,410 L600,490 L520,545 L430,500 Z", sw=SWD),
              Ln("M455,415 L415,345", sw=SWD), Ln("M565,410 L610,345", sw=SWD),
              Ln("M600,490 L760,480", sw=SWD), Ln("M520,545 L525,605", sw=SWD),
              Ln("M430,500 L262,500", sw=SWD)]
    neck = tube([(740, 540), (800, 500), (850, 470)], 52, 48)
    head = [neck, C(880, 450, 90), eye(905, 430, 1.3), smile(900, 488, 30, 20), cheek(855, 485, 1.0)]
    front_up = E(700, 650, 125, 48, rot=30)
    tail = P("M248,560 L180,585 L252,598 Z", sw=SWD)
    scene = [sand(990), seaweed(140, 990, 1.0, 330), seaweed(210, 990, 0.7, 200),
             coral(790, 990, 1.2), rock(560, 990, 1.1), shell(390, 1035, 0.8),
             small_fish(250, 220, 1.1), small_fish(620, 160, 0.8),
             bubble(890, 300, 22), bubble(940, 230, 13), bubble(860, 200, 16), bubble(120, 450, 18)]
    return page(scene + [back_flip, tail, front_low, neck, shell_, under] + plates + head[1:] + [front_up])


def crab():
    legs = []
    for side in (-1, 1):
        for k in range(3):
            bx = 500 + side * (160 + k * 30)
            by = 740 + k * 30
            pts = [(bx, by), (bx + side * (110 - k * 15), by - 30 + k * 30), (bx + side * (150 - k * 30), by + 50 + k * 45)]
            legs.append(tube(pts, 20, 13))
    claw_arms = [tube([(330, 660), (240, 590), (220, 500)], 28, 22),
                 tube([(670, 660), (760, 590), (780, 500)], 28, 22)]

    def claw(x, y, flip):
        return G([P("M0,30 C-70,20 -90,-60 -50,-110 C-30,-90 -10,-70 -5,-40 "
                    "C10,-80 50,-110 80,-100 C90,-40 60,30 0,30 Z"),
                  Ln("M-5,-40 Q0,-10 -10,10", sw=SWD - 1)], x, y, 1.1, flip=flip)
    claws = [claw(215, 480, False), claw(785, 480, True)]
    stalks = [tube([(440, 610), (430, 540), (420, 500)], 14, 13, sw=SWD),
              tube([(560, 610), (570, 540), (580, 500)], 14, 13, sw=SWD),
              C(418, 480, 40), C(582, 480, 40), eye(422, 482, 1.2), eye(586, 482, 1.2)]
    body = [P("M270,720 C270,600 380,580 500,580 C620,580 730,600 730,720 "
              "C730,820 620,850 500,850 C380,850 270,820 270,720 Z"),
            smile(500, 720, 50, 34, sw=SWD + 1), cheek(400, 712, 1.2), cheek(600, 712, 1.2),
            C(380, 640, 12, sw=SWD - 2), C(620, 640, 12, sw=SWD - 2), C(500, 620, 10, sw=SWD - 2)]
    castle = [R(90, 470, 140, 150, rx=6), R(110, 400, 100, 72, rx=6),
              P("M110,402 L110,372 L135,372 L135,390 L148,390 L148,372 L172,372 "
                "L172,390 L185,390 L185,372 L210,372 L210,402 Z", sw=SWD),
              P("M135,620 L135,560 Q160,530 185,560 L185,620 Z", sw=SWD),
              Ln("M160,372 L160,320", sw=SWD), P("M160,320 L205,334 L160,348 Z", sw=SWD)]
    scene = [sun(830, 150, 56), cloud(250, 150, 0.75), cloud(560, 100, 0.55),
             waves(320, 70, 930, amp=16, n=8, sw=SW), waves(380, 120, 880, amp=12, n=7, sw=SWD),
             sand(620, 70, 930)] + castle + [
             shell(150, 900, 0.9, rot=-15), snail_shell(870, 920, 0.85),
             pebble(830, 1000), pebble(120, 1010, 0.8), round_star(500, 990, 60, 28, rot=10, sw=SWD)[0]]
    return page(scene + legs + claw_arms + claws + stalks + body)


def seahorse():
    # one continuous S-shaped silhouette, side view facing left
    tail_pts = [(560, 690), (566, 780), (542, 860), (482, 888), (438, 852), (452, 800), (500, 800)]
    _, inner, outer, _ = _frame(tail_pts, 60, 17, 10)
    tip_r = 17
    d = ("M600,235 C560,195 500,190 465,210 C445,222 432,240 420,252 "
         "L330,266 C306,256 280,262 278,282 C276,302 300,312 328,300 L428,292 "
         "C445,315 470,335 478,360 C500,392 495,410 470,425 "
         "C390,470 375,590 430,660 C462,698 " + f"{inner[0][0]:.1f},650 " + f"{inner[0][0]:.1f},{inner[0][1]:.1f} ")
    d += " ".join(f"L{x:.1f},{y:.1f}" for x, y in inner[1:])
    d += f" A{tip_r},{tip_r} 0 0 0 {outer[-1][0]:.1f},{outer[-1][1]:.1f} "
    d += " ".join(f"L{x:.1f},{y:.1f}" for x, y in reversed(outer[:-1]))
    d += " C640,620 652,520 642,450 C634,380 622,330 604,302 C640,282 642,250 600,235 Z"
    body = P(d)
    crown = G(P("M560,222 Q552,188 575,184 Q586,160 606,172 Q626,160 634,186 "
                "Q654,196 640,228 Z", sw=SWD), -50, 18)
    fin = P("M630,432 Q690,420 706,455 Q738,482 710,512 Q740,542 707,572 Q692,602 630,592 Z")
    fin_lines = Ln("M640,462 L694,465 M644,512 L712,515 M640,562 L700,570", sw=SWD - 2)
    ridges = Ln("M416,470 Q446,478 474,470 M400,520 Q436,530 472,522 M396,572 Q432,582 472,574 "
                "M406,622 Q440,632 478,622 M432,660 Q458,668 486,658", sw=SWD - 2)
    rings = tube_ribs(tail_pts, 60, 17, every=6, start=6, stop=30, inset=0.9)
    head = [eye(540, 262, 1.45), cheek(505, 318, 1.0),
            Ln("M408,289 Q422,300 438,292", sw=SWD - 1),
            Ln("M300,276 Q296,284 302,292", sw=SWD - 2)]
    horse = G([crown, fin, fin_lines, body, ridges, rings] + head, -63, -78, 1.15)
    scene = [seaweed(130, 1000, 1.25, 650), seaweed(230, 1000, 0.9, 380), seaweed(840, 1000, 1.2, 600),
             seaweed(910, 1000, 0.8, 330), sand(1000, 70, 930), rock(330, 1000, 0.9),
             shell(700, 1045, 0.75, rot=12),
             bubble(220, 180, 24), bubble(180, 120, 14), bubble(780, 250, 18), bubble(820, 190, 12),
             small_fish(250, 640, 0.8)]
    return page(scene + [horse])


def starfish():
    st, tips = round_star(500, 580, 330, 140, rot=-8, sw=SW)
    dots = []
    for (tx, ty) in tips:
        for f, r in ((0.55, 16), (0.75, 12)):
            dots.append(C(500 + (tx - 500) * f, 580 + (ty - 580) * f, r, sw=SWD - 2))
    face = [eye(450, 560, 1.5), eye(550, 560, 1.5), open_mouth(500, 620, 36, 26),
            cheek(415, 620, 1.2), cheek(585, 620, 1.2)]
    scene = [sun(820, 140, 54), cloud(200, 130, 0.75),
             waves(260, 70, 930, amp=16, n=8, sw=SW), sand(320, 70, 930),
             shell(150, 980, 1.2, rot=-12), snail_shell(840, 990, 1.15), shell(860, 820, 0.8, rot=20),
             pebble(310, 1050), pebble(690, 1045, 0.8), pebble(150, 820, 0.8),
             ]
    sand_dollar = [C(330, 990, 44, sw=SWD), round_star(330, 990, 26, 10, sw=SWD - 2)[0]]
    return page(scene + sand_dollar + [st] + dots + face)


def pufferfish():
    spikes = []
    cx, cy, r = 470, 560, 260
    for i in range(18):
        deg = i * 20 + 5
        if deg < 40 or deg > 335 or 280 < deg < 320:
            continue
        a = math.radians(deg)
        bx, by = cx + math.cos(a) * (r - 6), cy + math.sin(a) * (r - 6)
        tx, ty = cx + math.cos(a) * (r + 46), cy + math.sin(a) * (r + 46)
        ox, oy = -math.sin(a) * 20, math.cos(a) * 20
        spikes.append(P(f"M{bx + ox:.1f},{by + oy:.1f} L{tx:.1f},{ty:.1f} L{bx - ox:.1f},{by - oy:.1f} Z",
                        sw=SWD))
    tail = P("M700,560 Q790,470 840,460 Q810,560 840,660 Q790,650 700,560 Z")
    top_fin = P("M520,320 Q600,240 650,270 Q620,320 590,350 Z", sw=SWD)
    body = C(cx, cy, r)
    belly = Ln("M250,640 Q470,760 690,640", sw=SWD)
    face = [eye(400, 520, 1.6), eye(520, 520, 1.6),
            E(460, 615, 28, 22), cheek(340, 590, 1.4), cheek(580, 590, 1.4)]
    spots = [C(380, 400, 14, sw=SWD - 2), C(470, 370, 12, sw=SWD - 2), C(560, 420, 14, sw=SWD - 2),
             C(330, 700, 12, sw=SWD - 2), C(470, 730, 14, sw=SWD - 2)]
    scene = [sand(1000, 70, 930), coral(170, 1000, 1.3), coral(800, 1000, 1.1, flip=True),
             seaweed(330, 1000, 0.8, 200), seaweed(650, 1000, 0.7, 170), rock(500, 1000, 0.8),
             bubble(820, 330, 24), bubble(860, 250, 15), bubble(800, 190, 11),
             bubble(150, 200, 20), bubble(200, 140, 12), small_fish(160, 380, 0.85)]
    return page(scene + spikes + [tail, top_fin, body, belly] + spots + face)


def jellyfish():
    def jelly(x, y, s, wiggle):
        tent = []
        for i, dx in enumerate((-120, -60, 0, 60, 120)):
            ph = wiggle + i
            pts = [(dx, 60)]
            for k in range(1, 6):
                pts.append((dx + math.sin(ph + k * 1.2) * 34, 60 + k * 70))
            if i % 2 == 0:
                tent.append(tube(pts, 18, 9, sw=SWD))
            else:
                tent.append(Ln("M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in crspline(pts, 8)),
                               sw=SW))
        bell = P("M-200,40 C-210,-140 -100,-210 0,-210 C100,-210 210,-140 200,40 "
                 "Q170,80 133,40 Q100,80 66,40 Q33,80 0,40 Q-33,80 -66,40 Q-100,80 -133,40 "
                 "Q-170,80 -200,40 Z")
        band = Ln("M-190,-10 Q0,30 190,-10", sw=SWD)
        face = [eye(-55, -70, 1.4), eye(55, -70, 1.4), open_mouth(0, -20, 30, 20),
                cheek(-105, -30, 1.1), cheek(105, -30, 1.1)]
        shine = Ln("M-130,-130 Q-110,-170 -60,-180", sw=SWD)
        return G(tent + [bell, band, shine] + face, x, y, s)
    scene = [sand(1030, 70, 930), seaweed(120, 1030, 1.0, 330), seaweed(880, 1030, 1.0, 300),
             rock(300, 1030, 0.8), shell(660, 1060, 0.7),
             bubble(150, 150, 20), bubble(190, 90, 12), bubble(830, 520, 22), bubble(880, 460, 13),
             star(860, 150, 26), star(140, 500, 22),
             # music notes for the dance (simple shapes, not text)
             E(780, 260, 22, 16, rot=-20, fill=INK), Ln("M798,252 L798,170 L840,160 L840,240", sw=SWD),
             E(822, 248, 22, 16, rot=-20, fill=INK)]
    return page(scene + [jelly(330, 360, 0.7, 2.0), jelly(560, 420, 1.15, 0.0)])


def seal():
    rock_ = P("M180,1010 Q160,860 280,830 Q420,790 560,810 Q720,820 800,900 Q840,960 820,1010 Z")
    rock_lines = Ln("M300,900 Q340,880 380,900 M600,880 Q640,870 670,890", sw=SWD - 1)
    body = P("M330,860 C300,720 330,560 420,470 C460,430 560,430 590,480 "
             "C640,560 650,700 650,820 C660,860 600,880 520,880 Z")
    tail = P("M610,840 Q700,850 760,800 Q760,860 700,880 Q740,900 770,930 Q690,940 620,880 Z")
    belly = Ln("M420,520 C390,620 400,760 450,860", sw=SWD)
    head = [C(500, 400, 115), E(500, 450, 60, 40),
            eye(455, 380, 1.35), eye(545, 380, 1.35), E(500, 430, 20, 14, fill=INK),
            Ln("M500,444 L500,462 M500,462 Q480,480 462,468 M500,462 Q520,480 538,468", sw=SWD - 1),
            Dot(465, 450, 4.5), Dot(535, 450, 4.5), Dot(455, 465, 4.5), Dot(545, 465, 4.5),
            cheek(420, 445, 1.1), cheek(580, 445, 1.1)]
    flippers = [E(380, 640, 80, 38, rot=-35), E(620, 640, 80, 38, rot=35)]
    ball = [C(500, 205, 95),
            Ln("M500,110 Q430,205 500,300", sw=SW), Ln("M500,110 Q570,205 500,300", sw=SW),
            Ln("M405,205 Q500,235 595,205", sw=SWD)]
    water = [sea(960, x0=70, x1=930, n=7, amp=16),
             waves(1050, 120, 880, amp=12, n=6, sw=SWD)]
    sky = [sun(830, 170, 55), cloud(200, 170, 0.8), cloud(760, 380, 0.5),
           Ln("M370,130 Q385,115 400,130 M600,90 Q615,75 630,90", sw=SWD - 1)]
    return page(sky + [rock_, rock_lines, tail, body, belly] + flippers + head + ball + water)


ITEMS = [
    ("Whale Says Hi", whale),
    ("Dolphin Jumps the Waves", dolphin),
    ("Octopus Waves Hello", octopus),
    ("Turtle Swims Along", turtle),
    ("Crab on the Beach", crab),
    ("Seahorse in the Seaweed", seahorse),
    ("Starfish and Seashells", starfish),
    ("Puffer Fish Puffs Up", pufferfish),
    ("Jellyfish Dance", jellyfish),
    ("Seal Plays with a Ball", seal),
]

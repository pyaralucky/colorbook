"""Bug Friends Fun (10) - scenes mixing the shared bug characters.

Built from the shared bug_common characters (ladybird, bee, butterfly_c,
caterpillar, snail, daisy) plus girl() for the child pages.
"""
import math
from lib import *
from books.bugs.bug_common import *


# ------------------------------------------------------------------ helpers

def ant(x, y, s=1.0, flip=False, crumb=False, eyes="open"):
    """Side-on ant facing right, base y=0, ~260 wide x 190 tall."""
    p = []
    for lx in (-30, 5, 40):
        p.append(Ln(f"M{lx},-62 Q{lx - 28},-34 {lx - 40},0", sw=SWD))
        p.append(Ln(f"M{lx},-62 Q{lx + 22},-34 {lx + 32},0", sw=SWD))
    p.append(antenna(78, -132, 58, -188, bend=-18))
    p.append(antenna(102, -134, 132, -184, bend=16))
    p.append(E(-92, -72, 62, 46))
    p.append(E(8, -72, 34, 25))
    p.append(C(88, -92, 50))
    p.append(bug_face(96, -94, 0.55, eyes=eyes))
    if crumb:
        p.append(P("M128,-112 L178,-124 L194,-80 L150,-62 L130,-80 Z", sw=SWD))
    return G(p, x, y, s, flip=flip)


def frog(x, y, s=1.0, eyes="open"):
    """Chubby sitting frog, base y=0, ~320 wide x 270 tall."""
    p = [E(-128, -42, 54, 42), E(128, -42, 54, 42),
         C(-72, -212, 52), C(72, -212, 52),
         E(0, -112, 152, 110),
         E(0, -78, 92, 66, sw=SWD),
         E(-62, -6, 42, 17), E(62, -6, 42, 17)]
    if eyes == "open":
        p += [eye(-72, -222, 1.1), eye(72, -222, 1.1)]
    else:
        p += [sleepy_eye(-72, -220, 1.1), sleepy_eye(72, -220, 1.1)]
    p += [Ln("M-82,-150 Q0,-102 82,-150", sw=SWD + 1), cheek(-108, -146), cheek(108, -146)]
    return G(p, x, y, s)


def dragonfly(x, y, s=1.0, rot=0):
    """Top-view dragonfly, head up, centre of wings at (x, y)."""
    p = [E(-78, -24, 100, 30, rot=-12), E(78, -24, 100, 30, rot=12),
         E(-70, 22, 88, 26, rot=12), E(70, 22, 88, 26, rot=-12),
         Ln("M-150,-30 L-20,-10 M150,-30 L20,-10 M-140,32 L-20,14 M140,32 L20,14", sw=SWD - 4),
         tube("M0,10 L0,240", 26),
         E(0, 0, 26, 38),
         C(0, -62, 42),
         bug_face(0, -62, 0.45)]
    return G(p, x, y, s, rot=rot)


def dragonfly_side(x, y, s=1.0, flip=False):
    """Side-view dragonfly flying level, head to the right, ~360 wide."""
    p = [E(-60, -78, 125, 42, rot=-38), E(-10, -70, 125, 40, rot=-12),
         tube("M-270,6 L0,0", 24),
         E(10, 0, 44, 30),
         C(78, -8, 44),
         antenna(68, -48, 52, -86, bend=-10, knob=9), antenna(92, -48, 110, -84, bend=10, knob=9),
         bug_face(88, -10, 0.45)]
    return G(p, x, y, s, flip=flip)


def drop(x, y, s=1.0):
    """Raindrop, centre (x, y)."""
    return P(f"M{x},{y - 34*s} Q{x + 6*s},{y - 16*s} {x + 18*s},{y + 2*s} "
             f"A{18*s},{18*s} 0 1,1 {x - 18*s},{y + 2*s} Q{x - 6*s},{y - 16*s} {x},{y - 34*s} Z", sw=SWD)


def note(x, y, s=1.0):
    """Music note, note-head centre at (x, y)."""
    return (Ln(f"M{x + 17*s},{y - 4*s} L{x + 17*s},{y - 78*s}", sw=SWD) +
            Ln(f"M{x + 17*s},{y - 78*s} Q{x + 50*s},{y - 64*s} {x + 46*s},{y - 34*s}", sw=SWD) +
            E(x, y, 21*s, 15*s, rot=-22, sw=SWD))


def double_note(x, y, s=1.0):
    return (Ln(f"M{x + 17*s},{y - 4*s} L{x + 17*s},{y - 80*s} L{x + 87*s},{y - 96*s} L{x + 87*s},{y - 20*s}", sw=SWD) +
            Ln(f"M{x + 17*s},{y - 58*s} L{x + 87*s},{y - 74*s}", sw=SWD) +
            E(x, y, 21*s, 15*s, rot=-22, sw=SWD) + E(x + 70*s, y - 16*s, 21*s, 15*s, rot=-22, sw=SWD))


def cup(x, y, s=1.0):
    """Teacup on a saucer, saucer centre (x, y)."""
    return G([E(0, 0, 54, 13, sw=SWD),
              Ln("M30,-50 Q66,-48 34,-18", sw=SW),
              P("M-36,-62 L36,-62 Q32,-10 0,-8 Q-32,-10 -36,-62 Z", sw=SWD),
              E(0, -62, 36, 9, sw=SWD),
              heart(0, -34, 0.35, sw=SWD - 3)], x, y, s)


def zz(x, y, s=1.0):
    """Sleepy zig-zag (drawn shape, not a letter)."""
    return "".join(Ln(f"M{x + dx*s},{y + dy*s} l{w*s},0 l{-w*s},{w*s} l{w*s},0", sw=SWD - 1)
                   for dx, dy, w in ((0, 0, 26), (36, -46, 20), (64, -84, 15)))


def bunting(x0, x1, y0, sag, n=9):
    out = [Ln(f"M{x0},{y0} Q{(x0 + x1)/2},{y0 + 2*sag} {x1},{y0}", sw=SWD)]
    for i in range(n):
        t = (i + 0.5) / n
        bx = (1 - t)**2 * x0 + 2*(1 - t)*t*(x0 + x1)/2 + t*t*x1
        by = (1 - t)**2 * y0 + 2*(1 - t)*t*(y0 + 2*sag) + t*t*y0
        out.append(P(f"M{bx - 30},{by} L{bx + 30},{by} L{bx},{by + 60} Z", sw=SWD))
    return "".join(out)


def wavy(y, x0=40, x1=960, amp=16):
    return Ln(f"M{x0},{y} Q{x0 + (x1-x0)*0.25},{y - amp} {(x0 + x1)/2},{y} T{x1},{y}", sw=SW)


# ------------------------------------------------------------------ pages

def bug_hotel():
    it = [wavy(990, 40, 960, 18)]
    it += [R(335, 880, 30, 112), R(635, 880, 30, 112)]
    it.append(P("M268,402 L500,196 L732,402 Z"))
    it.append(C(500, 320, 34) + C(500, 320, 14, sw=SWD))
    it.append(R(298, 392, 404, 498, rx=12))
    cells = [(318, 410), (508, 410), (318, 570), (508, 570), (318, 730), (508, 730)]
    for cx, cy in cells:
        it.append(R(cx, cy, 174, 144, rx=8, sw=SWD))
    # logs
    x0, y0 = cells[0]
    for lx, ly, r in ((48, 46, 34), (122, 50, 30), (86, 108, 30)):
        it.append(C(x0 + lx, y0 + ly, r, sw=SWD) + C(x0 + lx, y0 + ly, r * 0.5, sw=SWD - 3) + Dot(x0 + lx, y0 + ly, 4))
    # pine cones
    x0, y0 = cells[1]
    for px, py, rot in ((52, 74, -25), (124, 74, 25)):
        cone = [E(0, 0, 30, 54, sw=SWD)]
        for k in range(-36, 46, 18):
            cone.append(Ln(f"M-22,{k} Q0,{k + 14} 22,{k}", sw=SWD - 3))
        it.append(G(cone, x0 + px, y0 + py, 1, rot=rot))
    # bamboo canes
    x0, y0 = cells[2]
    for bx in (36, 87, 138):
        for by in (40, 104):
            it.append(C(x0 + bx, y0 + by, 22, sw=SWD) + C(x0 + bx, y0 + by, 10, sw=SWD - 3))
    # brick with holes
    x0, y0 = cells[3]
    it.append(R(x0 + 18, y0 + 26, 138, 92, rx=6, sw=SWD))
    for hx in (52, 87, 122):
        it.append(C(x0 + hx, y0 + 72, 13, sw=SWD - 2))
    # sticks
    x0, y0 = cells[4]
    for k, sy in enumerate((30, 62, 94, 122)):
        it.append(tube(f"M{x0 + 16 + 8*(k % 2)},{y0 + sy} L{x0 + 158 - 8*(k % 2)},{y0 + sy}", 16))
    # leaves
    x0, y0 = cells[5]
    it += [leaf(x0 + 52, y0 + 130, 1.25, rot=-30), leaf(x0 + 118, y0 + 132, 1.25, rot=28), leaf(x0 + 86, y0 + 136, 1.1)]
    # friends
    it.append(G(ladybird(0, 0, 0.6), 640, 335, 1, rot=41))
    it.append(bee(170, 360, 0.55))
    it.append(butterfly_c(840, 330, 0.42, rot=14))
    it.append(snail(160, 995, 0.88))
    it.append(daisy(820, 995, 0.62, stem=210) + daisy(915, 995, 0.42, stem=200))
    it.append(grass(270, 985, 0.8) + grass(720, 985, 0.8))
    return page(it)


def tea_party():
    it = [bunting(60, 940, 110, 55)]
    it.append(Ln("M40,1062 Q500,1040 960,1062", sw=SW))
    it += [R(232, 880, 30, 120), R(738, 880, 30, 120)]
    it.append(P("M178,700 L150,900 Q240,930 330,900 Q420,930 500,900 Q580,930 670,900 Q760,930 850,900 L822,700 Z"))
    it.append(E(500, 700, 330, 64))
    # teapot
    it.append(P("M590,600 Q650,590 660,540 Q640,560 600,568 Z", sw=SWD))
    it.append(Ln("M412,560 Q362,575 412,640", sw=SW + 6) + Ln("M412,560 Q362,575 412,640", sw=SW - 6).replace(INK, PAPER))
    it.append(P("M410,690 Q395,560 500,540 Q605,560 590,690 Q500,705 410,690 Z"))
    it.append(E(500, 545, 66, 14, sw=SWD) + C(500, 522, 16, sw=SWD))
    it.append(heart(500, 620, 0.9, sw=SWD - 2))
    # cups and cupcake
    it.append(cup(300, 715, 1.0) + cup(705, 715, 1.0))
    it.append(G([P("M-40,0 L-30,-55 L30,-55 L40,0 Z", sw=SWD),
                 Ln("M-15,-52 L-12,-2 M0,-55 L0,-2 M15,-52 L12,-2", sw=SWD - 4),
                 P("M-44,-55 Q-50,-95 -10,-98 Q0,-125 20,-100 Q52,-98 44,-55 Z", sw=SWD),
                 C(4, -118, 11, sw=SWD - 2)], 405, 745, 0.75))
    # guests
    it.append(butterfly_c(500, 465, 0.6))
    it.append(ladybird(185, 1062, 0.85))
    it.append(bee(845, 560, 0.66, flip=True))
    it.append(snail(815, 1062, 0.85, flip=True))
    return page(it)


def picnic():
    it = [sun(860, 150, 55), cloud(470, 130, 0.9)]
    it.append(Ln("M40,760 Q500,730 960,760", sw=SW))
    it.append(tree(150, 790, 1.1))
    it.append(P("M270,780 L790,780 L930,1010 L130,1010 Z"))
    for k in range(1, 6):
        t = k / 6
        it.append(Ln(f"M{270 + 520*t},780 L{130 + 800*t},1010", sw=SWD - 3))
    for yy in (835, 900, 960):
        f = (yy - 780) / 230
        it.append(Ln(f"M{270 - 140*f},{yy} L{790 + 140*f},{yy}", sw=SWD - 3))
    it.append(girl(470, 900, 0.75, hair="pigtails", arms="wave"))
    # basket
    it.append(Ln("M640,860 Q700,770 760,860", sw=SW + 4))
    it.append(P("M625,860 L775,860 L758,950 L642,950 Z"))
    it.append(Ln("M632,890 L768,890 M638,920 L762,920", sw=SWD - 3))
    # sandwich + apple
    it.append(P("M215,965 L335,965 L270,895 Z") + Ln("M230,950 L320,950", sw=SWD - 3))
    it.append(C(380, 950, 34) + leaf(386, 918, 0.45, rot=30))
    # ants with crumbs
    it.append(Ln("M40,1080 Q500,1060 960,1080", sw=SW))
    it.append(ant(870, 1078, 0.48, flip=True, crumb=True) + ant(690, 1074, 0.48, flip=True, crumb=True) +
              ant(510, 1072, 0.48, flip=True))
    it.append(grass(950, 1075, 0.6) + grass(90, 1075, 0.6))
    return page(it)


def explorer():
    hat = (P("M-120,-60 Q-110,-170 0,-175 Q110,-170 120,-60 Z") + E(0, -62, 168, 30) +
           Ln("M-112,-88 Q0,-70 112,-88", sw=SWD))
    it = [Ln("M40,1000 Q500,975 960,1000", sw=SW)]
    it.append(big_leaf(760, 1000, 0.9, rot=48))
    it.append(ladybird(790, 915, 0.16, flip=True))
    it.append(daisy(880, 1000, 0.5, stem=240) + daisy(120, 1000, 0.5, stem=200))
    it.append(girl(290, 1000, 0.85, hair="bun", arms="wave", extra_head=hat))
    # magnifying glass from her raised hand
    it.append(tube("M412,745 L478,690", 26))
    it.append(C(565, 615, 116))
    it.append(C(565, 615, 92, sw=SWD))
    it.append(ladybird(545, 668, 0.42, flip=True))
    it.append(Ln("M500,560 Q520,535 548,528", sw=SWD - 2))
    it.append(butterfly_c(860, 300, 0.38, rot=-12) + bee(170, 260, 0.38))
    it.append(grass(450, 995, 0.7) + grass(640, 995, 0.7))
    return page(it)


def flower_garden():
    it = [sun(140, 150, 50)]
    it.append(Ln("M40,1040 Q500,1015 960,1040", sw=SW))
    it.append(daisy(240, 1040, 0.85, stem=470, petals=8) + daisy(520, 1040, 1.0, stem=560, petals=10) +
              daisy(800, 1040, 0.85, stem=390, petals=7))
    it.append(tulip(380, 900, 1.0) + tulip(660, 920, 0.9) + tulip(920, 930, 0.8))
    it.append(bee(345, 400, 0.4))
    it.append(butterfly_c(805, 410, 0.4))
    it.append(ladybird(545, 1132, 0.45))
    it.append(caterpillar(300, 1132, 0.78, n=4))
    it.append(snail(845, 1132, 0.72, flip=True))
    it.append(grass(70, 1035, 0.6) + grass(960, 1035, 0.6))
    return page(it)


def rainy_day():
    it = [cloud(230, 140, 1.4), cloud(680, 110, 1.6)]
    for dx, dy in ((120, 300), (240, 380), (390, 290), (560, 300), (720, 320), (860, 280), (90, 520),
                   (900, 520), (140, 720), (870, 720), (310, 230), (800, 430)):
        it.append(drop(dx, dy, 1.0))
    it.append(Ln("M40,1000 Q500,980 960,1000", sw=SW))
    it.append(E(150, 1050, 90, 18, sw=SWD) + E(830, 1060, 110, 20, sw=SWD))
    it.append(P("M440,1000 Q425,820 455,700 L560,700 Q590,820 575,1000 Z"))
    it.append(P("M180,720 Q195,420 505,398 Q815,420 830,720 Q505,780 180,720 Z"))
    for sx, sy, r in ((330, 560, 42), (500, 480, 34), (660, 570, 46), (420, 650, 24), (600, 660, 22), (250, 660, 20)):
        it.append(C(sx, sy, r, sw=SWD))
    it.append(ladybird(300, 1000, 0.38))
    it.append(caterpillar(560, 1000, 0.36, n=4, flip=True))
    it.append(snail(720, 1000, 0.4, flip=True))
    return page(it)


def ant_tunnels():
    it = [sun(860, 120, 48)]
    it.append(P("M410,330 Q500,215 590,330 Z"))
    it.append(Ln("M40,330 L960,330", sw=SW))
    it.append(daisy(150, 330, 0.45, stem=200) + tulip(300, 260, 0.8) + grass(700, 325, 0.7) + grass(820, 325, 0.7))
    # tunnels (outline + fill), then chambers, then inner fill again to open the joins
    paths = ["M500,300 Q480,420 300,520", "M470,420 Q600,480 700,600", "M300,560 Q340,720 450,850",
             "M690,640 Q780,780 780,920", "M450,860 Q600,900 760,930"]
    for d in paths:
        it.append(tube(d, 62))
    rooms = [(250, 560, 130, 70), (720, 610, 130, 70), (450, 870, 150, 78), (790, 940, 120, 64)]
    for rx_, ry_, a, b in rooms:
        it.append(E(rx_, ry_, a, b))
    for d in paths:
        it.append(Ln(d, sw=62).replace(INK, PAPER))
    for rx_, ry_, a, b in rooms:
        it.append(E(rx_, ry_, a - 12, b - 12, fill=PAPER, sw=0))
    # room contents
    for ex, ey in ((205, 590), (250, 595), (295, 590), (228, 555), (272, 555)):
        it.append(E(ex, ey, 18, 24, sw=SWD))
    for lx, rot in ((690, -30), (750, 25)):
        it.append(leaf(lx, 650, 0.8, rot=rot))
    it.append(C(800, 960, 16, sw=SWD) + C(770, 962, 12, sw=SWD) + C(815, 935, 10, sw=SWD))
    it.append(ant(450, 920, 0.36, eyes="sleep"))
    it.append(ant(400, 440, 0.26, flip=True) + ant(610, 520, 0.26) + ant(780, 800, 0.26))
    # pebbles and roots in the soil
    for px, py, r in ((120, 420, 18), (880, 470, 22), (110, 820, 26), (600, 760, 16), (900, 1050, 20),
                      (200, 1030, 24), (620, 1060, 14)):
        it.append(E(px, py, r * 1.4, r, sw=SWD))
    it.append(Ln("M160,335 Q150,380 175,420 M160,370 Q130,390 120,380", sw=SWD - 2))
    it.append(Ln("M40,1110 L960,1110", sw=0.1))
    return page(it)


def pond_life():
    it = [sun(850, 150, 52), cloud(260, 150, 1.0)]
    it.append(Ln("M40,650 Q500,620 960,650", sw=SW))
    # reeds
    for rx_, h in ((110, 330), (160, 280), (870, 340), (920, 290)):
        it.append(tube(f"M{rx_},700 L{rx_},{700 - h}", 12))
        it.append(E(rx_, 700 - h + 50, 20, 48, sw=SWD))
    it.append(P("M180,620 Q140,600 150,700 L170,700 Z", sw=SWD))
    it.append(E(500, 850, 450, 200))
    for rx_, ry_, w in ((250, 760, 60), (720, 760, 70), (400, 980, 80), (780, 960, 60)):
        it.append(Ln(f"M{rx_ - w},{ry_} Q{rx_},{ry_ + 14} {rx_ + w},{ry_}", sw=SWD - 3))
    def pad(px, py, rx, ry, ang=-90):
        a1, a2 = math.radians(ang + 16), math.radians(ang - 16)
        return P(f"M{px},{py} L{px + rx*math.cos(a1):.1f},{py + ry*math.sin(a1):.1f} "
                 f"A{rx},{ry} 0 1,1 {px + rx*math.cos(a2):.1f},{py + ry*math.sin(a2):.1f} Z")
    it.append(pad(500, 905, 200, 80, -90))
    it.append(frog(500, 920, 0.62))
    it.append(pad(215, 870, 110, 44, -60) + pad(800, 880, 120, 48, -120))
    # lotus on the left pad
    it.append(G([E(-40, -20, 22, 46, rot=-35, sw=SWD), E(40, -20, 22, 46, rot=35, sw=SWD),
                 E(0, -36, 24, 54, sw=SWD), E(0, 4, 60, 16, sw=SWD)], 210, 850))
    it.append(snail(810, 885, 0.24, flip=True))
    it.append(dragonfly_side(620, 430, 1.0))
    it.append(butterfly_c(230, 450, 0.36, rot=-10))
    return page(it)


def bug_band():
    it = [double_note(140, 260, 1.0), note(820, 220, 1.0), note(470, 170, 0.9), double_note(640, 320, 0.8),
          note(280, 420, 0.8)]
    # stage
    it.append(R(60, 930, 880, 90, rx=10))
    for px in (260, 470, 690):
        it.append(Ln(f"M{px},940 L{px},1010", sw=SWD - 3))
    # singing caterpillar
    it.append(caterpillar(170, 930, 0.55, n=3))
    # ladybird drummer and the drum
    it.append(ladybird(400, 925, 0.55))
    it.append(E(690, 800, 140, 38) + P("M550,800 L550,925 Q690,965 830,925 L830,800 Q690,840 550,800 Z"))
    it.append(Ln("M560,835 L620,925 L690,838 L760,926 L820,835", sw=SWD - 2))
    it.append(Ln("M548,848 L640,790 M554,878 L730,800", sw=SW))
    it.append(C(640, 790, 14, sw=SWD) + C(730, 800, 14, sw=SWD))
    # bee with a trumpet
    it.append(tube("M555,488 L660,470", 18))
    it.append(P("M650,450 L725,418 Q742,470 725,522 L650,494 Z", sw=SWD))
    it.append(bee(420, 565, 0.6))
    it.append(butterfly_c(850, 640, 0.4, rot=10))
    return page(it)


def goodnight():
    it = [moon(160, 160, 80)]
    for sx, sy, r in ((360, 110, 22), (540, 190, 16), (700, 100, 24), (880, 210, 18), (300, 300, 14), (820, 360, 14)):
        it.append(star(sx, sy, r))
    # branch with leaves
    it.append(tube("M30,560 Q400,470 960,600", 34))
    for lx, ly, rot in ((200, 540, -150), (380, 505, 150), (560, 520, -160), (760, 560, 160), (300, 500, -20),
                        (650, 520, 20)):
        it.append(big_leaf(lx, ly, 0.55, rot=rot))
    it.append(ladybird(320, 508, 0.6, eyes="closed"))
    it.append(caterpillar(760, 575, 0.6, n=4, eyes="closed", flip=True))
    it.append(zz(450, 300, 1.0) + zz(560, 360, 0.9))
    # ground: mushroom, snail, sleepy butterfly on a flower
    it.append(Ln("M40,1020 Q500,995 960,1020", sw=SW))
    it.append(mushroom(840, 1015, 1.4))
    it.append(snail(230, 1020, 0.75, eyes="closed"))
    it.append(daisy(600, 1015, 0.75, stem=230))
    it.append(butterfly_c(600, 830, 0.45, eyes="sleep"))
    it.append(zz(410, 800, 0.9))
    it.append(grass(450, 1012, 0.7) + grass(720, 1012, 0.7))
    return page(it)


ITEMS = [
    ("Bug Hotel in the Garden", bug_hotel, "A bug hotel gives insects a cosy place to stay."),
    ("Tea Party With Bug Friends", tea_party, "Ladybirds, bees and butterflies love a party!"),
    ("Picnic Visitors", picnic, "Ants always find the crumbs at a picnic."),
    ("Explorer With a Magnifying Glass", explorer, "A magnifying glass makes tiny bugs look big."),
    ("Flower Garden Friends", flower_garden, "Flowers give bugs food and a place to rest."),
    ("Rainy Day Under a Mushroom", rainy_day, "Some bugs shelter under mushrooms when it rains."),
    ("Underground Ant Tunnels", ant_tunnels, "Ants dig long tunnels and rooms under the ground."),
    ("Pond Life", pond_life, "Ponds are busy homes for frogs, dragonflies and water bugs."),
    ("Music Band of Bugs", bug_band, "Crickets, bees and cicadas all make buzzy, chirpy sounds."),
    ("Goodnight, Little Bugs", goodnight, "Many bugs rest on leaves when the sun goes down."),
]

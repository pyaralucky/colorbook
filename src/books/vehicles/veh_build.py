"""Construction and Farm (10) - chunky side-view work vehicles, each with an
animal driver in the cab. Black outlines on white only, no text."""
import math
from lib import *
from veh_common import *


# ================================================================ helpers

def tube(d, w):
    """Outlined tube along a path (rounded ends): arms, booms, pipes."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def cab_window(x, y, w, h, kind, hat=None, rx=22):
    """Window with an animal driver peeking out."""
    s = min(w / 150, h / 150)
    return window(x, y, w, h, rx=rx) + driver(kind, x + w/2, y + h/2 + 10*s, s, hat=hat)


def tracks(x, y, w, h=110):
    """Crawler track: outer belt, inner road wheels and tread marks."""
    r = h / 2
    out = [R(x, y, w, h, rx=r)]
    out.append(R(x + 16, y + 16, w - 32, h - 32, rx=r - 16, sw=SWD))
    n = max(3, int((w - 2*r) // 95) + 2)
    for i in range(n):
        cx = x + r + i * (w - 2*r) / (n - 1)
        out.append(C(cx, y + r, r - 30, sw=SWD))
        out.append(C(cx, y + r, 8, sw=SWD - 3))
    # tread lugs on top edge
    for i in range(int(w // 60)):
        tx = x + 40 + i * 60
        if tx < x + w - 40:
            out.append(Ln(f"M{tx},{y} L{tx},{y + 14}", sw=SWD - 2))
    return "".join(out)


def cone(x, y, s=1.0):
    return G([P("M-26,0 L-8,-110 L8,-110 L26,0 Z"),
              Ln("M-16,-40 L16,-40 M-12,-70 L12,-70", sw=SWD),
              R(-48, -12, 96, 20, rx=6)], x, y, s)


def rock_pile(x, y, s=1.0):
    return G([P("M-70,0 Q-70,-50 -30,-56 Q-10,-80 20,-60 Q60,-62 66,-20 L70,0 Z"),
              Ln("M-30,-56 Q-20,-30 -36,0 M20,-60 Q14,-30 28,0", sw=SWD - 2)], x, y, s)


def mound(x, y, w, h, dots=True):
    """Dirt / sand mound (base centre x, y) with a few pebble dots."""
    out = [P(f"M{x - w/2},{y} Q{x - w/4},{y - h*1.2} {x},{y - h} Q{x + w/4},{y - h*1.15} {x + w/2},{y} Z")]
    if dots:
        for dx, dy in ((-0.25, 0.35), (0.05, 0.6), (0.22, 0.3), (-0.05, 0.25), (0.3, 0.7), (-0.32, 0.75)):
            out.append(C(x + dx*w, y - dy*h, 7, sw=SWD - 3))
    return "".join(out)


def wheat(x, y, s=1.0):
    """Ear of wheat: stalk plus grain ovals."""
    out = [Ln("M0,0 L0,-150", sw=SWD - 1)]
    for i in range(4):
        yy = -110 - i * 22
        out.append(E(-12, yy, 9, 15, rot=-25, sw=SWD - 3))
        out.append(E(12, yy, 9, 15, rot=25, sw=SWD - 3))
    out.append(E(0, -200, 8, 14, sw=SWD - 3))
    return G(out, x, y, s)


def lattice(x1, y1, x2, y2, w=34, n=9):
    """Lattice crane boom between two points."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy * w, ux * w
    a1 = (x1 + px, y1 + py); a2 = (x2 + px*0.6, y2 + py*0.6)
    b1 = (x1 - px, y1 - py); b2 = (x2 - px*0.6, y2 - py*0.6)
    out = [P(f"M{a1[0]:.1f},{a1[1]:.1f} L{a2[0]:.1f},{a2[1]:.1f} L{b2[0]:.1f},{b2[1]:.1f} L{b1[0]:.1f},{b1[1]:.1f} Z")]
    pts = []
    for i in range(n + 1):
        t = i / n
        wf = 1 - 0.4 * t
        cx, cy = x1 + dx*t, y1 + dy*t
        side = 1 if i % 2 == 0 else -1
        pts.append((cx + px*wf*side, cy + py*wf*side))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    out.append(Ln(d, sw=SWD - 1))
    return "".join(out)


def bucket(x, y, s=1.0, rot=0, flip=False):
    """Digger/loader bucket opening to the left, with teeth; pivot at (0,0)."""
    return G([P("M0,0 Q40,40 30,110 Q20,150 -40,150 L-100,140 Q-60,90 -40,30 Q-20,0 0,0 Z"),
              Ln("M-20,10 Q10,60 -10,140", sw=SWD - 2),
              P("M-100,140 L-120,150 L-96,158 Z", sw=SWD - 3),
              P("M-72,147 L-90,160 L-66,162 Z", sw=SWD - 3),
              P("M-44,150 L-60,166 L-36,164 Z", sw=SWD - 3),
              C(0, 0, 14, sw=SWD)], x, y, s, rot=rot, flip=flip)


def exhaust(x, y, h=90):
    return R(x, y - h, 26, h, rx=6) + puff(x - 10, y - h - 40, 0.9)


def scene(ground_y=860, sun_xy=(870, 150), cloud_xy=(210, 170)):
    return [sun(sun_xy[0], sun_xy[1], 55), cloud(cloud_xy[0], cloud_xy[1], 0.9), ground(ground_y, 30, 970, 8)]


def foreground(kind="site", y=990, skip=()):
    """Row of small details below the ground line so the scene fills the page."""
    out = []
    xs = [90, 230, 380, 520, 660, 800, 920]
    for i, x in enumerate(xs):
        if any(a <= x <= b for a, b in skip):
            continue
        if kind == "farm":
            out.append(flower(x, y, 0.55) if i % 2 == 0 else grass(x, y - 10, 1.1))
        else:
            if i % 3 == 0:
                out.append(rock(x, y, 0.45))
            elif i % 3 == 1:
                out.append(grass(x, y - 10, 1.1))
            else:
                out.append(E(x, y - 20, 24, 14, sw=SWD) + E(x + 40, y - 8, 16, 10, sw=SWD - 2))
    return out


# ================================================================ vehicles

def digger():
    """Excavator on tracks digging a hole, boom and arm raised."""
    items = [sun(150, 150, 50), cloud(490, 160, 0.8),
             Ln("M30,860 L720,860", sw=SW), Ln("M880,860 L970,860", sw=SW)]
    # hole + dirt pile on the right
    items.append(P("M720,860 Q800,980 880,860 Z"))
    items.append(mound(935, 860, 110, 60))
    # boom + arm (behind body)
    items += [tube("M520,620 Q600,380 720,330", 70),
              tube("M720,330 Q800,440 810,680", 52),
              tube("M560,560 L680,400", 22),          # hydraulic ram
              C(720, 330, 22, sw=SWD)]
    items.append(bucket(810, 680, 0.9, rot=-20, flip=True))
    # tracks
    items.append(tracks(150, 750, 480, 115))
    # turret / engine
    items += [R(170, 600, 440, 160, rx=30),
              Ln("M400,640 L560,640 M400,670 L560,670 M400,700 L560,700", sw=SWD - 2),
              exhaust(520, 600, 70)]
    # cab
    items += [R(180, 380, 210, 260, rx=34), cab_window(205, 405, 160, 140, "bear", "helmet"),
              Ln("M200,585 L370,585", sw=SWD - 2)]
    items += foreground("site", skip=((690, 900),))
    return page(items)


def bulldozer():
    """Bulldozer pushing a pile of dirt with its blade."""
    items = scene(860, (870, 150), (260, 200))
    items.append(rock_pile(900, 860, 0.8))
    # dirt in front of blade
    items.append(mound(110, 860, 200, 110))
    # blade arms
    items += [tube("M260,700 L380,720", 34), tube("M250,780 L380,790", 30)]
    # blade
    items.append(P("M170,560 Q250,560 260,580 Q230,720 270,860 L150,870 Q120,720 170,560 Z"))
    items.append(Ln("M190,600 Q170,720 190,840", sw=SWD - 2))
    # tracks
    items.append(tracks(300, 750, 560, 115))
    # body + engine hood
    items += [R(320, 600, 520, 160, rx=30),
              R(340, 520, 230, 100, rx=20),
              Ln("M370,560 L540,560", sw=SWD - 2), Ln("M370,590 L540,590", sw=SWD - 2),
              exhaust(400, 520, 80)]
    # cab
    items += [R(590, 360, 230, 260, rx=34),
              cab_window(615, 385, 180, 150, "panda", "helmet"),
              Ln("M610,570 L800,570", sw=SWD - 2)]
    items += foreground()
    return page(items)


def dump_truck():
    """Dump truck tipping its bed so rocks tumble out the back."""
    items = scene(860)
    # rocks spilling out + pile
    items += [rock_pile(120, 860, 1.1), C(175, 680, 26), C(215, 740, 22), C(150, 760, 18)]
    # piston (behind bed)
    items.append(tube("M470,740 L420,560", 30))
    # tipped bed (rotated about the back hinge)
    bed = [P("M0,0 L470,0 L470,-190 L-40,-210 Z"),
           Ln("M60,-30 L60,-180 M180,-30 L180,-185 M300,-30 L300,-188 M420,-30 L420,-190", sw=SWD - 2),
           C(60, -235, 34), C(130, -245, 40), C(210, -232, 32), C(290, -242, 38), C(370, -230, 30)]
    items.append(G(bed, 250, 730, 1.0, rot=-24))
    # chassis
    items.append(R(230, 710, 600, 60, rx=20))
    # cab
    items += [P("M600,720 L600,470 Q600,440 630,440 L770,440 Q820,440 840,500 L870,620 Q880,720 860,720 Z"),
              cab_window(625, 465, 160, 140, "dog", "helmet", rx=20),
              headlight(855, 655, 18), R(840, 690, 50, 30, rx=8, sw=SWD)]
    # wheels
    items += [wheel(330, 790, 78), wheel(500, 790, 78), wheel(760, 790, 78)]
    items += foreground()
    return page(items)


def cement_mixer():
    """Cement mixer truck with a big striped spinning drum."""
    items = scene(860)
    items += [cone(110, 860, 0.9), cone(930, 860, 0.8)]
    # chute at back
    items.append(P("M150,600 L60,700 L90,715 L180,620 Z"))
    # drum stands
    items += [R(250, 560, 40, 170, rx=8), R(560, 560, 40, 170, rx=8)]
    # drum: tilted barrel with spiral stripes
    rx, ry = 230, 140
    drum = [E(0, 0, rx, ry)]
    for xc in (-150, -60, 30, 120):
        xt, xb = xc - 30, xc + 30
        yt = -ry * math.sqrt(max(0, 1 - (xt / rx) ** 2))
        yb = ry * math.sqrt(max(0, 1 - (xb / rx) ** 2))
        drum.append(Ln(f"M{xt},{yt:.1f} Q{xc + 25},{0} {xb},{yb:.1f}", sw=SW))
    drum.append(E(-rx + 12, 0, 26, 70, sw=SWD))      # opening at the back
    items.append(G(drum, 420, 520, 1.0, rot=-14))
    # chassis
    items.append(R(150, 710, 700, 60, rx=20))
    # cab
    items += [P("M650,720 L650,470 Q650,440 680,440 L790,440 Q840,440 855,500 L880,620 Q890,720 870,720 Z"),
              cab_window(672, 465, 150, 140, "cat", rx=20),
              headlight(865, 655, 18)]
    # wheels
    items += [wheel(270, 790, 72), wheel(430, 790, 72), wheel(770, 790, 72)]
    items += foreground()
    return page(items)


def crane():
    """Mobile crane truck lifting a crate on its hook."""
    items = [sun(170, 160, 50), cloud(420, 130, 0.75), ground(860, 30, 970, 8)]
    # boom
    items.append(lattice(470, 540, 860, 170, w=34, n=10))
    items.append(C(860, 170, 22, sw=SWD))
    # cable + hook + crate
    items += [Ln("M860,190 L860,470", sw=SWD),
              Ln("M860,470 Q860,520 835,515", sw=SW),
              Ln("M860,520 L790,580 M860,520 L930,580", sw=SWD),
              R(770, 575, 180, 140, rx=12),
              Ln("M770,622 L950,622 M770,668 L950,668", sw=SWD - 2),
              C(860, 470, 12, sw=SWD)]
    # outrigger legs
    items += [R(165, 740, 26, 110, rx=6), R(165, 840, 60, 20, rx=6),
              R(640, 740, 26, 110, rx=6), R(620, 840, 60, 20, rx=6)]
    # truck chassis
    items.append(R(140, 690, 590, 70, rx=20))
    # crane house with operator
    items += [R(330, 470, 250, 220, rx=28),
              cab_window(355, 495, 150, 140, "monkey", "helmet"),
              C(470, 540, 26, sw=SWD)]
    # front cab
    items += [P("M140,700 L140,560 Q140,530 170,530 L290,530 Q320,530 320,560 L320,700 Z"),
              window(165, 555, 130, 100, rx=18),
              headlight(160, 680, 14)]
    # wheels
    items += [wheel(230, 800, 64), wheel(420, 800, 64), wheel(580, 800, 64)]
    items += foreground()
    return page(items)


def road_roller():
    """Road roller with a big front drum, smoothing a fresh road."""
    items = [sun(150, 160, 50), cloud(420, 170, 0.8)]
    items.append(road(850, 30, 970))
    # canopy posts + roof
    items += [R(540, 350, 22, 260, rx=6), R(760, 350, 22, 260, rx=6),
              R(510, 320, 300, 50, rx=20)]
    # seat back + driver
    items += [R(690, 450, 60, 150, rx=20),
              driver("mouse", 640, 500, 0.85)]
    # body
    items += [P("M300,600 L860,600 Q890,600 890,640 L890,760 L300,760 Z"),
              R(560, 650, 200, 70, rx=16, sw=SWD),
              Ln("M590,670 L730,670 M590,700 L730,700", sw=SWD - 3),
              exhaust(820, 600, 60)]
    # front yoke + drum
    items += [P("M330,600 L190,600 Q150,600 150,650 L150,700 L230,700 Z"),
              C(230, 730, 125), C(230, 730, 85, sw=SWD), C(230, 730, 22, sw=SWD)]
    # back wheel
    items.append(wheel(770, 760, 92))
    items += foreground("site", y=1010)
    return page(items)


def tractor():
    """Farm tractor with a giant back wheel, out in the field."""
    items = [sun(130, 150, 55), cloud(620, 170, 0.8)]
    # fence behind
    for fx in (60, 200, 760, 900):
        items.append(R(fx, 680, 26, 220, rx=6))
    items += [R(40, 720, 220, 24, rx=8), R(40, 800, 220, 24, rx=8),
              R(740, 720, 220, 24, rx=8), R(740, 800, 220, 24, rx=8)]
    items.append(ground(900, 30, 970, 8))
    # exhaust pipe
    items.append(exhaust(720, 520, 110))
    # hood (engine)
    items += [P("M430,560 L820,560 Q860,560 860,600 L860,760 L430,760 Z"),
              Ln("M500,600 L500,720 M560,600 L560,720 M620,600 L620,720", sw=SWD - 2),
              headlight(840, 610, 18)]
    # cab
    items += [P("M230,740 L230,360 Q230,330 260,330 L450,330 Q480,330 480,360 L480,740 Z"),
              R(210, 310, 290, 40, rx=16),
              cab_window(255, 370, 200, 170, "pig", "cap")]
    # wheels
    for i in range(18):
        a = 2 * math.pi * i / 18
        items.append(G(R(-18, -10, 36, 26, rx=8), 320 + math.cos(a) * 166, 730 + math.sin(a) * 166,
                       rot=math.degrees(a) + 90))
    items.append(wheel(320, 730, 165))
    items.append(C(320, 730, 132, fill="none", sw=SWD))
    items.append(wheel(760, 820, 80))
    items += foreground("farm", y=1010)
    return page(items)


def combine_harvester():
    """Combine harvester with its spinning reel cutting wheat."""
    items = [sun(870, 165, 48), cloud(650, 220, 0.7)]
    # wheat field behind
    for wx in (40, 80, 120, 820, 870, 920, 960):
        items.append(wheat(wx, 860, 1.0))
    items.append(ground(860, 30, 970, 6))
    # unloading auger pipe
    items += [tube("M680,420 L900,300", 46), R(890, 280, 50, 60, rx=10, rot=0)]
    # grain tank
    items.append(P("M520,330 L760,330 L740,430 L540,430 Z"))
    # main body
    items += [R(380, 420, 420, 360, rx=40),
              Ln("M560,500 L760,500 M560,540 L760,540", sw=SWD - 2),
              R(600, 600, 140, 110, rx=16, sw=SWD)]
    # cab (high, big window)
    items += [R(330, 250, 220, 220, rx=30),
              cab_window(355, 275, 170, 150, "fox")]
    # header + reel at the front
    items += [P("M60,780 L380,780 L380,700 L110,700 Q60,700 60,750 Z"),
              Ln("M80,760 L370,760", sw=SWD - 2),
              tube("M380,660 L230,640", 24)]
    reel = [C(0, 0, 105, fill="none", sw=SWD)]
    for i in range(6):
        a = 2 * math.pi * i / 6
        x2, y2 = math.cos(a) * 105, math.sin(a) * 105
        reel.append(Ln(f"M0,0 L{x2:.1f},{y2:.1f}", sw=SWD))
        reel.append(R(x2 - 16, y2 - 16, 32, 32, rx=8, sw=SWD - 2))
    reel.append(C(0, 0, 18, sw=SWD))
    items.append(G(reel, 210, 620))
    # wheels
    items += [wheel(480, 750, 110), wheel(730, 790, 70)]
    items += foreground("farm")
    return page(items)


def forklift():
    """Forklift lifting a stack of boxes on its forks."""
    items = [sun(150, 160, 50), cloud(470, 150, 0.7)]
    items.append(ground(860, 30, 970, 0))
    # boxes stacked on the ground behind
    items += [R(60, 700, 150, 160, rx=10), Ln("M60,740 L210,740", sw=SWD - 2),
              R(80, 560, 120, 140, rx=10), Ln("M80,595 L200,595", sw=SWD - 2)]
    # overhead guard
    items += [R(330, 400, 20, 240, rx=6), R(590, 400, 20, 220, rx=6),
              R(300, 370, 330, 44, rx=16)]
    # seat + driver
    items += [R(330, 480, 50, 140, rx=18),
              driver("bunny", 460, 520, 0.85)]
    # mast (two rails)
    items += [R(640, 260, 34, 590, rx=8), R(690, 260, 34, 590, rx=8),
              Ln("M640,420 L724,420 M640,600 L724,600", sw=SWD)]
    # forks + boxes
    items += [R(724, 520, 30, 160, rx=6), R(724, 660, 230, 22, rx=6)]
    items += [R(750, 520, 200, 140, rx=10), Ln("M750,560 L950,560", sw=SWD - 2),
              R(770, 380, 160, 140, rx=10), Ln("M770,420 L930,420", sw=SWD - 2)]
    # body with counterweight
    items += [P("M260,620 L630,620 L630,800 L250,800 Q200,800 200,740 L200,680 Q200,620 260,620 Z"),
              Ln("M260,660 L260,770", sw=SWD - 2),
              headlight(600, 650, 14)]
    # wheels
    items += [wheel(300, 800, 60), wheel(560, 800, 70)]
    items += foreground()
    return page(items)


def wheel_loader():
    """Wheel loader scooping into a big sand pile."""
    items = scene(860)
    items.append(mound(150, 860, 300, 190))
    # loader arms to the bucket
    items += [tube("M460,600 L250,700", 44), tube("M450,690 L270,760", 26)]
    items.append(bucket(270, 700, 0.95, rot=10))
    # body
    items += [P("M420,600 L820,600 Q860,600 860,640 L860,780 L420,780 Z"),
              R(700, 640, 130, 80, rx=14, sw=SWD),
              Ln("M720,665 L810,665 M720,695 L810,695", sw=SWD - 3),
              exhaust(780, 600, 70)]
    # cab
    items += [R(500, 360, 220, 250, rx=34),
              cab_window(525, 385, 170, 150, "lion")]
    # wheels
    items += [wheel(480, 780, 95), wheel(770, 780, 95)]
    items += foreground()
    return page(items)


ITEMS = [
    ("Digger Digs a Hole", digger, "A digger scoops up dirt with its big bucket."),
    ("Bulldozer Pushes the Dirt", bulldozer, "A bulldozer has a big flat blade at the front."),
    ("Dump Truck Tips Its Load", dump_truck, "A dump truck tips up its back to pour out rocks."),
    ("Cement Mixer Spins Around", cement_mixer, "The drum spins to keep the concrete soft."),
    ("Crane Lifts a Heavy Load", crane, "A crane lifts heavy things with a strong hook."),
    ("Road Roller Flattens the Road", road_roller, "A road roller has a giant wheel to flatten roads."),
    ("Tractor Works on the Farm", tractor, "Tractors have big back wheels to pull heavy loads."),
    ("Combine Harvester Cuts the Wheat", combine_harvester, "A combine harvester cuts wheat and collects grain."),
    ("Forklift Stacks the Boxes", forklift, "A forklift lifts boxes with two long forks."),
    ("Wheel Loader Scoops the Sand", wheel_loader, "A wheel loader carries sand in its bucket."),
]

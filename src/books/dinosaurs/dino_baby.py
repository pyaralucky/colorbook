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


# ------------------------------------------------------- dinosaur builders
# All builders draw a baby dinosaur in LOCAL coordinates facing RIGHT,
# body centred on (0, 0); place them with G(parts, x, y, s, flip=...).

def head_snout(dx=0, dy=0):
    """Oblong baby head with a rounded snout (no teeth)."""
    return [P(f"M{dx-120},{dy+10} Q{dx-125},{dy-110} {dx},{dy-115} Q{dx+110},{dy-115} {dx+150},{dy-50} "
              f"Q{dx+178},{dy-8} {dx+160},{dy+26} Q{dx+140},{dy+56} {dx+90},{dy+58} L{dx-20},{dy+62} "
              f"Q{dx-118},{dy+60} {dx-120},{dy+10} Z"),
            eye(dx - 5, dy - 35, 1.6), cheek(dx - 40, dy + 22), Dot(dx + 140, dy - 35, 6),
            Ln(f"M{dx+60},{dy+36} Q{dx+105},{dy+46} {dx+152},{dy+28}", sw=SWD - 1)]


def head_duck(dx=0, dy=0, crest=False):
    """Hadrosaur head: round cranium + long flat duck bill."""
    out = []
    if crest:   # Corythosaurus helmet: tall half-disc on top of the head
        out += [P(f"M{dx-95},{dy-60} Q{dx-100},{dy-250} {dx+20},{dy-255} Q{dx+120},{dy-250} {dx+90},{dy-70} Z"),
                Ln(f"M{dx-55},{dy-80} Q{dx-60},{dy-205} {dx+20},{dy-208} Q{dx+85},{dy-200} {dx+60},{dy-90}", sw=SWD - 2)]
    out += [P(f"M{dx-110},{dy+10} Q{dx-115},{dy-100} {dx-10},{dy-105} Q{dx+70},{dy-105} {dx+100},{dy-58} "
              f"Q{dx+140},{dy-50} {dx+195},{dy-50} Q{dx+235},{dy-42} {dx+232},{dy-5} Q{dx+228},{dy+30} {dx+190},{dy+32} "
              f"Q{dx+130},{dy+34} {dx+92},{dy+42} Q{dx+20},{dy+75} {dx-50},{dy+70} Q{dx-110},{dy+60} {dx-110},{dy+10} Z"),
            Ln(f"M{dx+100},{dy-58} Q{dx+92},{dy-8} {dx+92},{dy+42}", sw=SWD - 2),
            eye(dx - 15, dy - 30, 1.6), cheek(dx - 50, dy + 25), Dot(dx + 205, dy - 28, 6),
            Ln(f"M{dx+110},{dy+18} Q{dx+165},{dy+26} {dx+222},{dy+12}", sw=SWD - 2)]
    return out


def head_beak(dx=0, dy=0, crest=False, horn=False):
    """Head with a short hooked parrot-like beak (Psittacosaurus / Oviraptor)."""
    out = []
    if crest:   # tall rounded crest (Oviraptor)
        out += [P(f"M{dx-60},{dy-80} Q{dx-60},{dy-235} {dx+40},{dy-230} Q{dx+120},{dy-215} {dx+70},{dy-85} Z"),
                Ln(f"M{dx-25},{dy-95} Q{dx-25},{dy-190} {dx+40},{dy-190}", sw=SWD - 2)]
    out += [P(f"M{dx+85},{dy-58} Q{dx+175},{dy-55} {dx+180},{dy+12} Q{dx+176},{dy+55} {dx+150},{dy+62} "
              f"Q{dx+148},{dy+28} {dx+112},{dy+28} Q{dx+92},{dy+28} {dx+88},{dy+12} Z"),
            P(f"M{dx+95},{dy+30} Q{dx+135},{dy+40} {dx+140},{dy+58} Q{dx+110},{dy+70} {dx+88},{dy+58} Z", sw=SWD - 1),
            P(f"M{dx-115},{dy+15} Q{dx-120},{dy-105} {dx},{dy-110} Q{dx+100},{dy-110} {dx+115},{dy-30} "
              f"Q{dx+115},{dy+40} {dx+60},{dy+60} L{dx-30},{dy+64} Q{dx-112},{dy+60} {dx-115},{dy+15} Z")]
    if horn:    # Psittacosaurus cheek horn
        out.append(P(f"M{dx-15},{dy+45} Q{dx-40},{dy+80} {dx-55},{dy+92} Q{dx-10},{dy+82} {dx+15},{dy+55} Z", sw=SWD))
    out += [eye(dx - 5, dy - 30, 1.6), cheek(dx - 45, dy + 25), Dot(dx + 150, dy - 25, 5)]
    return out


def biped(head, tail=None, legs="stand", arm=True, body_rot=-12, quills=False, spots=True,
          head_at=(125, -215), neck=True):
    """Two-legged baby dinosaur facing right; returns list of parts (local coords)."""
    hx, hy = head_at
    tail = tail or "M-70,-70 Q-230,-30 -340,110 Q-210,65 -55,75 Z"
    out = [P(tail)]
    if quills:
        for x, y in ((-120, -60), (-170, -35), (-215, -5), (-255, 30)):
            out.append(Ln(f"M{x},{y} L{x - 22},{y - 50}", sw=SWD))
    if legs == "stand":
        far = [E(-55, 100, 48, 62), E(-45, 160, 56, 20)]
        near = [E(15, 105, 60, 76), E(40, 172, 66, 22),
                Ln("M12,176 L12,192 M40,180 L40,196 M68,176 L68,192", sw=SWD - 2)]
    elif legs == "run":
        far = [E(-70, 95, 46, 62, rot=45), E(-135, 140, 52, 19, rot=20)]
        near = [E(25, 105, 58, 76, rot=-30), E(95, 165, 62, 21, rot=-10),
                Ln("M75,170 L72,186 M100,172 L100,188 M125,166 L130,182", sw=SWD - 2)]
    elif legs == "tuck":   # mid-hop: legs folded up
        far = [E(-70, 85, 46, 58, rot=60), E(-125, 120, 50, 18, rot=-20)]
        near = [E(15, 95, 58, 70, rot=55), E(-40, 145, 58, 20, rot=-15)]
    else:
        far, near = [], []
    out += far
    if neck:
        out.append(P(f"M-10,-100 Q20,-170 {hx - 75},{hy + 30} L{hx + 45},{hy + 45} Q100,-120 90,-40 Z"))
    out.append(E(0, 0, 115, 135, rot=body_rot))
    out.append(P("M45,-95 Q110,-45 98,55 Q85,105 30,112 Q70,20 45,-95 Z", sw=SWD))
    out.append(Ln("M58,-40 L100,-30 M65,10 L104,18 M60,60 L95,70", sw=SWD - 3))
    if spots:
        out += [C(-55, -40, 15, sw=SWD - 2), C(-75, 20, 11, sw=SWD - 2), C(-30, 50, 9, sw=SWD - 2)]
    out += near
    out.append(G(head if isinstance(head, list) else [head], hx, hy))
    if arm:
        out += [E(105, -25, 32, 14, rot=40, sw=SWD), Ln("M125,-5 L132,10 M113,0 L116,15", sw=SWD - 3)]
    return out


def quad(head, neck_len=1.0, tail=None):
    """Four-legged baby sauropod facing right (Mussaurus)."""
    tail = tail or "M-150,-40 Q-300,-20 -400,80 Q-280,50 -140,40 Z"
    nl = neck_len
    return [P(tail),
            R(-130, 40, 58, 120, rx=26), R(70, 40, 58, 120, rx=26),
            P(f"M60,-40 Q{150},{-170*nl} {160},{-280*nl} L{250},{-260*nl} Q{220},{-140*nl} 175,20 Z"),
            E(0, 0, 185, 110),
            E(10, 50, 130, 34, sw=SWD),
            C(-60, -45, 16, sw=SWD - 2), C(10, -60, 12, sw=SWD - 2), C(-110, -10, 10, sw=SWD - 2),
            R(-90, 50, 62, 125, rx=28), R(110, 50, 62, 125, rx=28),
            Ln("M-82,165 L-36,165 M118,165 L164,165", sw=SWD - 2)] + head


# ------------------------------------------------------------- 1 Maiasaura

def maiasaura():
    scene = sky() + [fern(110, 900, 1.5, rot=-8), fern(905, 905, 1.4, rot=8), ground(1000, 60, 940)]
    nest_back = E(500, 800, 335, 55)
    eggs = [egg(270, 815, 62, 80, rot=-18), egg(750, 820, 60, 78, rot=16)]
    baby = G(biped(head_duck(), legs="none", head_at=(150, -205)), 430, 735, 1.05)
    nest_front = P("M165,800 Q500,862 835,800 Q815,995 500,1005 Q185,995 165,800 Z")
    twig = [Ln("M230,860 L340,900 M300,940 L420,915 M450,960 L560,930 M600,955 L700,915 "
               "M690,870 L790,880 M250,900 L330,955 M520,880 L640,895", sw=SWD - 1)]
    extra = [shell_piece(905, 1035, 0.7, rot=15), shell_piece(95, 1040, 0.6, rot=-20)]
    return page(scene + [nest_back] + eggs + [baby, nest_front] + twig + extra)


# -------------------------------------------------------------- 2 Oviraptor

def oviraptor():
    scene = sky(sun_xy=(140, 150), clouds=((800, 130, 0.9), (480, 85, 0.5))) + \
        [fern(105, 960, 1.5, rot=-10), fern(905, 960, 1.4, rot=10)]
    nest = [E(500, 1000, 360, 62), Ln("M190,990 L300,1015 M330,1030 L450,1005 M520,1030 L640,1008 "
                                      "M680,1025 L790,1000 M240,1020 L330,985", sw=SWD - 1)]
    neck = P("M410,700 Q420,600 450,540 L570,560 Q580,640 600,700 Z")
    head = G(head_beak(crest=True), 480, 470, 1.15)
    zz = zigzag(285, 715, 650, 24, 8)
    eggd = (f"M{zz[0][0]},{zz[0][1]} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in zz[1:]) +
            " C770,820 705,995 500,995 C295,995 230,820 285,626 Z")
    egg_bottom = P(eggd)
    egg_spots = [E(420, 820, 34, 24, sw=SWD - 1), E(600, 870, 28, 20, sw=SWD - 1), E(520, 940, 24, 16, sw=SWD - 1)]
    arms = []
    for hx, sgn in ((330, -1), (670, 1)):
        # feathered little arm resting on the shell rim
        arms.append(P(f"M{hx - 50*sgn},{600} Q{hx},{585} {hx + 30*sgn},{640} Q{hx},{665} {hx - 50*sgn},{650} Z"))
        for k in range(3):
            fx = hx - 40 * sgn + k * 22 * sgn
            arms.append(E(fx, 668, 12, 26, rot=15 * sgn, sw=SWD - 2))
    extra = [shell_piece(830, 1040, 0.85, rot=18), egg(175, 1015, 48, 62, rot=-12),
             star(220, 470, 26), star(800, 380, 22), star(820, 560, 16)]
    return page(scene + nest + [neck, head] + [egg_bottom] + egg_spots + arms + extra)


# ---------------------------------------------------------- 3 Psittacosaurus

def psittacosaurus():
    scene = sky(sun_xy=(140, 140), clouds=((780, 120, 0.9),)) + [ground(990, 50, 950),
                                                                  flower(880, 880, 1.0), tulip(940, 900, 0.9)]
    baby = G(biped(head_beak(horn=True), quills=True, arm=False), 440, 760, 1.15)
    ball = [C(760, 690, 88), Ln("M675,680 Q760,640 846,682 M760,602 Q725,690 760,778", sw=SWD)]
    arms = [E(650, 690, 50, 20, rot=-10), Ln("M690,690 L700,705 M684,700 L690,716", sw=SWD - 3)]
    return page(scene + [baby] + ball + arms)


# -------------------------------------------------------------- 4 Mussaurus

def mussaurus():
    scene = [cloud(160, 120, 0.85), ground(965, 50, 950),
             E(500, 1010, 380, 48, fill="none", sw=SWD),
             Ln("M330,1010 Q360,995 390,1010 M600,1012 Q630,997 660,1012", sw=SWD - 3)]
    drops = [raindrop(x, y) for x, y in ((130, 330), (220, 480), (110, 640), (900, 660), (930, 480),
                                          (180, 820), (880, 830), (300, 240), (840, 300))]
    baby = G(quad(head_snout(205, -330), neck_len=1.0), 420, 760, 0.95)
    # leaf umbrella: stem held at the snout tip
    stem = Ln("M770,455 Q830,360 700,220", sw=SW)
    leafp = P("M700,220 Q540,80 330,150 Q270,175 300,202 Q500,270 700,220 Z")
    veins = Ln("M690,220 Q500,182 315,182 M620,198 L580,138 M540,192 L500,128 M460,186 L430,136 "
               "M620,214 L590,250 M530,206 L500,240", sw=SWD - 2)
    return page(scene + drops + [baby, stem, leafp, veins])


# ----------------------------------------------------------- 5 Hypsilophodon

def hypsilophodon():
    scene = sky(sun_xy=(860, 140), clouds=((190, 120, 0.9), (520, 80, 0.5))) + [
        ground(960, 50, 950), rock(230, 960, 1.2), bush(840, 960, 1.0),
        E(520, 985, 170, 22, fill="none", sw=SWD - 2),
        flower(110, 1010, 0.7, stem=0), flower(660, 1030, 0.7, stem=0), grass(420, 1040)]
    arcs = [Ln("M170,900 Q220,760 300,700", sw=SWD - 2), Ln("M230,925 Q280,800 340,760", sw=SWD - 2)]
    tail = "M-70,-60 Q-260,-60 -420,40 Q-250,40 -55,70 Z"
    baby = G(biped(head_snout(), tail=tail, legs="tuck", body_rot=-25, spots=False), 520, 560, 1.0, rot=-8)
    stripes = Ln("M240,520 L250,560 M180,540 L188,575", sw=SWD - 2)
    return page(scene + arcs + [baby])


# ------------------------------------------------------------- 6 Microraptor

def feather_fan(x, y, angles, length=120, w=24, s=1.0):
    """Fan of long feathers radiating from (x, y)."""
    out = []
    for a in angles:
        r = math.radians(a)
        cx, cy = x + math.cos(r) * length * 0.55 * s, y + math.sin(r) * length * 0.55 * s
        out.append(E(cx, cy, length * 0.55 * s, w * s, rot=a, sw=SWD - 1))
    return out


def microraptor():
    scene = [cloud(820, 160, 0.9), cloud(830, 960, 0.7), cloud(170, 990, 0.6),
             P("M40,250 Q200,230 330,265 L325,295 Q200,265 40,290 Z", sw=SW),
             leaf(120, 255, 1.0, rot=-60), leaf(230, 248, 0.9, rot=-120), leaf(300, 285, 0.8, rot=160)]
    # back (far) wings first
    far_arm = feather_fan(590, 520, [-175, -155, -135, -115], 175, 26)
    far_leg = feather_fan(420, 650, [165, 185], 120, 22)
    tail = P("M380,600 Q240,640 140,720 Q250,690 390,650 Z")
    tail_fan = feather_fan(150, 715, [150, 175, 200], 110, 22)
    body = E(470, 600, 120, 85, rot=15)
    belly = Ln("M420,660 Q490,690 560,650", sw=SWD - 2)
    near_leg = feather_fan(470, 670, [150, 172, 194], 135, 24) + [E(480, 665, 42, 55, rot=60)]
    head = G(head_snout(), 660, 470, 0.85, rot=20)
    near_arm = feather_fan(565, 565, [165, 185, 205, 225], 200, 28) + [E(575, 560, 60, 26, rot=-30)]
    crest = P("M610,365 Q600,320 630,340 Q640,300 660,350 Z", sw=SWD)
    return page(scene + far_arm + far_leg + [tail] + tail_fan + [body, belly] + near_leg + [crest, head] + near_arm)


# ------------------------------------------------------------ 7 Corythosaurus

def corythosaurus():
    scene = sky(sun_xy=(860, 140), clouds=((170, 130, 0.85),)) + [
        fern(90, 800, 1.3, rot=-10), fern(915, 800, 1.25, rot=10)]
    body = E(470, 720, 165, 140)
    belly = Ln("M420,640 L560,640 M400,690 L580,690", sw=SWD - 3)
    neck = P("M420,620 Q440,560 470,500 L580,520 Q560,600 560,650 Z")
    head = G(head_duck(crest=True), 470, 470, 1.1)
    pond = E(500, 880, 395, 155)
    water = Ln("M190,870 q40,-16 80,0 q40,16 80,0 M600,900 q40,-16 80,0 q40,16 80,0 "
               "M380,960 q40,-16 80,0 q40,16 80,0", sw=SWD - 2)
    hands = [E(330, 738, 40, 26, rot=-15), E(640, 738, 40, 26, rot=15),
             Ln("M310,750 L304,768 M330,756 L328,774 M350,750 L354,768 "
                "M620,750 L616,768 M640,756 L642,774 M660,750 L666,768", sw=SWD - 2)]
    splash = [raindrop(220, 620, 1.1), raindrop(190, 700, 0.9), raindrop(790, 620, 1.1), raindrop(830, 700, 0.9)]
    rocks = [rock(140, 1030, 0.9), rock(860, 1035, 0.85)]
    bubbles = [bubble(280, 520, 26), bubble(800, 480, 20), bubble(860, 360, 16), bubble(230, 380, 18),
               bubble(250, 930, 18), bubble(760, 960, 22)]
    lily = [E(770, 850, 62, 22, sw=SWD), Ln("M770,850 L812,836", sw=SWD - 2)]
    return page(scene + [neck, body, belly, head, pond, water] + hands + splash + lily + bubbles + rocks)


# ----------------------------------------------------------- 8 Edmontosaurus

def edmontosaurus():
    scene = sky(sun_xy=(860, 140), clouds=((480, 110, 0.75),)) + [ground(975, 50, 950)]
    bushp = P("M60,975 Q30,860 110,830 Q100,720 210,720 Q260,640 330,710 Q400,720 390,820 Q440,880 400,975 Z")
    berries = [berry(x, y, 19) for x, y in ((130, 790), (210, 760), (300, 770), (170, 880), (260, 850),
                                             (340, 880), (110, 930), (220, 940), (330, 950))]
    frill_bumps = frill(0, 0, 115, 135, 200, 260, 4, 18)
    baby = G([frill_bumps] + biped(head_duck(), arm=False, head_at=(150, -205)), 640, 790, 1.05, flip=True)
    held = [E(470, 735, 50, 22, rot=30), berry(430, 705, 26)]
    ground_berries = [berry(470, 1000, 18), berry(820, 1010, 16)]
    return page(scene + [bushp] + berries + [baby] + held + ground_berries)


# ------------------------------------------------------------- 9 Gallimimus

def gallimimus():
    scene = sky(sun_xy=(140, 140), clouds=((780, 110, 0.9), (480, 90, 0.5))) + [
        ground(985, 40, 960), grass(700, 1030), grass(880, 1010), flower(940, 900, 0.9)]
    speed = Ln("M60,470 L210,470 M30,550 L180,550 M80,630 L210,630", sw=SW)
    dust = [cloud(150, 960, 0.45), cloud(285, 995, 0.35)]
    tail = P("M360,540 Q200,520 60,450 Q200,600 380,620 Z")

    def leg(x, y, ang):
        return G([E(0, 0, 58, 84), P("M-30,55 L-52,200 Q-54,218 -32,218 L4,218 L22,62 Z"),
                  P("M-50,196 L-104,220 Q-112,244 -88,246 L6,236 L6,204 Z", sw=SWD)], x, y, 1, rot=ang)
    body = E(470, 590, 145, 105, rot=-12)
    belly = Ln("M430,670 Q500,680 560,640", sw=SWD - 2)
    neck = P("M520,540 Q590,450 610,370 L700,385 Q690,500 600,615 Z")
    arm = [E(575, 640, 42, 17, rot=55), Ln("M596,668 L604,686 M584,674 L588,692", sw=SWD - 3)]
    head = G(head_beak(), 660, 320, 0.8)
    return page(scene + [speed] + dust + [tail, leg(390, 660, 35), neck, body, belly, leg(480, 670, -20)] + arm +
                [head])


# -------------------------------------------------------- 10 Leaellynasaura

def leaellynasaura():
    flakes = [snowflake(x, y, r) for x, y, r in ((150, 140, 26), (380, 90, 20), (620, 130, 24), (860, 100, 28),
                                                  (110, 400, 20), (900, 360, 22), (820, 560, 18), (180, 600, 18))]
    trees = [pine(130, 860, 1.15), pine(880, 840, 1.05)]
    snow = P("M40,880 Q250,800 500,820 Q760,800 960,880 L960,1080 L40,1080 Z")
    # very long tail curling around across the snow in front
    tail = ("M-70,-40 Q-250,0 -300,120 Q-330,230 -120,250 Q150,265 330,230 Q380,215 360,195 "
            "Q170,215 -100,205 Q-260,190 -230,110 Q-200,40 -55,70 Z")
    head = head_snout() + [C(-60, -80, 11, sw=SWD - 2), C(-20, -95, 8, sw=SWD - 2)]
    baby = G(biped(head, tail=tail, spots=True), 520, 700, 1.05)
    scarf = [P("M550,500 Q610,520 660,505 L668,545 Q610,565 548,540 Z"),
             P("M560,535 L530,640 L578,652 L600,545 Z"),
             Ln("M548,585 L590,595 M540,615 L584,626", sw=SWD - 3)]
    snowballs = [C(860, 1000, 34), C(912, 1025, 26)]
    return page(flakes + trees + [snow, baby] + scarf + snowballs)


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

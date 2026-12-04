"""Christmas Morning (10): cosy indoor and doorstep scenes."""
from lib import *
from xmas_common import *


# ---------------------------------------------------------------- scenery

def floor(y, x0=40, x1=960):
    return Ln(f"M{x0},{y} L{x1},{y}", sw=SW)


def window(x, y, w=260, h=300, flakes=True, moon_=False, curtains=True):
    """Window with panes and snow outside; (x, y) = top-left of the frame."""
    p = [R(x, y, w, h, rx=14)]
    if flakes:
        p += [snowflake(x + w*0.28, y + h*0.25, 20), snowflake(x + w*0.72, y + h*0.68, 18),
              snowflake(x + w*0.25, y + h*0.75, 14)]
    if moon_:
        p.append(C(x + w*0.72, y + h*0.27, 34, sw=SWD))
        p.append(star(x + w*0.3, y + h*0.62, 16, sw=SWD - 2))
    p.append(Ln(f"M{x + w/2},{y} L{x + w/2},{y + h} M{x},{y + h/2} L{x + w},{y + h/2}", sw=SWD))
    p.append(R(x - 18, y + h - 6, w + 36, 26, rx=8))                          # sill
    if curtains:
        p.append(P(f"M{x - 40},{y - 20} L{x + 50},{y - 20} Q{x + 20},{y + h*0.5} {x + 40},{y + h} "
                   f"L{x - 40},{y + h} Z"))
        p.append(P(f"M{x + w + 40},{y - 20} L{x + w - 50},{y - 20} Q{x + w - 20},{y + h*0.5} {x + w - 40},{y + h} "
                   f"L{x + w + 40},{y + h} Z"))
        p.append(R(x - 60, y - 36, w + 120, 22, rx=11))                      # rail
    return "".join(p)


def fireplace(x, y, w=380, h=330):
    """Fireplace; (x, y) = bottom-left on the floor."""
    p = [R(x, y - h, w, h, rx=6),
         R(x - 30, y - h - 34, w + 60, 40, rx=10),                            # mantel
         P(f"M{x + 70},{y} L{x + 70},{y - h + 140} Q{x + w/2},{y - h + 60} {x + w - 70},{y - h + 140} "
           f"L{x + w - 70},{y} Z")]
    # bricks (short outline rows) on the sides
    for row in range(3):
        yy = y - h + 40 + row * 70
        p.append(Ln(f"M{x + 12},{yy} L{x + 58},{yy} M{x + w - 58},{yy} L{x + w - 12},{yy}", sw=SWD - 3))
    # logs + flame
    p += [R(x + 110, y - 50, w - 220, 36, rx=18, sw=SWD), R(x + 130, y - 80, w - 260, 34, rx=17, sw=SWD),
          P(f"M{x + w/2 - 50},{y - 80} Q{x + w/2 - 60},{y - 150} {x + w/2 - 20},{y - 185} "
            f"Q{x + w/2 - 15},{y - 140} {x + w/2},{y - 150} Q{x + w/2 + 10},{y - 210} {x + w/2 + 40},{y - 170} "
            f"Q{x + w/2 + 65},{y - 130} {x + w/2 + 50},{y - 80} Z", sw=SWD)]
    return "".join(p)


def stocking(x, y, s=1.0, rot=0):
    """Hanging stocking, (x, y) = top centre of the cuff."""
    return G([P("M-30,20 L-30,130 Q-30,170 10,175 L70,175 Q100,170 95,140 Q90,115 55,115 L35,115 L35,20 Z"),
              R(-42, -10, 90, 40, rx=14), heart(10, 75, 0.7)], x, y, s, rot=rot)


def garland(x0, x1, y, sag=40, n=4):
    """Swagged garland with little baubles at the low points."""
    out = []
    step = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * step, x0 + (i + 1) * step
        out.append(Ln(f"M{a},{y} Q{(a + b)/2},{y + sag*2} {b},{y}", sw=SWD))
        out.append(bauble((a + b) / 2, y + sag + 30, 18))
    return "".join(out)


def wreath(x, y, r=80):
    out = [C(x, y, r), C(x, y, r * 0.55)]
    for i in range(10):
        a = math.radians(i * 36)
        out.append(leaf(x + r * 0.78 * math.cos(a), y + r * 0.78 * math.sin(a), 0.5, rot=i * 36 + 90))
    out.append(P(f"M{x},{y + r*0.8} Q{x - 50},{y + r*0.8 - 40} {x - 55},{y + r*0.8 + 10} Q{x - 25},{y + r*0.8 + 15} {x},{y + r*0.8} Z", sw=SWD))
    out.append(P(f"M{x},{y + r*0.8} Q{x + 50},{y + r*0.8 - 40} {x + 55},{y + r*0.8 + 10} Q{x + 25},{y + r*0.8 + 15} {x},{y + r*0.8} Z", sw=SWD))
    return "".join(out)


def decorated_tree(x, y, s=1.0):
    """Shared xmas_tree with baubles and a garland line, base at (x, y)."""
    t = [xmas_tree(0, 0, 1.0)]
    for bx, by_ in ((-150, -90), (40, -110), (170, -80), (-90, -260), (90, -280), (-40, -420), (55, -440)):
        t.append(bauble(bx, by_, 24))
    t.append(Ln("M-200,-170 Q0,-110 190,-180 M-140,-330 Q0,-290 130,-340", sw=SWD - 2))
    return G(t, x, y, s)


def hands(*pts, r=20):
    return "".join(C(px, py, r, sw=SWD) for px, py in pts)


def paper_crown(y=-125):
    """Party-cracker paper crown drawn in head coordinates."""
    return P(f"M-95,{y + 30} L-100,{y - 40} L-60,{y - 5} L-30,{y - 50} L0,{y - 8} L30,{y - 50} "
             f"L60,{y - 5} L100,{y - 40} L95,{y + 30} Q0,{y + 15} -95,{y + 30} Z")


def sit_kid(x, y, s=1.0, hair="bob", eyes="open", arms="up", flip=False, extra_head=""):
    """Kid sitting on the floor: girl() head/arms with a short skirt and legs forward."""
    p = [tube("M-35,-60 Q-60,-20 -120,-15", 34), tube("M35,-60 Q60,-20 120,-15", 34),
         E(-135, -15, 22, 28), E(135, -15, 22, 28)]
    up = girl(0, 0, 1.0, hair=hair, eyes=eyes, arms=arms, body="none", extra_head=extra_head)
    skirt = P("M-55,-225 L55,-225 Q80,-130 130,-60 Q0,-30 -130,-60 Q-80,-130 -55,-225 Z")
    return G(p + [skirt, up], x, y, s, flip=flip)


# ------------------------------------------------------------------ pages

def opening_presents():
    return page([
        window(560, 140, 260, 280),
        decorated_tree(250, 900, 0.95),
        floor(900),
        present(560, 900, 150, 110),
        # open box with lid off, toys peeking out
        R(640, 760, 210, 150, rx=8), R(725, 760, 40, 150, sw=SWD),
        star(700, 715, 34), C(800, 720, 40), eye(788, 712, 0.6), eye(812, 712, 0.6), smile(800, 735, 12),
        C(772, 685, 15), C(828, 685, 15),
        G(R(-115, -17, 230, 34, rx=8) + R(-20, -32, 40, 64, sw=SWD), 870, 960, 1.0, rot=8),     # lid on floor
        Ln("M650,720 L620,690 M850,720 L880,690 M745,670 L745,630", sw=SWD),
        kid(480, 1040, 1.0, arms="up", hair="pigtails"),
        present(170, 1015, 120, 90), Ln("M90,1020 Q300,990 560,1030 Q700,1040 920,1010", sw=SWD - 2),
    ])


def decorating_tree():
    return page([
        garland(60, 940, 110, 30, 4),
        decorated_tree(500, 1000, 1.25),
        floor(1000),
        kid(170, 1010, 0.72, arms="up", hair="bun"), bauble(80, 690, 32), bauble(265, 690, 26),
        kid(830, 1010, 0.72, arms="wave", hair="curly", hat="beanie"), star(930, 660, 32),
        present(390, 1005, 110, 80), present(560, 1005, 130, 95),
    ])


def carol_singers():
    door = [R(330, 220, 340, 680, rx=10), P("M330,240 Q500,120 670,240", sw=SW),
            R(360, 300, 280, 250, rx=10, sw=SWD), R(360, 590, 280, 270, rx=10, sw=SWD),
            C(620, 600, 16, sw=SWD), wreath(500, 380, 90)]
    lamp = [Ln("M820,260 L820,900", sw=SW), R(780, 180, 80, 90, rx=10), P("M770,180 L820,130 L870,180 Z"),
            P("M808,250 Q800,215 820,200 Q840,215 832,250 Z", sw=SWD - 2)]
    book = G([P("M-80,0 L0,15 L80,0 L80,-90 L0,-75 L-80,-90 Z"), Ln("M0,15 L0,-75", sw=SWD),
              Ln("M-65,-60 Q-35,-52 -12,-58 M-65,-35 Q-35,-27 -12,-33 M12,-58 Q40,-52 65,-60 M12,-33 Q40,-27 65,-35",
                 sw=SWD - 3)], 0, 0)
    return page([
        Ln("M120,900 L120,200 L880,200 L880,900", sw=SW),
        Ln("M120,330 L330,330 M670,330 L880,330 M120,460 L330,460 M670,460 L880,460 "
           "M120,590 L330,590 M670,590 L880,590 M120,720 L330,720 M670,720 L880,720", sw=SWD - 3),
        *door, *lamp,
        snowflake(200, 100, 24), snowflake(520, 70, 20), snowflake(800, 90, 22),
        Ln("M40,900 L960,900", sw=SW), P("M60,900 Q200,870 340,900 Z", sw=SWD), P("M640,900 Q800,860 940,900 Z", sw=SWD),
        kid(230, 1060, 0.7, arms="down", hair="bob", hat="beanie"),
        G(book, 230, 975, 0.9), hands((175, 960), (285, 960)),
        kid(500, 1060, 0.7, arms="down", hair="curly", hat="beanie"),
        G(book, 500, 975, 0.9), hands((445, 960), (555, 960)),
        kid(770, 1060, 0.7, arms="down", hair="pigtails", hat="beanie"),
        G(book, 770, 975, 0.9), hands((715, 960), (825, 960)),
        G(Ln("M0,0 Q-20,-50 10,-60 L10,-110 Q40,-100 48,-80", sw=SWD) + E(0, 0, 18, 14, rot=-20), 380, 700, 0.9),
        G(Ln("M0,0 Q-20,-50 10,-60 L10,-110 Q40,-100 48,-80", sw=SWD) + E(0, 0, 18, 14, rot=-20), 650, 680, 0.9),
    ])


def nutcracker():
    nc = [
        # legs + boots
        R(-70, -260, 55, 200, rx=8), R(15, -260, 55, 200, rx=8),
        P("M-85,-70 L-10,-70 L-10,0 L-100,0 Q-110,-40 -85,-70 Z"), P("M85,-70 L10,-70 L10,0 L100,0 Q110,-40 85,-70 Z"),
        # arms
        R(-150, -500, 55, 190, rx=26), R(95, -500, 55, 190, rx=26),
        # jacket
        R(-100, -520, 200, 270, rx=24), R(-110, -290, 220, 40, rx=10),
        Ln("M0,-520 L0,-290", sw=SWD - 2),
        *[C(cx, cy, 11, sw=SWD - 2) for cx in (-38, 38) for cy in (-470, -420, -370, -320)],
        R(-85, -540, 170, 34, rx=14),                                              # collar
        R(-160, -510, 70, 40, rx=16), R(90, -510, 70, 40, rx=16),                 # epaulettes
        Ln("M-160,-472 L-150,-450 M-140,-472 L-132,-450 M-120,-472 L-115,-450 "
           "M160,-472 L150,-450 M140,-472 L132,-450 M120,-472 L115,-450", sw=SWD - 3),
        # head
        R(-85, -720, 170, 190, rx=40),
        eye(-32, -650, 0.95), eye(32, -650, 0.95), cheek(-55, -612), cheek(55, -612),
        C(0, -625, 16, sw=SWD),
        P("M-60,-600 Q0,-560 60,-600 L60,-560 Q0,-520 -60,-560 Z", sw=SWD),       # beard band
        smile(0, -592, 22, sw=SWD - 2),
        # tall hat
        R(-95, -740, 190, 40, rx=10), P("M-80,-740 L-70,-900 Q0,-930 70,-900 L80,-740 Z"),
        star(0, -820, 30, sw=SWD), pompom(0, -935, 28),
        # drum held in front
        R(-120, -310, 240, 120, rx=20), E(0, -310, 120, 30),
        Ln("M-110,-290 L-60,-210 L-10,-290 L40,-210 L90,-290", sw=SWD - 2),
        C(-130, -300, 26), C(130, -300, 26),
        Ln("M-40,-340 L-110,-420 M40,-340 L110,-420", sw=SW), C(-112, -424, 14), C(112, -424, 14),
    ]
    return page([
        fireplace(90, 960, 420, 360),
        stocking(170, 580, 0.9), stocking(340, 580, 0.9, rot=4),
        floor(960),
        G(nc, 720, 1060, 0.85),
        snowflake(560, 160, 24), snowflake(900, 220, 20), star(600, 300, 18, sw=SWD - 2),
        candy_cane(420, 1060, 0.7, rot=-10),
        present(130, 1065, 140, 100),
    ])


def teddy_tree():
    bear = [
        C(-120, -110, 70), C(120, -110, 70), C(-120, -110, 40, sw=SWD), C(120, -110, 40, sw=SWD),   # feet
        E(0, -220, 150, 170), E(0, -200, 90, 105, sw=SWD),                                            # body
        tube("M-120,-300 Q-200,-260 -190,-180", 70), tube("M120,-300 Q200,-260 190,-180", 70),       # arms
        C(-130, -500, 48), C(130, -500, 48), C(-130, -500, 26, sw=SWD), C(130, -500, 26, sw=SWD),
        C(0, -420, 135),
        E(0, -375, 58, 44, sw=SWD), E(0, -395, 20, 14, fill=INK, sw=2), smile(0, -360, 18, sw=SWD - 2),
        eye(-50, -440, 1.0), eye(50, -440, 1.0), cheek(-85, -385), cheek(85, -385),
        # bow tie
        P("M0,-285 L-70,-320 L-70,-250 Z", sw=SWD), P("M0,-285 L70,-320 L70,-250 Z", sw=SWD), C(0, -285, 18, sw=SWD),
    ]
    return page([
        decorated_tree(500, 820, 1.35),
        floor(820, 40, 960),
        present(110, 1010, 150, 120), present(740, 1010, 160, 110),
        G(bear, 500, 1060, 0.85),
        present(820, 870, 100, 70),
        Ln("M60,1060 L940,1060", sw=SW),
    ])


def toy_train():
    def wagon(x, y, kind):
        p = [R(x - 80, y - 90, 160, 80, rx=10), C(x - 45, y, 26), C(x + 45, y, 26),
             C(x - 45, y, 9, sw=SWD - 2), C(x + 45, y, 9, sw=SWD - 2)]
        if kind == "gift":
            p.append(present(x - 50, y - 90, 100, 70, bow=True))
        elif kind == "bear":
            p += [C(x - 40, y - 170, 22), C(x + 40, y - 170, 22), C(x, y - 140, 55),
                  eye(x - 20, y - 148, 0.6), eye(x + 20, y - 148, 0.6), smile(x, y - 125, 12)]
        return "".join(p)
    engine = [R(-150, -200, 120, 190, rx=12), R(-170, -220, 160, 30, rx=10), R(-128, -170, 76, 70, rx=10, sw=SWD),
              R(-30, -140, 180, 130, rx=40), R(80, -210, 46, 80, rx=8), R(68, -230, 70, 26, rx=8),
              C(-110, 0, 36), C(-110, 0, 12, sw=SWD - 2), C(30, 0, 30), C(30, 0, 10, sw=SWD - 2),
              C(110, 0, 30), C(110, 0, 10, sw=SWD - 2), P("M150,-30 L195,0 L150,0 Z", sw=SWD)]
    smoke = C(120, -270, 24) + C(150, -300, 30) + C(195, -315, 24)
    return page([
        window(110, 130, 220, 260),
        decorated_tree(560, 860, 1.25),
        E(520, 940, 440, 110), E(520, 940, 380, 72, sw=SWD),                                  # track loop
        wagon(190, 1020, "gift"), Ln("M270,980 L300,980", sw=SWD),
        wagon(380, 1030, "bear"), Ln("M460,990 L490,990", sw=SWD),
        G(engine, 640, 1035, 1.0), G(smoke, 640, 1035, 1.0),
        present(810, 960, 120, 90),
    ])


def letter_to_santa():
    letter = [P("M-150,-110 L150,-130 L165,90 L-140,105 Z"),
              *[Ln(f"M-110,{-80 + i*40} Q-60,{-92 + i*40} -10,{-82 + i*40} Q40,{-72 + i*40} 110,{-90 + i*40}", sw=SWD - 3)
                for i in range(4)],
              heart(80, 70, 0.8)]
    pencil = G([R(-12, -120, 24, 140, rx=4), P("M-12,20 L0,50 L12,20 Z", sw=SWD - 2), R(-12, -135, 24, 18, rx=4, sw=SWD - 2)],
               0, 0)
    return page([
        window(560, 120, 300, 320, flakes=True, moon_=True),
        Ln("M60,560 L940,560", sw=SWD - 2),
        kid(420, 830, 0.95, arms="down", hair="pigtails"),
        R(120, 720, 760, 50, rx=12),                                                # table top
        R(160, 770, 40, 290, rx=8), R(800, 770, 40, 290, rx=8),
        G(letter, 420, 700, 0.62, rot=-3),
        G(pencil, 540, 660, 0.8, rot=30), hands((530, 712), (310, 712)),
        G([R(-80, -55, 160, 110, rx=8), Ln("M-80,-55 L0,10 L80,-55", sw=SWD), heart(0, 25, 0.5)], 760, 670, 0.9, rot=8),
        G(xmas_tree(0, 0, 0.32), 200, 720),
        Ln("M60,1060 L940,1060", sw=SW),
    ])


def party_crackers():
    cracker = [R(-130, -36, 260, 72, rx=20), P("M-130,-36 L-200,-70 L-200,70 L-130,36 Z"),
               P("M130,-36 L200,-70 L200,70 L130,36 Z"), Ln("M-130,-36 L-130,36 M130,-36 L130,36", sw=SWD),
               star(0, 0, 26, sw=SWD), Ln("M-60,-20 L-40,20 M60,-20 L40,20", sw=SWD - 3)]
    return page([
        garland(60, 940, 100, 28, 4),
        window(380, 170, 240, 230),
        R(80, 760, 840, 40, rx=12),                                                  # table
        Ln("M90,800 Q150,850 200,800 Q260,850 320,800 Q380,850 440,800 Q500,850 560,800 Q620,850 680,800 "
           "Q740,850 800,800 Q860,850 910,800", sw=SWD),
        R(140, 800, 40, 260, rx=8), R(820, 800, 40, 260, rx=8),
        girl(250, 760, 0.95, hair="bob", arms="down", extra_head=paper_crown()),
        girl(750, 760, 0.95, hair="curly", arms="down", extra_head=paper_crown(), flip=True),
        G(cracker, 500, 610, 1.0),
        hands((330, 610), (670, 610), r=26),
        tube("M300,560 Q320,590 330,610", 30), tube("M700,560 Q680,590 670,610", 30),
        Ln("M500,520 L500,470 M440,535 L405,500 M560,535 L595,500", sw=SWD),
        star(410, 450, 22, sw=SWD - 2), star(600, 440, 18, sw=SWD - 2),
        # food on table
        E(500, 740, 90, 20), P("M440,738 Q500,660 560,738 Z", sw=SWD), C(500, 670, 10, sw=SWD - 2),
        R(150, 700, 50, 60, rx=10, sw=SWD), R(800, 700, 50, 60, rx=10, sw=SWD),
        Ln("M60,1060 L940,1060", sw=SW),
    ])


def gift_for_friend():
    return page([
        fireplace(330, 880, 340, 300),
        stocking(420, 530, 0.8), stocking(560, 530, 0.8, rot=4),
        candy_cane(380, 545, 0.45, rot=0), candy_cane(620, 545, 0.45, rot=0),
        floor(880),
        kid(255, 1060, 0.85, arms="down", hair="pigtails"),
        present(180, 990, 150, 110), hands((175, 930), (335, 930)),
        kid(760, 1060, 0.85, arms="up", hair="curly", hat="beanie"),
        heart(520, 330, 1.4), heart(470, 280, 0.8), heart(580, 270, 0.9),
        sparkle(160, 520, 24), sparkle(880, 480, 22),
        Ln("M60,1060 L940,1060", sw=SW),
    ])


def sleepy_eve():
    bed = [R(80, 560, 50, 470, rx=14), R(870, 620, 50, 410, rx=14),               # posts
           R(80, 560, 210, 130, rx=40), R(710, 620, 210, 110, rx=40),             # headboard / footboard
           R(100, 800, 800, 170, rx=20)]                                          # mattress
    blanket = [P("M300,760 Q600,700 900,780 L900,960 L300,960 Z"),
               Ln("M340,860 Q600,820 880,870", sw=SWD - 2),
               *[star(x, y, 18, sw=SWD - 2) for x, y in ((420, 900), (560, 880), (700, 905), (820, 890))]]
    pillow = E(240, 760, 110, 55)
    head = G([C(0, 0, 112),
              P("M-116,20 Q-120,-120 0,-118 Q120,-120 116,20 Q100,-30 50,-50 Q20,-20 -10,-55 Q-60,-20 -116,20 Z"),
              closed_eye(-40, 18), closed_eye(40, 18), smile(0, 52, 16), cheek(-66, 50), cheek(66, 50),
              P("M-100,-60 Q-60,-170 60,-150 Q140,-130 170,-40 Q120,-70 100,-50 Z") + pompom(172, -40, 24)],
             250, 700, 0.8)
    zz = Ln("M360,560 L400,560 L360,600 L400,600 M420,500 L450,500 L420,530 L450,530", sw=SWD)
    return page([
        window(450, 110, 300, 300, flakes=False, moon_=True),
        G([P("M0,0 Q20,20 60,10 L80,-10 L20,-10 Z", sw=SWD - 2), Ln("M80,-5 L120,-15 M84,0 L124,-4", sw=SWD - 3)],
          640, 340, 0.9),
        stocking(905, 650, 0.6, rot=5),
        Ln("M60,1030 L940,1030", sw=SW),
        *bed, pillow, head, *blanket, zz,
        R(110, 960, 80, 70, rx=10, sw=SWD), C(150, 940, 30, sw=SWD),               # slippers / lamp-ish
    ])


ITEMS = [
    ("Opening Presents on Christmas Morning", opening_presents, "Thank you for my gift!"),
    ("Decorating the Tree Together", decorating_tree, "Families make happy memories."),
    ("Carol Singers at the Door", carol_singers, "Let's sing together!"),
    ("Nutcracker Soldier Stands Tall", nutcracker, "Stand tall and be brave!"),
    ("Teddy Bear Under the Tree", teddy_tree, "Cuddles for Christmas!"),
    ("Toy Train Around the Tree", toy_train, "Choo choo, Merry Christmas!"),
    ("Letter to Santa", letter_to_santa, "Write down your wishes!"),
    ("Party Hats and Crackers", party_crackers, "Pop! Let's celebrate!"),
    ("Gift for a Friend", gift_for_friend, "Kindness is the best present."),
    ("Sleepy Christmas Eve", sleepy_eve, "Sweet dreams, Santa is coming!"),
]

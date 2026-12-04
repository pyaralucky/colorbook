"""Santa and Friends (10) - Christmas book."""
from lib import *
from xmas_common import *


# ------------------------------------------------------------- helpers

def moon_c(x, y, r=70):
    """Round moon with outlined craters (never a thin, dark crescent)."""
    return (C(x, y, r) + C(x - r*0.3, y - r*0.2, r*0.22, sw=SWD - 2) +
            C(x + r*0.32, y + r*0.25, r*0.16, sw=SWD - 2) + C(x + r*0.2, y - r*0.42, r*0.11, sw=SWD - 3))


def stars(pts, r=22):
    return "".join(star(x, y, r) for x, y in pts)


def flakes(pts, r=24):
    return "".join(snowflake(x, y, r) for x, y in pts)


def snow_cap(x0, x1, y, depth=26, n=None):
    """Bumpy snow layer sitting on a ledge from x0 to x1 at height y."""
    n = n or max(3, int((x1 - x0) / 60))
    w = (x1 - x0) / n
    d = f"M{x0},{y}"
    for i in range(n):
        a = x0 + i * w
        d += f" Q{a + w/2},{y - depth} {a + w},{y}"
    d += f" Q{x1 + 8},{y + 18} {x1 - 10},{y + 16} L{x0 + 10},{y + 16} Q{x0 - 8},{y + 18} {x0},{y} Z"
    return P(d, sw=SWD)


def house(x, y, w=220, h=170, chimney=True):
    """Little house, bottom-left at (x, y)."""
    p = []
    if chimney:
        p += [R(x + w*0.62, y - h - 120, 40, 90), snow_cap(x + w*0.62 - 6, x + w*0.62 + 46, y - h - 120, 14, 2)]
    p += [R(x, y - h, w, h),
          P(f"M{x - 25},{y - h} L{x + w/2},{y - h - 110} L{x + w + 25},{y - h} Z"),
          snow_cap(x - 25, x + w + 25, y - h - 4, 18),
          R(x + w*0.14, y - h*0.72, w*0.28, h*0.32, rx=6, sw=SWD),
          Ln(f"M{x + w*0.28},{y - h*0.72} L{x + w*0.28},{y - h*0.40} M{x + w*0.14},{y - h*0.56} L{x + w*0.42},{y - h*0.56}", sw=SWD - 3),
          R(x + w*0.58, y - h*0.62, w*0.26, h*0.62, rx=10, sw=SWD)]
    return "".join(p)


def pine(x, y, s=1.0):
    """Snowy pine tree, base centre at (x, y)."""
    p = [R(-18, -40, 36, 40, sw=SWD)]
    for w, top, bot in ((120, -170, -30), (95, -260, -130), (65, -330, -220)):
        p.append(P(f"M{-w},{bot} Q0,{bot + 20} {w},{bot} L0,{top} Z"))
    return G(p, x, y, s)


def bell(x, y, s=1.0, rot=0):
    return G([P("M-30,10 Q-32,-40 0,-45 Q32,-40 30,10 Q38,18 0,18 Q-38,18 -30,10 Z", sw=SWD),
              C(0, 24, 9, sw=SWD - 3), C(0, -50, 7, sw=SWD - 3)], x, y, s, rot=rot)


def teddy(x, y, s=1.0):
    """Sitting teddy bear, base at (x, y)."""
    return G([C(-55, -150, 26), C(55, -150, 26),
              E(-50, -20, 40, 30), E(50, -20, 40, 30),
              E(0, -60, 75, 65),
              E(-75, -80, 25, 38, rot=20), E(75, -80, 25, 38, rot=-20),
              C(0, -150, 70), E(0, -128, 30, 22, sw=SWD),
              E(0, -138, 9, 6, fill=INK, sw=2), smile(0, -122, 10, sw=SWD - 3),
              eye(-25, -165, 0.6), eye(25, -165, 0.6),
              P("M-30,-92 L0,-80 L30,-92 L30,-68 L0,-80 L-30,-68 Z", sw=SWD - 2)], x, y, s)


def ball(x, y, r=60):
    return (C(x, y, r) + Ln(f"M{x - r},{y} Q{x},{y + r*0.5} {x + r},{y}", sw=SWD - 2) +
            Ln(f"M{x},{y - r} Q{x - r*0.5},{y} {x},{y + r}", sw=SWD - 2))


def drum(x, y, s=1.0):
    """Toy drum, base centre at (x, y)."""
    zig = " ".join(f"L{-80 + i*20},{-25 if i % 2 else -95}" for i in range(9))
    return G([R(-80, -110, 160, 100, sw=SW), E(0, -10, 80, 18), E(0, -110, 80, 20),
              Ln(f"M-80,-95 {zig}", sw=SWD - 2),
              tube("M30,-125 L95,-175", 12), C(100, -180, 13, sw=SWD - 2),
              tube("M-20,-125 L-80,-185", 12), C(-85, -190, 13, sw=SWD - 2)], x, y, s)


def toy_train(x, y, s=1.0):
    """Toy steam engine (no face), base at (x, y), facing right."""
    return G([R(-120, -150, 90, 110, rx=10), R(-130, -170, 110, 26, rx=8),
              R(-108, -134, 46, 44, rx=8, sw=SWD),
              R(-30, -110, 130, 70, rx=30), R(40, -165, 34, 60, rx=6), R(30, -180, 54, 20, rx=6),
              P("M100,-40 L130,-40 L110,-80 L100,-80 Z", sw=SWD),
              C(-80, -30, 30), C(-80, -30, 10, sw=SWD - 3),
              C(10, -30, 24), C(10, -30, 8, sw=SWD - 3), C(70, -30, 24), C(70, -30, 8, sw=SWD - 3)], x, y, s)


def sack(x, y, s=1.0, rot=0):
    """Big round toy sack, base centre at (x, y)."""
    return G([P("M-180,0 Q-250,-160 -140,-300 Q-90,-360 -60,-370 L60,-370 Q90,-360 140,-300 "
                "Q250,-160 180,0 Q0,30 -180,0 Z"),
              P("M-62,-370 Q-90,-430 -40,-440 Q0,-400 40,-440 Q90,-430 62,-370 Z"),
              R(-70, -385, 140, 30, rx=14, sw=SWD),
              Ln("M-110,-80 Q-130,-180 -90,-270 M100,-120 Q120,-200 90,-260", sw=SWD - 3)], x, y, s, rot=rot)


def scroll(x0, y0, x1, y1, curl_y):
    """Long list held at the top (x0..x1 at y0) unrolling down to curl_y and curling."""
    p = [P(f"M{x0},{y0} L{x1},{y0} L{x1 + 30},{curl_y} Q{x1 + 70},{curl_y + 60} {x1 - 20},{curl_y + 70} "
           f"L{x0 - 60},{curl_y + 70} Q{x0 - 110},{curl_y + 20} {x0 - 30},{curl_y} Z")]
    p.append(E(x1 + 10, curl_y + 38, 36, 30, sw=SWD))
    yy = y0 + 50
    while yy < curl_y - 20:
        frac = (yy - y0) / (curl_y - y0)
        a = x0 + 30 - 30 * frac
        b = x1 - 30 + 30 * frac
        p.append(Ln(f"M{a},{yy} Q{(a+b)/2 - 30},{yy - 10} {(a+b)/2},{yy} Q{(a+b)/2 + 30},{yy + 10} {b},{yy}", sw=SWD - 3))
        yy += 48
    p.append(R(x0 - 12, y0 - 18, x1 - x0 + 24, 30, rx=15))
    return "".join(p)


def mrs_claus(x=0, y=0, s=1.0, flip=False):
    """Chibi Mrs. Claus: bun hair, round glasses, frilly cap, apron, holding a tray."""
    hy = -330
    head_extra = (C(-40, 15, 30, fill="none", sw=SWD - 1) + C(40, 15, 30, fill="none", sw=SWD - 1) +
                  Ln("M-10,12 Q0,4 10,12", sw=SWD - 2) +
                  P(scallop(0, -95, 95, 35, 10, 0.2), sw=SWD))
    body = girl(0, 0, 1.0, hair="bun", arms="down", extra_head=head_extra)
    apron = [P(f"M-48,{hy+118} L48,{hy+118} L62,{hy+290} Q0,{hy+305} -62,{hy+290} Z", sw=SWD),
             Ln(f"M-48,{hy+150} Q0,{hy+165} 48,{hy+150}", sw=SWD - 3),
             heart(0, hy + 240, 0.7)]
    tray = [R(-170, -145, 340, 26, rx=12)]
    for cx in (-120, -60, 0, 60, 120):
        tray.append(C(cx, -170, 26, sw=SWD))
        tray.append(Dot(cx - 8, -175, 4) + Dot(cx + 8, -165, 4))
    return G([body] + apron + tray, x, y, s, flip=flip)


def sleigh(x, y, s=1.0, inside=""):
    """Curly sleigh facing right, base (runner) at y=0. `inside` is drawn
    behind the body (Santa, presents)."""
    p = [inside,
         tube("M-270,70 L250,70 Q330,70 335,10 Q338,-35 300,-35", 16),
         Ln("M-180,0 L-180,70 M140,0 L140,70", sw=SW),
         P("M-250,-180 Q-290,-180 -285,-140 L-250,-30 Q-240,0 -200,0 L170,0 Q250,0 260,-80 "
           "Q268,-150 310,-170 Q345,-180 345,-140 Q340,-115 315,-120 Q290,-115 292,-80 "
           "Q290,30 170,30 L-205,30 Q-260,30 -275,-30 L-310,-150 Q-318,-200 -260,-205 Z"),
         Ln("M-240,-150 Q0,-120 230,-140", sw=SWD - 2),
         star(0, -70, 40, sw=SWD)]
    return G(p, x, y, s)


# --------------------------------------------------------------- pages

def santa_hello():
    return page([
        flakes([(90, 120), (260, 70), (920, 120), (120, 420)], 26),
        xmas_tree(790, 1020, 0.95),
        bauble(700, 760, 30), bauble(860, 820, 30), bauble(780, 600, 26), bauble(740, 920, 30), bauble(860, 950, 26),
        ground(1022, 30, 970, 10),
        santa(430, 1020, 1.35, arms="wave"),
        present(30, 1020, 170, 130), present(190, 1020, 110, 90),
        present(560, 1020, 120, 95),
    ])


def sleigh_ride():
    inside = (present(-60, -150, 120, 110) + present(40, -170, 100, 130) +
              santa(-130, 60, 0.82, arms="wave"))
    deer = reindeer(0, 0, 1.0, pose="fly")
    return page([
        moon_c(860, 130, 75),
        stars([(100, 100), (330, 70), (560, 140), (180, 330), (700, 300)], 20),
        # rooftops below
        house(40, 1080, 230, 160), house(330, 1080, 200, 210, chimney=False), house(620, 1080, 260, 170),
        G([Ln("M300,-60 Q420,-160 545,-150", sw=SWD),
           sleigh(0, 0, 1.0, inside=inside),
           G(deer, 640, 0, 0.62)], 270, 600, 0.85),
        Ln("M60,520 Q120,500 170,515 M90,560 Q140,545 190,558", sw=SWD),
    ])


def chimney_visit():
    roof = ("M0,1110 L0,760 L1000,560 L1000,1110 Z")
    tiles = "".join(Ln(f"M0,{820 + i*90} L1000,{620 + i*90}", sw=SWD - 3) for i in range(4))
    return page([
        moon_c(140, 140, 80),
        stars([(330, 90), (840, 110), (600, 200), (930, 330)], 22),
        P(roof), tiles,
        P("M0,760 L1000,560 L1000,600 Q900,630 800,610 Q700,650 600,630 Q500,670 400,650 "
          "Q300,690 200,670 Q100,710 0,700 Z", sw=SWD),
        santa(520, 690, 1.05, arms="up"),
        R(370, 460, 300, 330), R(345, 410, 350, 62, rx=10),
        *[Ln(f"M370,{530 + i*60} L670,{530 + i*60}", sw=SWD - 3) for i in range(4)],
        *[Ln(f"M{450 + (i % 2)*80},{470 + i*60} L{450 + (i % 2)*80},{530 + i*60} "
             f"M{590 + (i % 2)*-80},{470 + i*60} L{590 + (i % 2)*-80},{530 + i*60}", sw=SWD - 3) for i in range(5)],
        snow_cap(345, 695, 410, 30, 6),
        sack(800, 560, 0.62, rot=12),
    ])


def mrs_claus_cookies():
    return page([
        # window with snowy view
        R(80, 180, 260, 230, rx=10), Ln("M210,180 L210,410 M80,295 L340,295", sw=SWD),
        flakes([(140, 235), (280, 350)], 18),
        snow_cap(70, 350, 410, 16, 4),
        # shelf with jars
        R(620, 260, 300, 22, rx=6, sw=SWD),
        R(650, 170, 70, 90, rx=14, sw=SWD), R(660, 150, 50, 24, rx=6, sw=SWD - 2),
        R(760, 190, 60, 70, rx=12, sw=SWD), candy_cane(870, 258, 0.45),
        # oven
        R(640, 520, 300, 470, rx=16), R(670, 640, 240, 200, rx=14, sw=SWD),
        R(690, 570, 200, 22, rx=11, sw=SWD - 2),
        *[C(700 + i*60, 545, 12, sw=SWD - 3) for i in range(4)],
        R(700, 880, 180, 70, rx=10, sw=SWD),
        Ln("M690,740 L890,740", sw=SWD - 3),
        # counter + mixing bowl
        R(50, 820, 300, 40, rx=10), R(70, 860, 260, 140, sw=SWD),
        P("M110,820 Q115,740 200,735 Q285,740 290,820 Z", sw=SWD),
        tube("M240,760 L300,650", 14),
        Ln("M0,1000 L1000,1000", sw=SW),
        mrs_claus(470, 1000, 1.45),
    ])


def workshop_elf():
    return page([
        # wall shelves with toys
        R(70, 220, 360, 20, rx=6, sw=SWD), R(570, 220, 360, 20, rx=6, sw=SWD),
        ball(140, 172, 46), R(210, 130, 80, 90, rx=6, sw=SWD), R(300, 160, 60, 60, rx=6, sw=SWD),
        teddy(660, 220, 0.6), drum(820, 220, 0.6),
        R(70, 400, 280, 20, rx=6, sw=SWD),
        present(90, 400, 90, 70), C(250, 355, 45, sw=SWD), Ln("M215,355 L285,355", sw=SWD - 3),
        # elf behind bench
        G([elf(0, 0, 1.0, arms="wave", hair="pigtails"),
           tube("M135,-290 L160,-420", 16), R(110, -470, 110, 56, rx=10)], 470, 1000, 1.25),
        # bench
        R(150, 760, 700, 50, rx=10), R(190, 810, 40, 220, sw=SW), R(770, 810, 40, 220, sw=SW),
        R(230, 880, 540, 26, rx=6, sw=SWD),
        toy_train(620, 760, 1.0),
        R(250, 700, 70, 60, rx=6, sw=SWD), R(330, 715, 50, 45, rx=6, sw=SWD),
        Ln("M60,1030 L940,1030", sw=SW),
    ])


def wrapping_presents():
    swag = "".join(Ln(f"M{80 + i*210},150 Q{185 + i*210},230 {290 + i*210},150", sw=SWD) for i in range(4))
    paper = [R(380, 880, 260, 130, rx=10, sw=SWD)]
    paper += [star(430 + i*80, 925 + (i % 2)*40, 20, sw=SWD - 2) for i in range(3)]
    paper += [heart(470 + i*80, 975 - (i % 2)*40, 0.6) for i in range(2)]
    return page([
        swag, *[bauble(80 + i*210, 175, 22) for i in range(5)],
        present(390, 880, 240, 170), present(430, 680, 160, 120), present(470, 530, 80, 70),
        elf(200, 1010, 1.1, arms="down", hair="bob"),
        elf(800, 1010, 1.1, arms="up", hair="curly"),
        # roll of paper on the floor
        paper[0], *paper[1:],
        R(330, 950, 120, 60, rx=30), E(330, 980, 18, 30, sw=SWD),
        Ln("M40,1010 L960,1010", sw=SW),
        present(40, 1010, 110, 90), present(850, 1010, 110, 80),
    ])


def list_time():
    # North Pole: striped pole with a ball and two blank arrow signs
    pole = [R(80, 330, 44, 700, rx=8)]
    pole += [Ln(f"M80,{380 + i*80} L124,{350 + i*80}", sw=SWD - 2) for i in range(8)]
    pole += [C(102, 310, 34),
             P("M124,420 L300,420 L330,455 L300,490 L124,490 Z"),
             P("M80,560 L-60,560 L-90,595 L-60,630 L80,630 Z")]
    return page([
        flakes([(400, 100), (880, 140), (620, 80)], 26),
        pine(820, 1030, 1.15), pine(950, 1030, 0.7),
        *pole,
        ground(1032, 20, 980, 10),
        santa(480, 1030, 1.3, arms="hold"),
        scroll(400, 760, 560, 1040),
    ])


def reindeer_ready():
    by = -190
    harness = [
        P(f"M70,{by-130} Q140,{by-105} 205,{by-160} L218,{by-130} Q140,{by-70} 78,{by-100} Z", sw=SWD),
        bell(110, by - 72, 0.55), bell(160, by - 85, 0.55), bell(205, by - 115, 0.5),
        R(-40, by - 102, 55, 194, rx=12, sw=SWD), R(-48, by - 20, 70, 40, rx=8, sw=SWD - 2),
        P(f"M-120,{by-108} Q-40,{by-125} 40,{by-108} L40,{by-85} Q-40,{by-100} -120,{by-85} Z", sw=SWD),
    ]
    return page([
        moon_c(860, 140, 70),
        stars([(110, 110), (320, 80), (600, 160)], 22),
        G(sleigh(0, 0, 1.0, inside=present(-80, -150, 140, 120) + present(60, -170, 120, 140)), 210, 900, 0.62),
        ground(1012, 20, 980, 10),
        G([reindeer(0, 0, 1.0, pose="stand")] + harness, 560, 1010, 1.2),
        Ln("M435,700 Q500,760 600,820", sw=SWD),
    ])


def little_reindeer():
    return page([
        P("M20,760 Q250,640 520,720 Q760,800 980,690 L980,760 Q760,860 520,790 Q250,720 20,830 Z", sw=SWD),
        pine(110, 760, 0.9), pine(870, 730, 1.0), pine(960, 740, 0.6),
        snowman(250, 760, 0.38, hat="beanie", arms="down"),
        flakes([(120, 120), (330, 200), (560, 90), (800, 170), (900, 380), (150, 400), (720, 420)], 30),
        snowflake(840, 300, 44, sw=SWD),
        ground(1030, 20, 980, 10),
        reindeer(470, 1030, 1.45, pose="sit", extra_head=Ln("M110,78 Q125,92 140,80", sw=SWD)),
    ])


def sack_surprises():
    return page([
        # fireplace behind
        R(560, 300, 400, 60, rx=10), R(600, 360, 320, 360), R(660, 440, 200, 280, rx=90, sw=SWD),
        *[Ln(f"M600,{420 + i*70} L660,{420 + i*70} M860,{420 + i*70} L920,{420 + i*70}", sw=SWD - 3) for i in range(4)],
        P("M700,720 Q720,600 760,650 Q780,560 810,640 Q840,600 830,720 Z", sw=SWD),
        R(620, 230, 60, 70, rx=10, sw=SWD), R(820, 250, 50, 50, rx=10, sw=SWD),
        flakes([(120, 140), (320, 90), (470, 180)], 24),
        Ln("M20,1030 L980,1030", sw=SW),
        sack(330, 1020, 1.25, rot=-8),
        teddy(130, 1030, 0.95),
        ball(560, 960, 70),
        drum(760, 1030, 1.0),
        toy_train(470, 830, 0.9),
        present(860, 1030, 110, 90),
    ])


ITEMS = [
    ("Santa Says Ho Ho Ho", santa_hello, "Merry Christmas to you!"),
    ("Sleigh Ride Across the Sky", sleigh_ride, "Santa's sleigh flies all night long."),
    ("Chimney Visit on Christmas Eve", chimney_visit, "Down the chimney he goes!"),
    ("Mrs. Claus Bakes Cookies", mrs_claus_cookies, "Cookies taste best when shared."),
    ("Workshop Elf Builds Toys", workshop_elf, "Every toy is made with love."),
    ("Wrapping Presents With the Elves", wrapping_presents, "Giving is the best gift!"),
    ("List Time at the North Pole", list_time, "Have you been kind this year?"),
    ("Reindeer Gets Ready to Fly", reindeer_ready, "Up, up and away!"),
    ("Little Reindeer Plays in the Snow", little_reindeer, "Little ones love snow days!"),
    ("Sack Full of Surprises", sack_surprises, "Surprises make us smile!"),
]

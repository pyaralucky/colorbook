"""Snowy Fun (10) - kids, snowmen and winter play.

Built from the shared xmas_common characters (snowman, kid, snowflake ...).
"""
import math
from lib import *
from xmas_common import *


# ------------------------------------------------------------------ helpers

def wavy_bottom(x0, x1, y, n=4, dip=18):
    """Path segment from (x0,y) to (x1,y) with n downward snow bumps."""
    d = ""
    step = (x1 - x0) / n
    for i in range(n):
        xa, xb = x0 + step * (i + 0.5), x0 + step * (i + 1)
        d += f" Q{xa:.1f},{y + dip} {xb:.1f},{y}"
    return d


def pine(x, y, s=1.0):
    """Snowy fir tree, base centre at (x, y), about 520 tall."""
    p = [R(-28, -60, 56, 60, rx=6)]
    for w, top, bot in [(200, -260, -50), (160, -380, -200), (115, -500, -320)]:
        p.append(P(f"M{w},{bot}" + wavy_bottom(w, -w, bot, 4, 22) + f" L0,{top} Z"))
        # snow cap line near the top of each tier
        p.append(Ln(f"M{-w*0.42},{top + (bot-top)*0.42} Q{-w*0.2},{top + (bot-top)*0.55} 0,{top + (bot-top)*0.42} "
                    f"Q{w*0.2},{top + (bot-top)*0.55} {w*0.42},{top + (bot-top)*0.42}", sw=SWD - 2))
    return G(p, x, y, s)


def hill(x0, x1, y, h, base=1150):
    """Rounded white hill from x0 to x1 with its crest h above y, closed to base."""
    mx = (x0 + x1) / 2
    return Ln(f"M{max(x0, 30)},{y - (2*h*0.1 if x0 < 30 else 0)} Q{mx},{y - 2*h} {min(x1, 970)},{y}", sw=SW)


def ground(y, x0=40, x1=960, wav=16):
    from lib import ground as g
    return g(y, x0, x1, wav)


def flakes(pts, r=24):
    return "".join(snowflake(x, y, r) for x, y in pts)


def stars(pts, r=22):
    return "".join(star(x, y, r) for x, y in pts)


def mitten_hand(x, y, r=36, sw=SW):
    return C(x, y, r, sw=sw) + C(x + 24, y - 22, 14, sw=SWD)


def coat_body(x=0, y=0, s=1.0):
    """Puffy winter coat torso for sitting / lying kids (neck at y=-220)."""
    return G([P("M-60,-225 L60,-225 Q95,-150 90,-80 Q0,-60 -90,-80 Q-95,-150 -60,-225 Z"),
              Ln("M0,-215 L0,-80", sw=SWD - 2), C(-14, -170, 6, sw=SWD - 3), C(-14, -130, 6, sw=SWD - 3)], x, y, s)


def scarf(x=0, y=-222, s=1.0):
    return G([R(-62, -12, 124, 30, rx=14, sw=SWD), P("M20,12 L52,12 L58,80 L26,80 Z", sw=SWD),
              Ln("M30,64 L54,64", sw=SWD - 3)], x, y, s)


# ------------------------------------------------------------------ pages

def snowman_hello():
    items = [
        hill(-40, 560, 860, 70), hill(420, 1040, 880, 60),
        pine(140, 820, 0.8), pine(860, 840, 0.75),
        sun(840, 150, 48, 10), cloud(200, 150, 0.9),
        snowman(500, 1010, 1.15, hat="top", arms="up"),
        flakes([(120, 330), (300, 230), (720, 320), (880, 470), (90, 560), (640, 140)], 26),
        ground(1012, 60, 940, 10),
        E(160, 1060, 40, 14, sw=SWD), E(820, 1070, 46, 15, sw=SWD),
    ]
    return page(items)


def building_snowman():
    house = [R(560, 470, 340, 300), P("M535,480 L730,320 L925,480 Z"),
             P("M560,480 Q600,450 640,478 Q690,450 730,470 Q780,450 820,476 Q870,450 905,480 L925,480 L730,320 L535,480 Z", sw=SWD),
             R(610, 560, 90, 80, rx=8, sw=SWD), Ln("M655,560 L655,640 M610,600 L700,600", sw=SWD - 2),
             R(770, 620, 80, 150, rx=8, sw=SWD), Dot(835, 700, 6), R(790, 340, 50, 90)]
    items = [
        G(house, 40, -40, 1.0),
        pine(150, 760, 0.75),
        hill(-30, 1030, 760, 30),
        snowman(500, 1000, 0.95, hat="beanie", arms="up"),
        snowflake(800, 230, 26), snowflake(880, 160, 20),
        kid(200, 1010, 0.95, arms="wave", hair="pigtails", hat="beanie"),
        kid(800, 1010, 0.95, arms="wave", hair="curly", hat="beanie", flip=True),
    ]
    return page(items)


def sledding():
    sled_kid = [
        coat_body(0, 0, 1.0),
        tube("M40,-110 Q120,-100 170,-85", 50), R(155, -120, 60, 60, rx=18),        # legs forward + boot
        scarf(),
        girl(0, 0, 1.0, hair="bob", body="none", arms="up",
             extra_head=(P("M-112,-20 Q-110,-145 0,-150 Q110,-145 112,-20 Z") + R(-120, -40, 240, 44, rx=22) +
                         pompom(0, -150, 28))),
    ]
    sled = [
        P("M-170,-60 L230,-60 Q300,-60 300,-130 Q300,-170 265,-165 Q255,-120 230,-110 L-170,-110 Q-195,-85 -170,-60 Z"),
        Ln("M-120,-60 L-120,-20 M150,-60 L150,-20", sw=SW),
        P("M-200,-20 L240,-20 Q300,-20 310,-60 Q290,-40 240,-38 L-200,-38 Z", sw=SWD),
    ]
    rider = G([G(sled_kid, 20, -40, 0.9), G(sled, 0, 0, 1.0)], 0, 0, 1.0)
    items = [
        pine(140, 420, 0.6), pine(270, 470, 0.5),
        sun(860, 130, 46, 10), cloud(560, 130, 0.8),
        Ln("M30,385 Q300,420 600,700 Q800,880 970,950", sw=SW),        # slope
        G(rider, 520, 720, 1.0, rot=28),
        Ln("M180,560 L300,600 M150,630 L270,670 M200,700 L300,730", sw=SWD),         # speed lines
        flakes([(700, 300), (880, 420), (420, 230), (110, 760)], 24),
        pine(880, 830, 0.55),
    ]
    return page(items)


def ice_skating():
    skater = [
        kid(0, 0, 1.0, arms="up", hair="long", hat="beanie"),
        # skate blades under the shoes
        Ln("M-75,14 L0,14 M0,14 Q8,14 10,4", sw=SWD), Ln("M5,14 L75,14 Q83,14 85,4", sw=SWD),
        Ln("M-50,0 L-50,14 M-25,0 L-25,14 M28,0 L28,14 M52,0 L52,14", sw=SWD - 2),
        scarf(0, -222, 1.0),
    ]
    items = [
        hill(-40, 520, 640, 80), hill(380, 1040, 660, 70),
        pine(110, 640, 0.75), pine(260, 620, 0.55), pine(780, 640, 0.65), pine(910, 660, 0.8),
        E(500, 900, 470, 190),                                                       # frozen pond
        Ln("M200,960 Q320,1020 440,980 Q560,940 680,990", sw=SWD - 2),
        Ln("M280,860 Q330,840 380,860", sw=SWD - 3), Ln("M640,840 Q700,820 760,850", sw=SWD - 3),
        G(skater, 500, 980, 1.25, rot=-6),
        flakes([(160, 200), (380, 120), (640, 180), (860, 260), (520, 300)], 24),
        cloud(820, 120, 0.7),
    ]
    return page(items)


def snow_angel():
    angel_imprint = P(
        "M0,-560 Q-150,-560 -170,-430 Q-330,-470 -320,-330 Q-310,-220 -150,-250 Q-200,-120 -230,10 "
        "Q-120,60 0,40 Q120,60 230,10 Q200,-120 150,-250 Q310,-220 320,-330 Q330,-470 170,-430 "
        "Q150,-560 0,-560 Z")
    lines = Ln("M-200,-420 Q-260,-380 -270,-300 M200,-420 Q260,-380 270,-300 M-160,-60 Q-180,-20 -190,0 "
               "M160,-60 Q180,-20 190,0", sw=SWD - 3)
    lying_kid = kid(0, 0, 1.0, arms="up", hair="pigtails", hat="beanie", eyes="closed")
    fence = []
    for i in range(9):
        fx = 60 + i * 110
        fence.append(P(f"M{fx},360 L{fx},250 L{fx+30},220 L{fx+60},250 L{fx+60},360 Z"))
    fence.append(R(40, 270, 920, 26, rx=6, sw=SWD))
    fence.append(R(40, 320, 920, 26, rx=6, sw=SWD))
    items = [
        cloud(220, 110, 0.8), sun(820, 110, 40, 10),
        *fence,
        Ln("M40,385 Q500,350 960,385", sw=SW),                          # snowy garden
        G([angel_imprint, lines, G(lying_kid, 0, 0, 0.98)], 500, 1010, 1.15),
        flakes([(110, 470), (890, 470), (120, 980), (890, 1000)], 26),
    ]
    return page(items)


def skiing():
    skier = [
        # skis and poles behind the kid
        R(-170, 8, 340, 24, rx=12), P("M170,8 Q215,0 220,-28 Q205,-5 170,8 Z", sw=SWD),
        Ln("M-95,-125 L-140,10 M95,-125 L60,10", sw=SWD + 1),
        C(-140, 10, 10, sw=SWD - 2), C(60, 10, 10, sw=SWD - 2),
        kid(0, 0, 1.0, arms="down", hair="bob", hat="beanie"),
        scarf(0, -222, 1.0),
        R(-56, -150, 112, 26, rx=10, sw=SWD - 2),                                    # little goggles band-free belt
    ]
    mountains = [
        P("M-40,700 L220,280 L480,700 Z"), P("M160,410 L220,280 L285,410 Q250,385 220,420 Q190,385 160,410 Z", sw=SWD),
        P("M330,700 L620,220 L920,700 Z"), P("M545,345 L620,220 L700,345 Q660,320 620,360 Q580,320 545,345 Z", sw=SWD),
        P("M720,700 L900,400 L1060,700 Z"),
    ]
    items = [
        *mountains,
        cloud(380, 140, 0.8), sun(870, 140, 44, 10),
        P("M30,620 Q300,640 600,820 Q820,950 970,990 L970,700 L30,700 Z", sw=0), Ln("M30,620 Q300,640 600,820 Q820,950 970,990", sw=SW),
        pine(120, 760, 0.55), pine(250, 720, 0.45),
        Ln("M240,720 Q380,780 470,830", sw=SWD - 2), Ln("M260,760 Q400,820 480,870", sw=SWD - 2),
        G(skier, 580, 860, 1.05, rot=22),
        pine(890, 1020, 0.5),
        flakes([(820, 300), (460, 470)], 22),
    ]
    return page(items)


def snowball_fun():
    fort = []
    for row in range(3):
        for i in range(4 - (row % 2)):
            bx = 600 + i * 95 + (row % 2) * 47
            fort.append(R(bx, 900 - row * 70, 90, 66, rx=26))
    thrower = [kid(0, 0, 1.0, arms="wave", hair="bob", hat="beanie"), scarf(0, -222), C(140, -300, 34)]
    hider = kid(0, 0, 1.0, arms="up", hair="curly", hat="beanie", flip=True)
    items = [
        pine(470, 700, 0.6), pine(90, 640, 0.55), pine(930, 640, 0.6),
        cloud(300, 130, 0.8), cloud(760, 160, 0.6),
        hill(-40, 1040, 760, 40),
        G(hider, 790, 960, 0.95),
        *fort,
        G(thrower, 230, 1030, 1.05),
        C(470, 380, 32), Ln("M410,385 L360,395 M412,410 L370,430", sw=SWD),           # flying snowball
        C(640, 300, 28), Ln("M690,310 L740,320 M688,330 L728,345", sw=SWD),
        flakes([(120, 260), (520, 180), (900, 300)], 22),
        E(470, 1080, 60, 18, sw=SWD), C(440, 1060, 22, sw=SWD), C(490, 1062, 20, sw=SWD),  # snowball pile
    ]
    return page(items)


def cosy_cabin():
    logs = "".join(Ln(f"M210,{y} L790,{y}", sw=SWD - 2) for y in range(660, 960, 50))
    cabin = [
        R(640, 340, 70, 180, rx=6), R(625, 320, 100, 36, rx=10),                      # chimney
        R(200, 600, 600, 380, rx=10), logs,
        P("M150,620 L500,350 L850,620 Z"),
        P("M150,620 Q190,650 230,622 Q280,655 330,620 Q380,655 430,622 Q480,655 530,620 Q580,655 630,622 "
          "Q680,655 730,620 Q780,655 830,622 L850,620 L500,350 Z", sw=SWD),
        P("M430,540 Q500,470 570,540 L570,560 L430,560 Z", sw=SWD),                   # round attic window
        R(440, 760, 120, 220, rx=14), Dot(540, 870, 7),
        C(500, 800, 34, sw=SWD), C(500, 800, 16, sw=SWD - 2),                        # door wreath
        R(250, 700, 130, 110, rx=10), Ln("M315,700 L315,810 M250,755 L380,755", sw=SWD - 2),
        R(620, 700, 130, 110, rx=10), Ln("M685,700 L685,810 M620,755 L750,755", sw=SWD - 2),
        P("M240,700 Q315,670 390,700 L390,690 Q315,655 240,690 Z", sw=SWD - 2),
        P("M610,700 Q685,670 760,700 L760,690 Q685,655 610,690 Z", sw=SWD - 2),
    ]
    smoke = [C(690, 280, 30), C(720, 220, 38), C(680, 150, 44)]
    items = [
        moon(160, 150, 60), stars([(330, 120), (470, 200), (860, 120), (920, 300), (90, 330)], 22),
        pine(80, 980, 0.7), pine(930, 980, 0.75),
        *smoke, *cabin,
        Ln("M40,982 Q500,955 960,982", sw=SW),
        Ln("M440,975 L380,1090 M560,975 L620,1090", sw=SWD),                        # path
        snowman(860, 1080, 0.3, hat="beanie", arms="down"),
    ]
    return page(items)


def _mitten(pattern):
    m = [
        P("M-90,60 L-100,-150 Q-105,-260 0,-265 Q100,-262 100,-150 L95,60 Z"),
        P("M-98,-80 Q-200,-110 -190,-190 Q-175,-250 -100,-180 Z"),                     # thumb
        R(-115, 50, 230, 80, rx=24),                                                  # cuff
        Ln("M-80,60 L-80,120 M-40,60 L-40,128 M0,60 L0,130 M40,60 L40,128 M80,60 L80,120", sw=SWD - 3),
    ]
    if pattern == "heart":
        m += [heart(0, -110, 2.0, sw=SWD), Ln("M-95,-10 Q0,10 95,-10 M-100,-200 Q0,-180 100,-200", sw=SWD - 2)]
    else:
        m += [snowflake(0, -110, 55), Ln("M-95,-10 Q0,10 95,-10 M-100,-200 Q0,-180 100,-200", sw=SWD - 2)]
    return m


def mittens():
    items = [
        Ln("M300,840 Q500,1060 700,840", sw=SWD),                                     # joining string
        G(_mitten("heart"), 300, 700, 1.25, rot=-12),
        G(_mitten("flake"), 700, 700, 1.25, rot=12, flip=True),
        snowflake(150, 200, 70, sw=SWD), snowflake(500, 160, 55, sw=SWD), snowflake(850, 220, 70, sw=SWD),
        snowflake(110, 1020, 50, sw=SWD), snowflake(890, 1030, 50, sw=SWD),
        C(150, 200, 16, sw=SWD - 2), C(850, 220, 16, sw=SWD - 2), C(500, 160, 12, sw=SWD - 2),
        star(500, 1030, 28),
    ]
    return page(items)


def winter_train():
    def wagon_wheels(x0, x1, y):
        return wheel_(x0, y) + wheel_(x1, y)

    def wheel_(x, y, r=40):
        return C(x, y, r) + C(x, y, r * 0.35, sw=SWD - 2)

    engine = [
        P("M-60,-150 L-60,-300 Q-60,-320 -40,-320 L60,-320 Q80,-320 80,-300 L80,-150 Z"),   # cab
        R(-40, -300, 100, 80, rx=12, sw=SWD),
        R(-80, -335, 180, 30, rx=12),                                                       # cab roof
        R(80, -230, 230, 100, rx=46),                                                       # boiler
        R(230, -330, 50, 100, rx=6), P("M215,-345 L295,-345 L280,-325 L230,-325 Z", sw=SWD),  # chimney
        C(140, -240, 22, sw=SWD), R(310, -200, 22, 50, rx=8, sw=SWD),                       # dome + lamp
        R(-80, -150, 420, 40, rx=12),
        P("M340,-110 L400,-50 L340,-50 Z", sw=SWD),                                          # cow catcher
        wheel_(-20, -60, 52), wheel_(120, -55, 46), wheel_(240, -55, 46),
        Ln("M-20,-60 L240,-55", sw=SWD),
    ]
    driver = kid(10, -230, 0.45, arms="wave", hair="pigtails", hat="beanie")
    wagon1 = [R(-130, -170, 260, 100, rx=12), present(-110, -170, 110, 80, 1.0), present(10, -170, 90, 110, 1.0),
              wagon_wheels(-70, 70, -55)]
    wagon2 = [R(-130, -170, 260, 100, rx=12), xmas_tree(0, -170, 0.42), wagon_wheels(-70, 70, -55)]
    train = [
        G(wagon2, -480, 0), Ln("M-350,-110 L-330,-110", sw=SW),
        G(wagon1, -200, 0), Ln("M-70,-110 L-80,-110", sw=SW),
        driver,
        *engine,
    ]
    smoke = [C(870, 390, 40), C(820, 320, 50), C(740, 260, 58)]
    items = [
        hill(-40, 600, 640, 60), hill(380, 1040, 620, 60),
        pine(110, 620, 0.5), pine(890, 610, 0.5),
        cloud(220, 140, 0.8), snowflake(860, 160, 26), snowflake(420, 120, 22),
        *smoke,
        G(train, 575, 900, 0.92),
        Ln("M20,912 L980,912", sw=SW),
        *[R(40 + i * 90, 918, 56, 22, rx=5, sw=SWD - 2) for i in range(11)],
                flakes([(120, 1020), (500, 1030), (880, 1020)], 22),
    ]
    return page(items)


ITEMS = [
    ("Snowman Says Hello", snowman_hello, "Snow much fun!"),
    ("Building a Snowman Together", building_snowman, "Teamwork makes it easy!"),
    ("Sledding Down the Hill", sledding, "Wheee! Hold on tight!"),
    ("Ice Skating on the Pond", ice_skating, "Glide and twirl!"),
    ("Snow Angel in the Garden", snow_angel, "You are a little star!"),
    ("Skiing Down the Mountain", skiing, "Go, go, go!"),
    ("Snowball Fun With Friends", snowball_fun, "Play fair and have fun!"),
    ("Cosy Cabin in the Woods", cosy_cabin, "Home is where the heart is."),
    ("Mittens and Snowflakes", mittens, "No two snowflakes are the same!"),
    ("Winter Train Through the Snow", winter_train, "All aboard for Christmas!"),
]

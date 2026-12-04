"""Unicorns (10): the book's opening section.

Every unicorn is built from mag_common.unicorn() so the whole book matches.
Raised-hoof poses swap the near front leg of the standing pose.
"""
import math
from lib import *
from mag_common import *


# ================================================================ helpers

def _swap_leg(svg, new_leg):
    """Replace the near front leg of a standing unicorn (by = -190)."""
    old = tube("M100,-130 L106,-40", 60) + R(72, -48, 68, 48, rx=15)
    assert old in svg, "standing near-front leg not found"
    return svg.replace(old, new_leg)


def raised_hoof_leg(tip=(235, -250)):
    """Near front leg lifted forward/up, ending in a hoof at `tip`."""
    tx, ty = tip
    ang = math.degrees(math.atan2(ty - (-130), tx - 110))
    return (tube(f"M108,-130 Q{(108 + tx) / 2 + 10},{-130 + 10} {tx},{ty}", 58) +
            G(R(-26, -34, 52, 68, rx=15), tx, ty, 1, rot=ang + 90))


def unicorn_wave(tip=(235, -250), **kw):
    """Standing unicorn with the near front hoof raised (waving / holding)."""
    kw.setdefault("pose", "stand")
    return _swap_leg(unicorn(**kw), raised_hoof_leg(tip))


def castle(x, y, s=1.0):
    """Fairy-tale castle, base centre (x, y), about 520 wide x 640 tall."""
    p = []
    # side towers (back)
    for tx in (-210, 210):
        p += [R(tx - 55, -400, 110, 400), P(f"M{tx-72},-400 L{tx},-540 L{tx+72},-400 Z"),
              Ln(f"M{tx},-540 L{tx},-600", sw=SWD), P(f"M{tx},-600 L{tx+55},-585 L{tx},-570 Z", sw=SWD - 1),
              R(tx - 22, -330, 44, 66, rx=22, sw=SWD)]
    # main keep
    p.append(R(-160, -330, 320, 330))
    for i in range(6):                                         # battlements
        p.append(R(-160 + i * 56, -370, 40, 44, sw=SWD))
    p.append(R(-160, -340, 320, 14, sw=SWD))
    # centre tower
    p += [R(-60, -500, 120, 170), P("M-80,-500 L0,-660 L80,-500 Z"),
          Ln("M0,-660 L0,-720", sw=SWD), P("M0,-720 L60,-704 L0,-688 Z", sw=SWD - 1),
          C(0, -425, 30, sw=SWD), Ln("M0,-455 L0,-395 M-30,-425 L30,-425", sw=SWD - 3)]
    # door + windows
    p += [P("M-60,0 L-60,-110 Q0,-175 60,-110 L60,0 Z"), Ln("M0,0 L0,-140", sw=SWD - 2),
          R(-125, -240, 44, 66, rx=22, sw=SWD), R(81, -240, 44, 66, rx=22, sw=SWD),
          Ln("M-160,-60 L-60,-60 M60,-60 L160,-60", sw=SWD - 3)]
    return G(p, x, y, s)


def snowflake(x, y, r=26, sw=SWD - 2):
    out = []
    for i in range(3):
        a = math.radians(i * 60)
        dx, dy = r * math.cos(a), r * math.sin(a)
        out.append(Ln(f"M{x-dx:.1f},{y-dy:.1f} L{x+dx:.1f},{y+dy:.1f}", sw=sw))
    return "".join(out) + C(x, y, r * 0.18, sw=sw - 1)


def snowman(x, y, s=1.0):
    return G([C(0, -110, 110), C(0, -290, 80), eye(-26, -305, 0.8), eye(26, -305, 0.8),
              P("M0,-285 L60,-275 L0,-265 Z", sw=SWD), smile(0, -258, 22),
              C(0, -140, 10, sw=SWD - 2), C(0, -90, 10, sw=SWD - 2),
              R(-62, -370, 124, 22, rx=6), R(-42, -450, 84, 84, rx=8),
              Ln("M-100,-150 L-190,-210 M-160,-190 L-185,-235 M100,-150 L190,-210 M160,-190 L185,-235", sw=SWD)],
             x, y, s)


def zee(x, y, s=1.0):
    """Outlined zigzag 'z' shape for sleeping (a drawn shape, not a letter of text)."""
    return P("M0,0 L60,0 L60,14 L22,52 L62,52 L62,66 L0,66 L0,52 L38,14 L0,14 Z", sw=SWD - 1) \
        .replace("<path", f'<path transform="translate({x} {y}) scale({s})"', 1)


def balloon(x, y, r=60, string_to=None, heart_shape=False):
    """Balloon centre (x, y); string ends at string_to (x, y)."""
    out = []
    if string_to:
        sx, sy = string_to
        out.append(Ln(f"M{x},{y + r + 14} Q{x - 25},{(y + r + sy) / 2} {sx},{sy}", sw=SWD - 2))
    if heart_shape:
        k = r / 60
        out.append(P(f"M{x},{y + 58*k} C{x - 90*k},{y - 5*k} {x - 60*k},{y - 75*k} {x},{y - 35*k} "
                     f"C{x + 60*k},{y - 75*k} {x + 90*k},{y - 5*k} {x},{y + 58*k} Z"))
        out.append(P(f"M{x - 9},{y + 58*k + 14} L{x},{y + 58*k} L{x + 9},{y + 58*k + 14} Z", sw=SWD - 2))
    else:
        out.append(E(x, y, r * 0.88, r))
        out.append(P(f"M{x - 10},{y + r + 14} L{x},{y + r} L{x + 10},{y + r + 14} Z", sw=SWD - 2))
        out.append(Ln(f"M{x - r*0.45},{y - r*0.35} Q{x - r*0.4},{y - r*0.65} {x - r*0.1},{y - r*0.72}", sw=SWD - 3))
    return "".join(out)


def hills(y, x0=40, x1=960):
    return P(f"M{x0},{y} Q{x0 + 160},{y - 120} {x0 + 330},{y - 40} Q{x0 + 480},{y - 140} "
             f"{x0 + 650},{y - 50} Q{x1 - 120},{y - 120} {x1},{y - 30} L{x1},{y + 60} L{x0},{y + 60} Z")


def scarf():
    """Scarf round a standing unicorn's neck (unicorn coordinates, by = -190)."""
    return (P("M48,-350 Q130,-300 222,-352 L214,-300 Q130,-252 58,-300 Z") +
            P("M92,-298 L66,-178 Q86,-172 104,-176 L126,-290 Z") +
            Ln("M72,-178 L70,-158 M86,-176 L86,-156 M100,-176 L102,-156", sw=SWD - 2) +
            Ln("M100,-336 L96,-288 M150,-326 L148,-276", sw=SWD - 3))


def nightcap():
    """Floppy sleeping cap for the head (head coordinates)."""
    return (P("M-95,-70 Q-60,-150 30,-125 Q-40,-200 -150,-215 Q-120,-150 -95,-70 Z") +
            C(-158, -218, 26) + P("M-110,-60 Q-30,-130 45,-108 L50,-88 Q-30,-108 -100,-40 Z"))


def bow():
    """Hair bow on the mane (head coordinates)."""
    return (P("M-70,-100 L-130,-140 L-130,-60 Z") + P("M-70,-100 L-10,-140 L-10,-60 Z") + C(-70, -100, 20))


# ================================================================== pages

def unicorn_hello():
    """Unicorn waving a hoof hello, a tree, hearts and a butterfly."""
    return page([
        hills(1000, 20, 980),
        tree(830, 960, 1.3),
        bush(130, 1000, 1.1),
        cloud(200, 180, 0.9), sun(820, 170, 55),
        G(unicorn_wave(tip=(250, -290), mouth="open"), 420, 1000, 1.0),
        heart(730, 400, 1.6), heart(800, 300, 1.0),
        butterfly(150, 420, 1.1, rot=-10),
        flower(170, 1090, 0.9), flower(610, 1090, 0.9), tulip(900, 1085, 0.9),
    ])


def rainbow_jump():
    """Unicorn leaping high in front of a big rainbow."""
    return page([
        rainbow(500, 760, r=440, bands=4, band=52),
        P("M40,1080 Q250,960 480,1040 Q720,1110 960,1000 L960,1110 L40,1110 Z"),
        G(unicorn(mouth="open"), 470, 880, 0.95, rot=-14),
        Ln("M120,900 L40,900 M140,960 L60,960 M120,1020 L60,1020", sw=SWD),
        sparkle(150, 220, 34), sparkle(860, 230, 28), sparkle(880, 600, 22), sparkle(110, 600, 24),
        star(500, 120, 30),
    ])


def sleepy_cloud():
    """Unicorn asleep in a nightcap on a big fluffy cloud, with zzz shapes and a moon."""
    return page([
        moon(820, 190, 85),
        star(170, 160, 30), star(300, 300, 20), star(640, 120, 22),
        cloud(500, 900, 3.6),
        G(unicorn(pose="lie", eyes="sleepy", mouth="none", extra_head=nightcap()), 440, 720, 0.9),
        cloud(250, 925, 1.3), cloud(760, 935, 1.2),
        zee(720, 330, 1.2), zee(800, 250, 0.9), zee(860, 330, 0.7),
    ])


def flower_crown_unicorn():
    """Unicorn wearing a flower crown in a meadow full of flowers."""
    return page([
        hills(960, 20, 980),
        cloud(220, 170, 0.9), sun(810, 160, 55),
        flower(110, 990, 1.3, stem=120), tulip(880, 990, 1.3),
        G(unicorn(extra_head=flower_crown()), 450, 1000, 1.0),
        flower(150, 1100, 1.0), flower(400, 1100, 0.9), tulip(640, 1100, 1.0), flower(880, 1100, 1.0),
        butterfly(820, 430, 1.0, rot=12),
    ])


def royal_castle():
    """Unicorn wearing a crown in front of a fairy-tale castle."""
    return page([
        castle(690, 900, 0.95),
        cloud(190, 160, 0.9),
        P("M20,900 Q300,850 560,900 Q800,940 980,890 L980,1110 L20,1110 Z"),
        P("M560,1110 Q620,980 690,900 Q700,1000 820,1110 Z"),            # path to the door
        G(unicorn(extra_head=crown(x=-40, y=-105, s=0.85)), 300, 1030, 0.95),
        sparkle(120, 400, 26), sparkle(470, 160, 22),
    ])


def star_wish():
    """Unicorn sitting with eyes closed, wishing on a big shooting star."""
    return page([
        P("M20,1000 Q250,900 520,980 Q760,1050 980,960 L980,1110 L20,1110 Z"),
        Ln("M300,330 Q500,250 640,200", sw=SWD), Ln("M330,380 Q520,300 650,250", sw=SWD - 2),
        star(760, 200, 115, sw=SW, rot=10),
        sparkle(340, 340, 26), sparkle(420, 270, 18), sparkle(900, 420, 24), sparkle(140, 220, 28),
        star(150, 520, 26), star(880, 620, 20),
        G(unicorn(pose="sit", eyes="closed"), 400, 1040, 1.0),
        heart(860, 900, 1.2), flower(120, 1080, 0.9),
    ])


def mommy_baby():
    """A big unicorn and a baby unicorn nuzzling noses, with a heart."""
    return page([
        hills(1010, 20, 980),
        cloud(160, 170, 0.8), sun(850, 160, 50),
        tree(880, 820, 1.0),
        G(unicorn(), 280, 1000, 0.9),
        G(unicorn(mouth="smile"), 820, 1000, 0.55, flip=True),
        heart(612, 520, 2.0),
        flower(120, 1090, 0.8), flower(560, 1095, 0.8), tulip(950, 1090, 0.8),
    ])


def winter_snow():
    """Unicorn in a cosy scarf beside a snowman, with snowflakes."""
    flakes = [(130, 160), (330, 110), (560, 170), (800, 120), (170, 450), (900, 420), (520, 330), (720, 300)]
    return page([
        P("M20,960 Q260,880 520,950 Q760,1010 980,930 L980,1110 L20,1110 Z"),
        P("M40,960 L110,820 L180,960 Z"), P("M60,880 L110,760 L160,880 Z"),       # snowy pine
        snowman(820, 1000, 0.95),
        G([unicorn(), scarf()], 360, 1030, 0.92),
        *[snowflake(x, y, 30) for x, y in flakes],
    ])


def goodnight_stars():
    """Unicorn lying down to sleep under a big moon and lots of stars."""
    return page([
        moon(500, 210, 110),
        star(160, 140, 34), star(830, 150, 36), star(280, 330, 22), star(720, 340, 24),
        star(120, 480, 20), star(900, 470, 22),
        sparkle(380, 120, 22), sparkle(640, 110, 20),
        P("M20,960 Q280,860 540,930 Q780,990 980,900 L980,1110 L20,1110 Z"),
        G(unicorn(pose="lie", eyes="sleepy"), 470, 980, 1.0),
        flower(120, 1080, 0.8), tulip(880, 1080, 0.8),
    ])


def balloon_float():
    """Unicorn holding a bunch of heart and round balloons."""
    hx, hy = 470 + 250 * 0.92, 1010 - 280 * 0.92          # raised hoof position on the page
    return page([
        P("M20,1000 Q280,930 520,990 Q760,1050 980,970 L980,1110 L20,1110 Z"),
        cloud(150, 400, 0.8), cloud(880, 560, 0.7),
        balloon(560, 220, 70, (hx, hy - 10)),
        balloon(720, 160, 75, (hx, hy - 10), heart_shape=True),
        balloon(860, 300, 65, (hx, hy - 10)),
        balloon(690, 380, 60, (hx, hy - 10), heart_shape=True),
        G(unicorn_wave(tip=(250, -280), mouth="open"), 470, 1010, 0.92),
        sparkle(150, 200, 26), sparkle(330, 120, 20),
        flower(140, 1085, 0.8), tulip(860, 1080, 0.8),
    ])


ITEMS = [
    ("Unicorn Says Hello", unicorn_hello, "You are one of a kind!"),
    ("Rainbow Unicorn Jumps High", rainbow_jump, "Dream big and reach high!"),
    ("Sleepy Unicorn on a Cloud", sleepy_cloud, "It's okay to rest when you're tired."),
    ("Flower Crown Unicorn", flower_crown_unicorn, "You make the world bloom!"),
    ("Royal Unicorn and the Castle", royal_castle, "You are brave and strong!"),
    ("Star Unicorn Makes a Wish", star_wish, "Make a wish and believe!"),
    ("Mommy and Baby Unicorn", mommy_baby, "You are loved so much!"),
    ("Winter Unicorn in the Snow", winter_snow, "Every snowflake is special, just like you!"),
    ("Goodnight Unicorn Under the Stars", goodnight_stars, "Sweet dreams, little star!"),
    ("Balloon Unicorn Floats Up", balloon_float, "Let your happiness float high!"),
]

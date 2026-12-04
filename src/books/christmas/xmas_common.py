"""Shared characters for the Christmas book (black outline on white, lib style).

House rules for every page:
  * Original chibi characters. Santa, elves, reindeer and snowmen are traditional
    folklore - but do NOT copy any trademarked character: no named or
    glowing-red-nose reindeer, no famous snowman with a corncob pipe and
    button nose, no green grumpy holiday creature, no film elves.
  * No religious scenes (keeps the book for every family).
  * Big open areas to colour, thick lines (SW / SWD), white fills only, no text
    (Santa's list / letters are drawn as wavy lines, never letters).
"""
import math
from lib import *
from books.unicorns.mag_common import tube, sparkle, girl, rainbow  # noqa: F401  (shared with Book 4)


def scallop(cx, cy, rx, ry, n=10, bump=0.18, start=0, end=360, close=True):
    """Bumpy cloud/beard/fur outline around an ellipse arc."""
    pts = []
    for i in range(n + 1):
        a = math.radians(start + (end - start) * i / n)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ox, oy = mx - cx, my - cy
        k = 1 + bump
        d += f" Q{cx + ox*k:.1f},{cy + oy*k:.1f} {x1:.1f},{y1:.1f}"
    return d + (" Z" if close else "")


def pompom(x, y, r=26):
    return P(scallop(x, y, r, r, 8, 0.25))


# ------------------------------------------------------------------ Santa
def santa(x=0, y=0, s=1.0, arms="down", eyes="open", flip=False, sack=False, col=None):
    """Chibi Santa facing the viewer, feet at y=0, about 600 units tall.
    arms: 'down' | 'wave' | 'up' | 'hold' (both hands forward at belly height)."""
    c = dict(coat=PAPER, fur=PAPER, belt=PAPER, buckle=PAPER, boot=PAPER, skin=PAPER, beard=PAPER, mitt=PAPER, sack=PAPER, nose=PAPER)
    c.update(col or {})
    p = []
    if sack:
        p += [P("M-250,-60 Q-300,-250 -170,-300 Q-120,-330 -100,-300 Q-60,-200 -90,-60 Q-170,-30 -250,-60 Z", fill=c["sack"]),
              Ln("M-170,-300 Q-150,-280 -120,-305", sw=SWD)]
    # boots + legs
    p += [tube("M-50,-140 L-52,-50", 60, fill=c["coat"]), tube("M50,-140 L52,-50", 60, fill=c["coat"]),
          P("M-95,-60 L-15,-60 L-15,0 L-110,0 Q-125,-30 -95,-60 Z", fill=c["boot"]),
          P("M95,-60 L15,-60 L15,0 L110,0 Q125,-30 95,-60 Z", fill=c["boot"])]
    # arms behind body when down
    def arm(side, kind):
        sx = side
        if kind == "down":
            return tube(f"M{95*sx},-300 Q{150*sx},-250 {150*sx},-185", 56, fill=c["coat"]), (150*sx, -170)
        if kind == "up":
            return tube(f"M{95*sx},-300 Q{170*sx},-330 {190*sx},-410", 56, fill=c["coat"]), (195*sx, -425)
        if kind == "hold":
            return tube(f"M{95*sx},-300 Q{150*sx},-250 {90*sx},-205", 56, fill=c["coat"]), (78*sx, -200)
    kinds = {"down": ("down", "down"), "wave": ("down", "up"), "up": ("up", "up"), "hold": ("hold", "hold")}[arms]
    arm_parts = [arm(-1, kinds[0]), arm(1, kinds[1])]
    # coat
    p.append(P("M-100,-335 Q-150,-250 -150,-130 L150,-130 Q150,-250 100,-335 Q0,-360 -100,-335 Z", fill=c["coat"]))
    p.append(R(-165, -150, 330, 50, rx=25, fill=c["fur"]))                                   # bottom fur trim
    p.append(R(-24, -330, 48, 190, rx=20, sw=SWD, fill=c["fur"]))                            # front fur strip
    p.append(R(-150, -250, 300, 38, rx=8, fill=c["belt"]))                                    # belt
    p.append(R(-34, -258, 68, 54, rx=10, sw=SWD, fill=c["buckle"]) + R(-16, -242, 32, 22, rx=5, sw=SWD - 2, fill=c["belt"]))
    for a, hand in arm_parts:
        p.append(a)
        p.append(C(hand[0], hand[1], 36, fill=c["mitt"]) + C(hand[0] + (22 if hand[0] > 0 else -22), hand[1] - 22, 15, fill=c["mitt"]))
    # head: face, beard, moustache, hat
    p.append(C(0, -420, 88, fill=c["skin"]))
    p.append(P(scallop(0, -395, 112, 120, 12, 0.16, 10, 170, close=False) +
               " Q60,-400 0,-395 Q-60,-400 " + f"{112*math.cos(math.radians(170)):.1f},{-395 + 120*math.sin(math.radians(170)):.1f} Z", fill=c["beard"]))
    if eyes == "open":
        p += [eye(-32, -430, 0.9), eye(32, -430, 0.9)]
    else:
        p += [closed_eye(-32, -427, 0.9), closed_eye(32, -427, 0.9)]
    p += [cheek(-60, -402), cheek(60, -402)]
    p += [P("M0,-405 Q-30,-425 -62,-400 Q-70,-380 -48,-378 Q-25,-385 0,-395 Z", sw=SWD, fill=c["beard"]),
          P("M0,-405 Q30,-425 62,-400 Q70,-380 48,-378 Q25,-385 0,-395 Z", sw=SWD, fill=c["beard"]),
          C(0, -412, 17, sw=SWD, fill=c["nose"]), smile(0, -372, 16, sw=SWD - 2)]
    p.append(P("M-92,-490 Q-80,-580 10,-595 Q110,-610 150,-520 Q115,-560 70,-550 Q90,-520 92,-490 Z", fill=c["coat"]))
    p.append(pompom(152, -515, 30).replace('fill="#fff"', f'fill="{c["fur"]}"'))
    p.append(R(-108, -518, 216, 52, rx=26, fill=c["fur"]))                                  # hat brim fur
    return G(p, x, y, s, flip=flip)


# --------------------------------------------------------------- Reindeer
def antler(x, y, s=1.0, flip=False, fill=PAPER):
    return G([tube("M0,0 Q-10,-60 10,-110", 22, fill=fill), tube("M2,-50 Q30,-70 45,-95", 18, fill=fill),
              tube("M8,-90 Q-20,-115 -30,-135", 16, fill=fill)], x, y, s, flip=flip)


def reindeer(x=0, y=0, s=1.0, pose="stand", eyes="open", flip=False, extra_head="", col=None):
    """Chibi reindeer facing right (same build as the unicorn), ground y=0.
    pose: 'stand' | 'sit' | 'fly' (legs tucked, for the sleigh / sky)."""
    c = dict(body=PAPER, belly=PAPER, antler=PAPER, hoof=PAPER, nose=PAPER, ear=PAPER)
    c.update(col or {})
    p = []
    by = -190 if pose != "sit" else -165
    p.append(P(f"M-165,{by-40} Q-215,{by-75} -205,{by-15} Q-195,{by+10} -160,{by-5} Z", fill=c["belly"]))          # tail tuft
    if pose == "stand":
        p += [tube(f"M-90,{by+40} L-92,-38", 50, fill=c["body"]), R(-120, -44, 58, 44, rx=12, fill=c["hoof"]),
              tube(f"M70,{by+40} L74,-38", 50, fill=c["body"]), R(46, -44, 58, 44, rx=12, fill=c["hoof"])]
    elif pose == "fly":
        p += [tube(f"M-90,{by+50} Q-140,{by+80} -175,{by+70}", 48, fill=c["body"]), tube(f"M75,{by+40} Q130,{by+70} 165,{by+55}", 48, fill=c["body"])]
    p.append(P(f"M-170,{by} Q-175,{by-95} -60,{by-100} L70,{by-100} Q170,{by-95} 165,{by} "
               f"Q160,{by+85} 60,{by+90} L-70,{by+90} Q-170,{by+85} -170,{by} Z", fill=c["body"]))
    p.append(E(10, by + 30, 90, 45, sw=SWD, fill=c["belly"]))                                    # pale belly patch
    p.append(P(f"M55,{by-85} Q70,{by-170} 120,{by-215} L215,{by-170} Q170,{by-110} 160,{by+10} Z", fill=c["body"]))
    p.append(f'<g transform="translate(0 {by}) scale(0.95) translate(0 {-by})">'
             f'<path d="M-170,{by} Q-175,{by-95} -60,{by-100} L70,{by-100} Q170,{by-95} 165,{by} '
             f'Q160,{by+85} 60,{by+90} L-70,{by+90} Q-170,{by+85} -170,{by} Z" fill="{c["body"]}"/></g>')
    p.append(E(10, by + 30, 90, 45, sw=SWD, fill=c["belly"]))
    if pose == "stand":
        p += [tube(f"M-122,{by+60} L-126,-40", 54, fill=c["body"]), R(-155, -48, 62, 48, rx=13, fill=c["hoof"]),
              tube(f"M100,{by+60} L106,-40", 54, fill=c["body"]), R(75, -48, 62, 48, rx=13, fill=c["hoof"])]
    elif pose == "sit":
        p += [P(f"M-170,{by+20} Q-180,{by+150} -60,{by+160} Q20,{by+160} 10,{by+90} Z", fill=c["body"]),
              R(-30, by + 120, 86, 40, rx=14, fill=c["hoof"]),
              tube(f"M95,{by+60} L102,-30", 52, fill=c["body"]), R(70, -40, 62, 42, rx=13, fill=c["hoof"]),
              tube(f"M35,{by+70} L36,-30", 52, fill=c["body"]), R(5, -40, 62, 42, rx=13, fill=c["hoof"])]
    elif pose == "fly":
        p += [tube(f"M-122,{by+60} Q-175,{by+95} -215,{by+85}", 52, fill=c["body"]), tube(f"M105,{by+50} Q160,{by+85} 200,{by+75}", 52, fill=c["body"])]
    hx, hy = 190, by - 245
    head = [
        antler(-85, -88, 1.0, flip=True, fill=c["antler"]), antler(15, -112, 1.0, fill=c["antler"]),
        P("M-105,-10 Q-110,-112 -5,-118 Q100,-120 112,-30 Q172,-22 178,30 Q182,92 112,100 "
          "Q40,108 -40,96 Q-108,80 -105,-10 Z", fill=c["body"]),
        E(-112, -70, 46, 22, rot=-30, fill=c["body"]), E(-112, -70, 26, 10, rot=-30, sw=SWD - 3, fill=c["ear"]),            # ear
        E(158, 30, 30, 26, sw=SWD, fill=c["nose"]),                                                       # round nose
        cheek(52, 54, 1.0),
    ]
    head.append(eye(58, 8, 1.2) if eyes == "open" else closed_eye(58, 10, 1.15))
    head.append(Ln("M98,72 Q122,88 146,74", sw=SWD))
    head.append(extra_head)
    p.append(G(head, hx, hy))
    return G(p, x, y, s, flip=flip)


# ---------------------------------------------------------------- Snowman
def snowman(x=0, y=0, s=1.0, hat="top", arms="up", flip=False, col=None):
    """Three-ball snowman, base at y=0, ~560 tall. hat: 'top' | 'beanie' | None.
    Original look: carrot nose, coal-dot smile, twig arms, scarf."""
    c = dict(scarf=PAPER, hat=PAPER, band=PAPER, nose=PAPER)
    c.update(col or {})
    p = []
    if arms == "up":
        p += [Ln("M-110,-300 L-210,-390 M-175,-358 L-205,-330 M-175,-358 L-170,-400", sw=SW),
              Ln("M110,-300 L210,-390 M175,-358 L205,-330 M175,-358 L170,-400", sw=SW)]
    else:
        p += [Ln("M-110,-300 L-215,-250 M-180,-268 L-200,-300", sw=SW),
              Ln("M110,-300 L215,-250 M180,-268 L200,-300", sw=SW)]
    p += [E(0, -120, 160, 125), E(0, -320, 120, 100)]
    p += [C(0, -150, 13, sw=SWD), C(0, -90, 13, sw=SWD), C(0, -330, 12, sw=SWD), C(0, -280, 12, sw=SWD)]
    p.append(C(0, -490, 92))
    p += [eye(-32, -505, 0.85), eye(32, -505, 0.85), cheek(-58, -470), cheek(58, -470)]
    p.append(P("M-6,-488 L70,-470 L-6,-462 Z", sw=SWD, fill=c["nose"]))
    p += [Dot(x_, y_, 6) for x_, y_ in ((-34, -452), (-17, -440), (0, -436), (17, -440), (34, -452))]
    # scarf
    p.append(P("M-95,-420 Q0,-385 95,-420 L100,-385 Q0,-345 -100,-385 Z", fill=c["scarf"]))
    p.append(P("M40,-380 L90,-375 L100,-280 L60,-285 Z", fill=c["scarf"]) + Ln("M66,-300 L96,-298", sw=SWD - 2))
    if hat == "top":
        p += [R(-110, -585, 220, 30, rx=12, fill=c["hat"]), R(-70, -700, 140, 125, rx=10, fill=c["hat"]), R(-70, -615, 140, 26, sw=SWD, fill=c["band"])]
    elif hat == "beanie":
        p += [P("M-92,-540 Q-90,-660 0,-665 Q90,-660 92,-540 Z"), R(-100, -560, 200, 40, rx=20), pompom(0, -670, 30)]
    return G(p, x, y, s, flip=flip)


# -------------------------------------------------------------- Elf / kid
def elf(x=0, y=0, s=1.0, arms="down", hair="bob", eyes="open", flip=False):
    """Chibi elf: girl() base with a floppy pointed hat, pointy ears, zigzag collar."""
    hat = (P("M-115,-30 Q-100,-150 20,-140 Q130,-130 190,-30 Q140,-60 110,-60 Q60,-70 115,-30 Z") +
           pompom(190, -25, 24) + R(-122, -45, 244, 42, rx=21))
    ears = P("M-108,10 L-160,-25 L-112,40 Z") + P("M108,10 L160,-25 L112,40 Z")
    body = girl(0, 0, 1.0, hair=hair, eyes=eyes, arms=arms, extra_head=ears + hat)
    collar = P("M-60,-225 L-40,-195 L-20,-225 L0,-195 L20,-225 L40,-195 L60,-225 Q0,-210 -60,-225 Z", sw=SWD)
    return G([body, collar], x, y, s, flip=flip)


def kid(x=0, y=0, s=1.0, arms="down", hair="bob", eyes="open", hat=None, flip=False):
    """Child in winter clothes: girl() base plus optional beanie with pompom."""
    extra = ""
    if hat == "beanie":
        extra = (P("M-112,-20 Q-110,-145 0,-150 Q110,-145 112,-20 Z") + R(-120, -40, 240, 44, rx=22) +
                 pompom(0, -150, 28))
    return girl(x, y, s, hair=hair, eyes=eyes, arms=arms, extra_head=extra, flip=flip)


# ------------------------------------------------------------ decorations
def present(x, y, w=160, h=130, s=1.0, bow=True):
    """Gift box, bottom-left at (x, y) (y = bottom)."""
    p = [R(0, -h, w, h, rx=8), R(-10, -h - 30, w + 20, 34, rx=8), R(w/2 - 16, -h - 30, 32, h + 30, sw=SWD)]
    if bow:
        p += [P(f"M{w/2},{-h-30} Q{w/2-60},{-h-90} {w/2-70},{-h-40} Q{w/2-40},{-h-25} {w/2},{-h-30} Z", sw=SWD),
              P(f"M{w/2},{-h-30} Q{w/2+60},{-h-90} {w/2+70},{-h-40} Q{w/2+40},{-h-25} {w/2},{-h-30} Z", sw=SWD)]
    return G(p, x, y, s)


def bauble(x, y, r=40):
    return (R(x - 12, y - r - 18, 24, 20, rx=4, sw=SWD - 2) + C(x, y, r, sw=SWD) +
            Ln(f"M{x-r*0.85},{y-8} Q{x},{y+12} {x+r*0.85},{y-8}", sw=SWD - 3))


def candy_cane(x, y, s=1.0, rot=0):
    d = "M0,0 L0,-170 Q0,-230 50,-230 Q100,-230 100,-180"
    stripes = "".join(Ln(f"M-14,{-30 - i*36} L14,{-48 - i*36}", sw=SWD - 3) for i in range(4))
    return G([tube(d, 30), stripes], x, y, s, rot=rot)


def snowflake(x, y, r=30, sw=SWD):
    out = []
    for i in range(6):
        a = math.radians(i * 60)
        ex, ey = x + r * math.cos(a), y + r * math.sin(a)
        out.append(f"M{x},{y} L{ex:.1f},{ey:.1f}")
        for side in (-1, 1):
            b = a + side * math.radians(40)
            mx, my = x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a)
            out.append(f"M{mx:.1f},{my:.1f} L{mx + r*0.3*math.cos(b):.1f},{my + r*0.3*math.sin(b):.1f}")
    return Ln(" ".join(out), sw=sw)


def xmas_tree(x, y, s=1.0, star_top=True, col=None):
    """Simple layered fir tree, base centre at (x, y), ~600 tall."""
    c = dict(leaf=PAPER, trunk=PAPER, star=PAPER)
    c.update(col or {})
    p = [R(-35, -60, 70, 60, rx=6, fill=c["trunk"])]
    for i, (w, top, bot) in enumerate([(260, -280, -50), (210, -420, -230), (150, -540, -370)]):
        p.append(P(f"M{-w},{bot} Q0,{bot+30} {w},{bot} L0,{top} Z", fill=c["leaf"]))
    if star_top:
        p.append(star(0, -560, 40, sw=SW).replace('fill="#fff"', f'fill="{c["star"]}"'))
    return G(p, x, y, s)

"""Full-colour cartoon characters for the cover (original artwork).

Each function draws a character centred near (0, 0) at roughly 400 units tall,
using the same outline style as the interior so the cover matches the book.
"""
import math
from lib import C, E, R, P, Ln, Dot, G, eye, closed_eye, smile, w_mouth, SW, SWD

YELLOW = "#FFD23F"
ORANGE = "#FF9F1C"
DKORANGE = "#F3722C"
PINK = "#FF8FB8"
LTPINK = "#FFC6DA"
GREEN = "#7BC950"
DKGREEN = "#4CAF50"
SKY = "#8EDBFA"
BLUE = "#4CC9F0"
PURPLE = "#B388EB"
GREY = "#A9B7C6"
LTGREY = "#D5DEE8"
BROWN = "#C68B59"
TAN = "#F2D2A9"
WHITE = "#FFFFFF"
RED = "#EF476F"
BLACK = "#222222"


def blush(x, y, s=1.0):
    return E(x, y, 22*s, 13*s, fill=PINK, sw=0)


def lion():
    mane = []
    n = 14
    for i in range(n):
        a = 2*math.pi*i/n
        mane.append(C(math.cos(a)*150, math.sin(a)*150, 62, fill=DKORANGE))
    return "".join([
        "".join(mane), C(0, 0, 160, fill=DKORANGE, sw=0),
        C(-105, -105, 42, fill=YELLOW), C(105, -105, 42, fill=YELLOW),
        C(-105, -105, 20, fill=ORANGE, sw=SWD), C(105, -105, 20, fill=ORANGE, sw=SWD),
        C(0, 10, 125, fill=YELLOW),
        E(0, 62, 64, 46, fill=TAN, sw=SWD),
        P("M-24,30 Q0,22 24,30 Q12,52 0,54 Q-12,52 -24,30 Z", fill="#8A4B2A", sw=SWD),
        Ln("M0,54 L0,70 M0,70 Q-22,88 -38,72 M0,70 Q22,88 38,72", sw=SWD),
        eye(-48, -20, 1.2), eye(48, -20, 1.2), blush(-80, 30), blush(80, 30),
    ])


def elephant():
    return "".join([
        # ears
        P("M-90,-60 Q-260,-150 -250,30 Q-240,170 -90,90 Z", fill=GREY),
        P("M-105,-30 Q-215,-90 -210,30 Q-200,120 -105,70 Z", fill=LTPINK, sw=SWD),
        P("M90,-60 Q260,-150 250,30 Q240,170 90,90 Z", fill=GREY),
        P("M105,-30 Q215,-90 210,30 Q200,120 105,70 Z", fill=LTPINK, sw=SWD),
        E(0, 0, 135, 125, fill=GREY),
        # trunk raised
        P("M-38,50 Q-40,150 40,190 Q110,215 135,150 Q140,120 115,118 "
          "Q100,160 55,148 Q30,132 38,50 Z", fill=GREY),
        E(125, 132, 14, 22, rot=30, fill=LTGREY, sw=SWD),
        Ln("M-20,110 Q0,118 22,108 M0,145 Q20,152 40,140", sw=SWD-2),
        eye(-50, -10, 1.15), eye(50, -10, 1.15), blush(-85, 40), blush(85, 40),
        Ln("M-30,-90 Q0,-108 30,-90", sw=SWD-1),
    ])


def giraffe():
    spots = [(-30, 120, 26, 20), (34, 190, 24, 30), (-26, 260, 22, 18), (30, 320, 26, 22)]
    return "".join([
        # neck going down
        P("M-60,40 L-75,420 L75,420 L60,40 Z", fill=YELLOW),
        "".join(E(x, y, a, b, fill=ORANGE, sw=SWD) for x, y, a, b in spots),
        # ossicones
        R(-52, -175, 22, 70, rx=10, fill=YELLOW), R(30, -175, 22, 70, rx=10, fill=YELLOW),
        C(-41, -180, 22, fill=DKORANGE), C(41, -180, 22, fill=DKORANGE),
        # ears
        E(-120, -80, 52, 22, rot=-25, fill=YELLOW), E(120, -80, 52, 22, rot=25, fill=YELLOW),
        E(0, -30, 110, 120, fill=YELLOW),
        E(-58, -82, 20, 16, fill=ORANGE, sw=SWD), E(66, -60, 14, 18, fill=ORANGE, sw=SWD),
        E(0, 55, 88, 60, fill=TAN),
        Dot(-28, 45, 9), Dot(28, 45, 9), smile(0, 78, 26, 16),
        eye(-44, -30, 1.1), eye(44, -30, 1.1), blush(-80, 20), blush(80, 20),
    ])


def panda():
    return "".join([
        C(-115, -110, 52, fill=BLACK), C(115, -110, 52, fill=BLACK),
        E(0, 0, 160, 145, fill=WHITE),
        E(-60, -5, 42, 52, rot=-25, fill=BLACK), E(60, -5, 42, 52, rot=25, fill=BLACK),
        f'<circle cx="-56" cy="-8" r="18" fill="{WHITE}"/><circle cx="56" cy="-8" r="18" fill="{WHITE}"/>',
        Dot(-56, -6, 11), Dot(56, -6, 11),
        f'<circle cx="-52" cy="-12" r="4" fill="{WHITE}"/><circle cx="60" cy="-12" r="4" fill="{WHITE}"/>',
        E(0, 52, 24, 16, fill=BLACK, sw=SWD), w_mouth(0, 74, 16),
        blush(-100, 55), blush(100, 55),
    ])


def bunny():
    return "".join([
        E(-55, -190, 38, 110, rot=-10, fill=WHITE), E(-55, -190, 18, 80, rot=-10, fill=LTPINK, sw=SWD),
        E(55, -190, 38, 110, rot=10, fill=WHITE), E(55, -190, 18, 80, rot=10, fill=LTPINK, sw=SWD),
        E(0, 0, 130, 115, fill=WHITE),
        P("M-14,28 L14,28 L0,44 Z", fill=PINK, sw=SWD-2),
        w_mouth(0, 50, 14),
        eye(-48, -10, 1.1), eye(48, -10, 1.1), blush(-80, 38), blush(80, 38),
        Ln("M-40,40 L-110,30 M-40,52 L-108,58 M40,40 L110,30 M40,52 L108,58", sw=SWD-3),
    ])


def turtle():
    return "".join([
        E(-150, 60, 60, 28, rot=20, fill=GREEN), E(150, 60, 60, 28, rot=-20, fill=GREEN),
        C(-190, -40, 56, fill=GREEN),
        eye(-205, -50, 0.9), smile(-185, -20, 20, 12),
        P("M-150,40 Q-150,-130 0,-130 Q150,-130 150,40 Z", fill=DKGREEN),
        P("M-50,-90 L50,-90 L80,-20 L0,25 L-80,-20 Z", fill=YELLOW, sw=SWD),
        R(-170, 30, 340, 34, rx=17, fill=YELLOW),
    ])


def toucan():
    return "".join([
        E(0, 40, 70, 95, fill=BLACK),
        E(0, 30, 42, 50, fill=WHITE, sw=SWD),
        P("M20,-10 Q120,-40 200,10 Q140,40 30,30 Z", fill=ORANGE),
        Ln("M30,10 Q120,6 196,12", sw=SWD-2),
        C(0, -5, 18, fill=SKY, sw=SWD), Dot(2, -5, 8),
        Ln("M-30,130 L-30,160 M20,130 L20,160", sw=SWD),
    ])


def sun_face(r=90):
    rays = []
    for i in range(12):
        a = 2*math.pi*i/12
        rays.append(P(f"M{math.cos(a-0.12)*(r+8):.1f},{math.sin(a-0.12)*(r+8):.1f} "
                      f"L{math.cos(a)*(r+50):.1f},{math.sin(a)*(r+50):.1f} "
                      f"L{math.cos(a+0.12)*(r+8):.1f},{math.sin(a+0.12)*(r+8):.1f} Z", fill=YELLOW, sw=SWD))
    return "".join(rays) + C(0, 0, r, fill=YELLOW) + closed_eye(-30, -10) + closed_eye(30, -10) + \
        smile(0, 25, 30, 20) + blush(-55, 22, 0.8) + blush(55, 22, 0.8)


def cloud_c(s=1.0):
    from lib import cloud
    return cloud(0, 0, s).replace('fill="#fff"', f'fill="{WHITE}"')


def butterfly_c(rot=0):
    return G([E(-26, -16, 26, 22, rot=-20, fill=PURPLE, sw=SWD), E(26, -16, 26, 22, rot=20, fill=PURPLE, sw=SWD),
              E(-20, 18, 18, 15, rot=20, fill=PINK, sw=SWD), E(20, 18, 18, 15, rot=-20, fill=PINK, sw=SWD),
              E(0, 0, 7, 30, fill=BLACK, sw=SWD - 3),
              Ln("M-3,-28 Q-12,-50 -20,-52 M3,-28 Q12,-50 20,-52", sw=SWD - 3)], rot=rot)


def flower_c(petal=PINK, centre=YELLOW):
    out = [G(E(0, -24, 16, 24, fill=petal, sw=SWD), rot=360*i/5) for i in range(5)]
    return "".join(out) + C(0, 0, 14, fill=centre, sw=SWD)


def crayon(color, length=260):
    return "".join([
        R(-22, -length/2, 44, length, rx=8, fill=color),
        P(f"M-22,{-length/2} L0,{-length/2-50} L22,{-length/2} Z", fill=TAN),
        P(f"M-8,{-length/2-32} L0,{-length/2-50} L8,{-length/2-32} Z", fill=color, sw=SWD-3),
        Ln(f"M-22,{-length/2+30} L22,{-length/2+30} M-22,{length/2-30} L22,{length/2-30}", sw=SWD-3),
    ])


def bw(svg_fragment):
    """Turn a colour character into black-and-white line art (for interior pages)."""
    import re
    from lib import SWD
    s = re.sub(r'fill="#(?!000"|fff"|ffffff")[0-9A-Fa-f]{3,6}"', 'fill="#fff"', svg_fragment)
    s = re.sub(r'stroke="#(?!000"|fff"|ffffff")[0-9A-Fa-f]{3,6}"', 'stroke="#fff"', s)
    s = re.sub(r'stroke-width="0"', f'stroke-width="{SWD}"', s)
    return s

"""Full-colour cover pieces for the unicorn book (same drawings as the interior)."""
import math
from lib import C, E, R, P, Ln, G, SW, SWD, heart, star
from cover_art import YELLOW, ORANGE, PINK, LTPINK, GREEN, BLUE, PURPLE, WHITE, RED, SKY
from mag_common import unicorn, sparkle

LILAC = "#C7A6F2"
MINT = "#9BE7C4"
CASTLE = "#FCE4F1"
ROOF = "#B388EB"

UNI_PINK = dict(body=WHITE, mane=PINK, mane2=PURPLE, horn=YELLOW, hoof=LILAC, ear=LTPINK)
UNI_BLUE = dict(body=WHITE, mane=BLUE, mane2=MINT, horn=YELLOW, hoof=PINK, ear=LTPINK)
UNI_LILAC = dict(body="#FFF4FB", mane=LILAC, mane2=PINK, horn=YELLOW, hoof=BLUE, ear=LTPINK)


def rainbow_c(r=330, band=46):
    cols = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
    out = []
    for i, col in enumerate(cols):
        R_ = r - i * band
        out.append(P(f"M{-R_},0 A{R_},{R_} 0 0 1 {R_},0 L{R_-band},0 A{R_-band},{R_-band} 0 0 0 {-R_+band},0 Z",
                     fill=col, sw=SWD))
    return "".join(out)


def cloud_c(x, y, s=1.0):
    from lib import cloud
    return cloud(x, y, s).replace('fill="#fff"', f'fill="{WHITE}"')


def castle():
    out = []
    # back towers
    for tx, h in ((-150, 300), (150, 300)):
        out += [R(tx - 50, -h, 100, h, fill=CASTLE), P(f"M{tx-62},{-h} L{tx},{-h-120} L{tx+62},{-h} Z", fill=ROOF),
                Ln(f"M{tx},{-h-120} L{tx},{-h-170}", sw=SWD), P(f"M{tx},{-h-170} L{tx+40},{-h-156} L{tx},{-h-142} Z", fill=PINK, sw=SWD - 2),
                R(tx - 18, -h + 60, 36, 54, rx=18, fill=SKY, sw=SWD - 2)]
    # main keep
    out += [R(-110, -240, 220, 240, fill=CASTLE),
            *[R(x, -266, 30, 30, fill=CASTLE, sw=SWD) for x in (-110, -55, 0, 55)],
            P("M-40,0 L-40,-90 Q0,-140 40,-90 L40,0 Z", fill=PINK, sw=SWD),
            R(-80, -200, 40, 56, rx=20, fill=SKY, sw=SWD - 2), R(40, -200, 40, 56, rx=20, fill=SKY, sw=SWD - 2),
            heart(0, -170, 0.9).replace('fill="#fff"', f'fill="{RED}"')]
    return "".join(out)


def sp(x, y, r, col=YELLOW):
    return sparkle(x, y, r).replace('fill="#fff"', f'fill="{col}"')


def hrt(x, y, s, col=PINK):
    return heart(x, y, s).replace('fill="#fff"', f'fill="{col}"')


def front_scene(fx, Wf, b, cx):
    from cover import hills
    return "".join([
        G(rainbow_c(), cx + 30, b + 900, 1.0),
        cloud_c(cx - 270, b + 905, 0.9), cloud_c(cx + 330, b + 905, 0.9),
        G(castle(), fx + 150, b + 815, 0.5),
        hills(fx - 12.5, fx + Wf + 12.5, b + 900, b * 2 + 1100),
        unicorn("stand", x=cx - 40, y=b + 1010, s=0.64, col=UNI_PINK),
        unicorn("sit", x=fx + Wf - 150, y=b + 1065, s=0.36, col=UNI_BLUE, eyes="closed"),
        sp(fx + 120, b + 640, 26), sp(fx + 560, b + 650, 20, PINK), sp(fx + 80, b + 930, 22, PURPLE),
        hrt(fx + 175, b + 1030, 1.2, RED), hrt(fx + 690, b + 850, 1.0),
    ])


def back_scene(x0, b):
    return (unicorn("lie", x=x0 + 150, y=b + 1060, s=0.32, col=UNI_LILAC, eyes="sleepy") +
            G(castle(), x0 + 360, b + 1060, 0.33) +
            unicorn("sit", x=x0 + 495, y=b + 1060, s=0.3, col=UNI_BLUE) + sp(x0 + 280, b + 880, 18, PINK))

"""Full-colour cover pieces for the Bug book (same drawings as the interior)."""
from lib import G
from cover_art import YELLOW, ORANGE, PINK, LTPINK, GREEN, DKGREEN, BLUE, PURPLE, WHITE, RED, TAN, BROWN
from bug_common import ladybird, bee, butterfly_c, caterpillar, snail, daisy, big_leaf

LBRD = dict(shell="#E63946", spot="#2B2B33", head="#FFE1CF", leg="#2B2B33")
BEE = dict(body=YELLOW, stripe="#3A3A44", wing="#E6F7FF", head=YELLOW)
BFLY = dict(wing1=ORANGE, wing2=PINK, spot=YELLOW, body=PURPLE)
BFLY2 = dict(wing1=BLUE, wing2=PURPLE, spot=WHITE, body="#5B4B8A")
CAT = dict(body=GREEN, alt="#B5E36B", head=GREEN, foot=DKGREEN)
SNL = dict(shell="#F4A259", body="#F6D7B0")


def flower(x, y, s, petal, stem=220):
    return daisy(x, y, s, stem=stem, col=dict(petal=petal, centre=YELLOW, leaf=DKGREEN))


def front_scene(fx, Wf, b, cx):
    return "".join([
        flower(fx + 95, b + 1000, 0.75, LTPINK, 300),
        flower(fx + Wf - 95, b + 990, 0.7, WHITE, 330),
        butterfly_c(fx + 210, b + 790, 0.42, rot=-12, col=BFLY),
        bee(fx + Wf - 240, b + 760, 0.45, col=BEE),
        caterpillar(fx + 225, b + 990, 0.46, col=CAT),
        ladybird(cx - 5, b + 990, 0.56, col=LBRD),
        snail(fx + Wf - 175, b + 990, 0.44, col=SNL),
    ])


def back_scene(x0, b):
    return (ladybird(x0 + 120, b + 1050, 0.3, col=LBRD) + butterfly_c(x0 + 320, b + 1050, 0.25, col=BFLY2) +
            snail(x0 + 510, b + 1050, 0.3, col=SNL))

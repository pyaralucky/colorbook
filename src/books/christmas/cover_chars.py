"""Full-colour cover pieces for the Christmas book (same drawings as the interior)."""
from lib import C, E, R, P, Ln, G, SW, SWD, star
from cover_art import YELLOW, ORANGE, PINK, GREEN, DKGREEN, BLUE, PURPLE, WHITE, RED, BROWN, TAN
from xmas_common import santa, reindeer, snowman, xmas_tree, present, snowflake, candy_cane

XRED = "#E63946"
DARK = "#3D3D4A"
SKIN = "#FFD9C2"
FIR = "#3FA34D"

SANTA = dict(coat=XRED, fur=WHITE, belt=DARK, buckle=YELLOW, boot=DARK, skin=SKIN, beard=WHITE,
             mitt=DARK, sack="#C68B59", nose="#FF9AA8")
DEER = dict(body="#B5835A", belly="#F2D2A9", antler="#E8C79A", hoof="#6B4A33", nose="#5A3A28", ear="#F2D2A9")
SNOW = dict(scarf=XRED, hat=DARK, band=FIR, nose=ORANGE)
TREE = dict(leaf=FIR, trunk="#8B5A3C", star=YELLOW)


def gift(x, y, w, h, box, ribbon):
    svg = present(0, 0, w, h)
    # colour: box + lid -> box colour; ribbon strip + bow -> ribbon colour
    svg = svg.replace('fill="#fff"', f'fill="{box}"', 2).replace('fill="#fff"', f'fill="{ribbon}"')
    return G(svg, x, y)


def bauble_c(x, y, r, col):
    return (R(x - 10, y - r - 14, 20, 16, rx=4, fill=YELLOW, sw=SWD - 2) + C(x, y, r, fill=col, sw=SWD))


def tree_c(x, y, s):
    t = xmas_tree(0, 0, 1.0, col=TREE)
    deco = "".join(bauble_c(bx, by, 20, c) for bx, by, c in
                   [(-150, -90, XRED), (120, -100, BLUE), (-20, -150, YELLOW), (-90, -260, PURPLE),
                    (90, -270, XRED), (0, -400, BLUE), (-60, -440, PINK), (55, -430, YELLOW)])
    return G(t + deco, x, y, s)


def flake(x, y, r):
    return snowflake(x, y, r, sw=SWD).replace('stroke="#000"', f'stroke="{WHITE}"')


def front_scene(fx, Wf, b, cx):
    from cover import hills
    flakes = "".join(flake(fx + px, b + py, r) for px, py, r in
                     [(70, 600, 22), (240, 690, 16), (560, 640, 18), (760, 760, 14), (110, 800, 14), (600, 780, 12)])
    return "".join([
        flakes,
        hills(fx - 12.5, fx + Wf + 12.5, b + 900, b * 2 + 1100),
        tree_c(fx + 135, b + 1010, 0.6),
        snowman(x=fx + Wf - 150, y=b + 1020, s=0.42, col=SNOW),
        santa(x=cx + 20, y=b + 1000, s=0.72, arms="wave", sack=True, col=SANTA),
        gift(cx + 120, b + 1010, 120, 90, PURPLE, YELLOW),
        gift(cx - 250, b + 1035, 100, 80, BLUE, XRED),
        G(candy_cane(0, 0, 0.6), fx + 250, b + 1030),
    ])


def back_scene(x0, b):
    return (reindeer(x=x0 + 140, y=b + 1050, s=0.3, col=DEER) +
            tree_c(x0 + 330, b + 1060, 0.33) +
            snowman(x=x0 + 500, y=b + 1060, s=0.27, col=SNOW))

"""Shared characters for the unicorn book (black outline on white, lib style).

House rules for every page:
  * Original chibi characters: big round heads, small bodies, simple dot-style
    eyes (lib eye()). NO symbols/pictures on a unicorn's hip or flank, NO huge
    sparkly eyes, no lookalikes of any film/TV character (no famous princess
    dresses, braids or hairstyles, no famous mermaid looks).
  * Big open areas to colour, thick lines (SW / SWD), white fills only, no text.
"""
import math
from lib import *


def tube(d, w, sw=SW, fill="#fff"):
    """Outlined tube along a path (rounded ends): legs, arms, necks, tails."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def sparkle(x, y, r=26, sw=SWD):
    """Four-point twinkle star (outlined)."""
    k = r * 0.28
    return P(f"M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} "
             f"Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r} Z", sw=sw)


def rainbow(x, y, r=260, bands=4, band=40, sw=SW):
    """Arched rainbow, centre-bottom at (x, y). Ends rest on little clouds."""
    out = []
    for i in range(bands):
        R_ = r - i * band
        out.append(P(f"M{x-R_},{y} A{R_},{R_} 0 0 1 {x+R_},{y} L{x+R_-band},{y} "
                     f"A{R_-band},{R_-band} 0 0 0 {x-R_+band},{y} Z", sw=sw))
    out.append(cloud(x - r + bands*band/2, y + 10, 0.7))
    out.append(cloud(x + r - bands*band/2, y + 10, 0.7))
    return "".join(out)


def horn(x, y, s=1.0, rot=12, fill=PAPER):
    """Spiral unicorn horn, base centre at (x, y)."""
    return G([P("M-26,0 L0,-120 L26,0 Q0,10 -26,0 Z", fill=fill),
              Ln("M-20,-22 Q2,-14 21,-32 M-13,-52 Q3,-46 15,-60 M-7,-82 Q3,-78 9,-88", sw=SWD - 2)],
             x, y, s, rot=rot)


def _mane_curls(pts, r):
    return "".join(C(px, py, r) for px, py in pts)


def unicorn(pose="stand", eyes="open", mouth="smile", s=1.0, x=0, y=0, flip=False, extra_head="", col=None):
    """Chibi unicorn facing right. Ground at y=0 (for 'stand'), about 600 units tall.
    pose: 'stand' | 'sit' | 'lie'. (For flying/jumping, draw 'stand' tilted or add wings/clouds.)  eyes: 'open' | 'closed' | 'sleepy'.
    mouth: 'smile' | 'open'.  extra_head: SVG drawn in head coordinates
    (head centre (0, 0), head spans about x -115..180, y -120..105) - e.g. a flower crown."""
    c = {"body": PAPER, "mane": PAPER, "mane2": PAPER, "horn": PAPER, "hoof": PAPER, "ear": PAPER}
    c.update(col or {})
    p = []
    by = {"stand": -190, "sit": -165, "lie": -95, "leap": -240}[pose]
    # --- tail (behind everything): flowing, wavy
    p.append(G([P("M0,0 Q-60,-40 -110,0 Q-150,40 -130,100 Q-150,160 -95,200 Q-110,150 -80,125 "
                  "Q-70,170 -30,175 Q-55,130 -40,95 Q-20,120 5,110 Q-25,70 -10,35 Z", fill=c["mane"]),
                Ln("M-40,10 Q-95,40 -95,110 M-30,50 Q-60,80 -55,140", sw=SWD - 2)], -150, by - 30))
    # --- far legs
    if pose == "stand":
        p += [tube(f"M-90,{by+40} L-92,-38", 56, fill=c["body"]), R(-124, -44, 64, 44, rx=14, fill=c["hoof"]),
              tube(f"M70,{by+40} L74,-38", 56, fill=c["body"]), R(42, -44, 64, 44, rx=14, fill=c["hoof"])]
    elif pose == "leap":
        p += [tube(f"M-90,{by+40} Q-145,{by+90} -185,{by+125}", 52, fill=c["body"]), tube(f"M75,{by+30} Q145,{by+40} 170,{by-10}", 52, fill=c["body"])]
    # --- body
    p.append(P(f"M-170,{by} Q-175,{by-95} -60,{by-100} L70,{by-100} Q170,{by-95} 165,{by} "
               f"Q160,{by+85} 60,{by+90} L-70,{by+90} Q-170,{by+85} -170,{by} Z", fill=c["body"]))
    # --- neck mane (behind neck/head)
    p.append(P(f"M20,{by-95} Q-10,{by-130} 30,{by-150} Q0,{by-185} 50,{by-205} Q30,{by-245} 90,{by-255} "
               f"L140,{by-200} Q100,{by-150} 70,{by-80} Z", fill=c["mane"]))
    # --- neck (short, chunky)
    p.append(P(f"M55,{by-85} Q70,{by-170} 120,{by-215} L215,{by-170} Q170,{by-110} 160,{by+10} Z", fill=c["body"]))
    # hide the neck seam inside the body (fill-only copy of the body, slightly inset)
    p.append(f'<g transform="translate(0 {by}) scale(0.95) translate(0 {-by})">'
             f'<path d="M-170,{by} Q-175,{by-95} -60,{by-100} L70,{by-100} Q170,{by-95} 165,{by} '
             f'Q160,{by+85} 60,{by+90} L-70,{by+90} Q-170,{by+85} -170,{by} Z" fill="{c["body"]}"/></g>')
    # --- near legs
    if pose == "stand":
        p += [tube(f"M-122,{by+60} L-126,-40", 60, fill=c["body"]), R(-160, -48, 68, 48, rx=15, fill=c["hoof"]),
              tube(f"M100,{by+60} L106,-40", 60, fill=c["body"]), R(72, -48, 68, 48, rx=15, fill=c["hoof"])]
    elif pose == "sit":
        p += [P(f"M-170,{by+20} Q-180,{by+150} -60,{by+160} Q20,{by+160} 10,{by+90} Z", fill=c["body"]),      # folded hind leg
              R(-30, by + 120, 90, 42, rx=16, fill=c["hoof"]),
              tube(f"M95,{by+60} L102,-30", 58, fill=c["body"]), R(68, -40, 68, 44, rx=14, fill=c["hoof"]),
              tube(f"M35,{by+70} L36,-30", 58, fill=c["body"]), R(2, -40, 68, 44, rx=14, fill=c["hoof"])]
    elif pose == "lie":
        p += [R(-80, by + 62, 130, 44, rx=22, fill=c["body"]), R(60, by + 62, 130, 44, rx=22, fill=c["body"])]
    elif pose == "leap":
        p += [tube(f"M-122,{by+50} Q-185,{by+110} -230,{by+145}", 56, fill=c["body"]), tube(f"M105,{by+40} Q180,{by+60} 210,{by+10}", 56, fill=c["body"])]
    # --- head (big chibi head)
    hx, hy = 190, by - 245
    head = [
        # back-of-head mane
        P("M-20,-112 Q-95,-135 -128,-75 Q-165,-45 -140,0 Q-170,40 -135,78 Q-150,125 -95,135 "
          "Q-60,140 -50,110 Q-95,70 -95,0 Q-95,-70 -20,-95 Z", fill=c["mane"]),
        Ln("M-120,-40 Q-110,10 -118,60 M-75,-100 Q-115,-70 -110,-30", sw=SWD - 2),
        # head shape with muzzle
        P("M-105,-10 Q-110,-112 -5,-118 Q100,-120 112,-30 Q172,-22 178,30 Q182,92 112,100 "
          "Q40,108 -40,96 Q-108,80 -105,-10 Z", fill=c["body"]),
        P("M-30,-108 L-12,-178 L28,-114 Z", fill=c["body"]), P("M-18,-118 L-10,-155 L10,-120 Z", fill=c["ear"], sw=SWD - 3),   # ear
        horn(48, -108, 1.05, rot=16, fill=c["horn"]),
        # forelock swoop over the forehead
        P("M-60,-104 Q-10,-150 70,-108 Q20,-110 5,-60 Q-15,-100 -60,-104 Z", fill=c["mane2"]),
        Dot(152, 40, 6), Dot(128, 46, 5),
    ]
    if eyes == "open":
        head.append(eye(58, 8, 1.2))
        head.append(Ln("M47,-22 L38,-36 M60,-25 L59,-41 M73,-21 L80,-34", sw=SWD - 3))
    elif eyes == "closed":
        head.append(closed_eye(58, 10, 1.15))
    else:
        head.append(sleepy_eye(58, 10, 1.15))
    if mouth == "smile":
        head.append(Ln("M100,72 Q126,90 152,74", sw=SWD))
    elif mouth == "open":
        head.append(P("M102,70 Q127,110 154,72 Z", sw=SWD))
    head.append(cheek(52, 54, 1.0))
    head.append(extra_head)
    p.append(G(head, hx, hy))
    return G(p, x, y, s, flip=flip)


# ---------------------------------------------------------------- girl
def girl(x=0, y=0, s=1.0, hair="bob", eyes="open", body="dress", arms="down", flip=False, extra_head=""):
    """Chibi girl (fairy / princess / mermaid base). Head centre at (0,-300),
    feet at y=0 for body='dress'. body: 'dress' | 'mermaid' (tail to y=0) | 'none'.
    hair: 'bob' | 'bun' | 'long' | 'pigtails' | 'curly'.  arms: 'down' | 'up' | 'wave'."""
    p = []
    hy = -330
    # hair behind head
    if hair == "long":
        p.append(P(f"M-120,{hy-20} Q-130,{hy+190} -80,{hy+230} L80,{hy+230} Q130,{hy+190} 120,{hy-20} Z"))
    elif hair == "pigtails":
        p += [E(-140, hy + 40, 45, 70, rot=20), E(140, hy + 40, 45, 70, rot=-20),
              C(-108, hy - 20, 18), C(108, hy - 20, 18)]
    elif hair == "curly":
        p.append("".join(C(110*math.cos(a), hy + 105*math.sin(a) + 10, 42)
                         for a in [math.radians(d) for d in range(-200, 30, 26)]))
    elif hair == "bun":
        p.append(C(0, hy - 120, 48))
    # body
    if body == "dress":
        p += [tube("M-30,-60 L-34,-8", 34), tube("M30,-60 L34,-8", 34),
              E(-38, -6, 30, 16), E(38, -6, 30, 16),
              P(f"M-55,{hy+105} L55,{hy+105} Q80,{hy+220} 140,{hy+280} Q0,{hy+310} -140,{hy+280} "
                f"Q-80,{hy+220} -55,{hy+105} Z")]
    elif body == "mermaid":
        p += [P(f"M-60,{hy+105} L60,{hy+105} Q75,{hy+170} 60,{hy+210} Q40,-110 70,-40 "
                f"Q-10,-70 -40,-60 Q-80,{hy+210} -60,{hy+105} Z"),
              P("M55,-60 Q170,-140 200,-20 Q140,-40 110,20 Q90,-30 55,-60 Z"),
              Ln(f"M-50,{hy+190} Q0,{hy+215} 55,{hy+185}", sw=SWD - 2),
              P(f"M-56,{hy+112} Q-30,{hy+150} 0,{hy+118} Q30,{hy+150} 56,{hy+112} L60,{hy+105} L-60,{hy+105} Z",
                sw=SWD - 2)]
    # arms
    if arms == "down":
        p += [tube(f"M-50,{hy+125} Q-90,{hy+175} -88,{hy+205}", 30), tube(f"M50,{hy+125} Q90,{hy+175} 88,{hy+205}", 30)]
    elif arms == "up":
        p += [tube(f"M-50,{hy+125} Q-110,{hy+100} -130,{hy+40}", 30), tube(f"M50,{hy+125} Q110,{hy+100} 130,{hy+40}", 30)]
    elif arms == "wave":
        p += [tube(f"M-50,{hy+125} Q-90,{hy+175} -88,{hy+205}", 30), tube(f"M50,{hy+125} Q120,{hy+110} 135,{hy+40}", 30)]
    # head
    p.append(C(0, hy, 112))
    # hair front
    if hair in ("bob", "bun", "pigtails", "long"):
        p.append(P(f"M-116,{hy+20} Q-120,{hy-120} 0,{hy-118} Q120,{hy-120} 116,{hy+20} "
                   f"Q100,{hy-30} 50,{hy-50} Q20,{hy-20} -10,{hy-55} Q-60,{hy-20} -116,{hy+20} Z"))
        if hair == "bob":
            p += [P(f"M-116,{hy+10} Q-128,{hy+80} -100,{hy+100} Q-96,{hy+40} -112,{hy} Z"),
                  P(f"M116,{hy+10} Q128,{hy+80} 100,{hy+100} Q96,{hy+40} 112,{hy} Z")]
    elif hair == "curly":
        p.append("".join(C(80*math.cos(a), hy - 82 + 30*math.sin(a), 34)
                         for a in [math.radians(d) for d in range(180, 361, 45)]))
    if eyes == "open":
        p += [eye(-40, hy + 15, 1.0), eye(40, hy + 15, 1.0)]
    else:
        p += [closed_eye(-40, hy + 18), closed_eye(40, hy + 18)]
    p += [smile(0, hy + 52, 20), cheek(-66, hy + 50), cheek(66, hy + 50)]
    p.append(G(extra_head, 0, hy))
    return G(p, x, y, s, flip=flip)


def wings(x, y, s=1.0):
    """Fairy wings pair, centre (x, y) - draw BEFORE the girl."""
    return G([P("M0,0 Q-60,-170 -200,-150 Q-230,-60 0,0 Z"), P("M0,0 Q-150,30 -160,120 Q-60,130 0,0 Z"),
              P("M0,0 Q60,-170 200,-150 Q230,-60 0,0 Z"), P("M0,0 Q150,30 160,120 Q60,130 0,0 Z"),
              Ln("M-30,-20 Q-100,-90 -170,-130 M30,-20 Q100,-90 170,-130", sw=SWD - 3)], x, y, s)


def crown(x=0, y=-110, s=1.0):
    return G([P("M-60,0 L-70,-70 L-30,-35 L0,-85 L30,-35 L70,-70 L60,0 Z"),
              C(0, -88, 10, sw=SWD - 2), C(-70, -72, 9, sw=SWD - 2), C(70, -72, 9, sw=SWD - 2)], x, y, s)


def flower_crown(y=-105, n=5, r=24):
    out = []
    for i in range(n):
        a = math.radians(-150 + i * 30)
        cx, cy = 118 * math.cos(a), 118 * math.sin(a) + 10
        out.append("".join(C(cx + r*0.75*math.cos(math.radians(k*72)), cy + r*0.75*math.sin(math.radians(k*72)), r*0.6, sw=SWD-2) for k in range(5)))
        out.append(C(cx, cy, r * 0.45, sw=SWD - 2))
    return "".join(out)

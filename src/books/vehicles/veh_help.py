"""Helpers and Big Trucks (10): side-view vehicles with animal drivers."""
from lib import *
from veh_common import *
import math

GY = 820          # road line
_cid = [0]


def clip_window(d, kind, cx, cy, s=0.72, hat=None, flip=False):
    """Window outline path d with an animal driver peeking through it."""
    _cid[0] += 1
    i = f"vh{_cid[0]}"
    return (f'<clipPath id="{i}"><path d="{d}"/></clipPath>' + P(d, sw=SWD) +
            f'<g clip-path="url(#{i})">' + driver(kind, cx, cy, s, flip=flip, hat=hat) + '</g>' +
            P(d, fill="none", sw=SWD))


def cab(x0, x1, top, bot, kind, hat=None, s=0.9, door=True):
    """Truck cab facing right: flat back at x0, sloped windscreen, nose at x1."""
    d = (f"M{x0},{bot} L{x0},{top+24} Q{x0},{top} {x0+24},{top} L{x1-120},{top} "
         f"Q{x1-88},{top} {x1-70},{top+40} L{x1-26},{top+150} Q{x1},{top+158} {x1},{top+190} "
         f"L{x1},{bot-22} Q{x1},{bot} {x1-22},{bot} Z")
    wd = (f"M{x0+30},{top+30} L{x1-128},{top+30} Q{x1-104},{top+30} {x1-94},{top+52} "
          f"L{x1-58},{top+150} L{x0+30},{top+150} Z")
    out = [P(d), clip_window(wd, kind, (x0 + 30 + x1 - 94) / 2, top + 116, s, hat)]
    if door:
        out.append(R(x0 + 30, top + 172, x1 - x0 - 110, bot - top - 206, rx=14, sw=SWD))
        out.append(R(x1 - 120, top + 196, 34, 14, rx=7, sw=SWD - 2))          # handle
    out.append(R(x1 - 18, top + 200, 30, 50, rx=10, sw=SWD))                  # headlight
    out.append(R(x1 - 40, bot - 46, 62, 40, rx=12, sw=SWD))                   # bumper
    return out


def arch_wheel(x, r=66, gy=GY, spokes=0):
    """Wheel sitting on the road with a wheel-arch behind it."""
    cy = gy - r
    a = r + 16
    return (P(f"M{x-a},{cy+6} A{a},{a} 0 0 1 {x+a},{cy+6} Z") + wheel(x, cy, r, spokes))


def snowflake(x, y, r=20):
    return G([Ln(f"M0,{-r} L0,{r} M{-r*0.87:.1f},{-r/2} L{r*0.87:.1f},{r/2} "
                 f"M{-r*0.87:.1f},{r/2} L{r*0.87:.1f},{-r/2}", sw=SWD - 2)], x, y)


def house(x, y, w=220, h=180, s=1.0):
    """Simple house; (x, y) = bottom-left."""
    return G([R(0, -h, w, h), P(f"M-20,{-h} L{w/2},{-h-110} L{w+20},{-h} Z"),
              R(w*0.38, -100, w*0.24, 100, rx=10, sw=SWD), R(24, -h+40, 50, 50, rx=6, sw=SWD),
              R(w-74, -h+40, 50, 50, rx=6, sw=SWD)], x, y, s)


def pine(x, y, s=1.0, snow=False):
    t = [R(-16, -60, 32, 60, sw=SWD),
         P("M-90,-50 L0,-170 L90,-50 Z"), P("M-72,-130 L0,-240 L72,-130 Z"), P("M-52,-205 L0,-300 L52,-205 Z")]
    return G(t, x, y, s)


def small_car(x, y, s=1.0, flip=False, star_side=True):
    """Little empty car (no driver), (x, y) = middle of the road contact."""
    p = [P("M-150,-40 L-150,-100 Q-148,-120 -120,-122 L-70,-124 Q-40,-190 10,-192 L60,-192 "
           "Q100,-190 120,-126 L140,-122 Q158,-118 158,-96 L158,-44 Q158,-30 144,-30 L-138,-30 Q-150,-30 -150,-40 Z"),
         P("M-52,-128 Q-30,-176 0,-176 L0,-128 Z", sw=SWD), P("M16,-176 L54,-176 Q84,-176 100,-128 L16,-128 Z", sw=SWD),
         R(130, -112, 24, 20, rx=6, sw=SWD - 2)]
    if star_side:
        p.append(star(-4, -84, 22, sw=SWD - 2))
    p += [wheel(-82, -36, 42), wheel(92, -36, 42)]
    return G(p, x, y, s, flip=flip)


def tube(d, w):
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w + 2*SW}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def verge(y=GY + 150, snow=False):
    """Foreground strip below the road: grass tufts and flowers (or snow lumps)."""
    if snow:
        return "".join(E(x, y, 60, 22, sw=SWD) for x in (130, 420, 720)) + "".join(snowflake(x, y - 60, 16) for x in (270, 580, 880))
    out = []
    for i, x in enumerate((90, 260, 430, 600, 770, 920)):
        out.append(flower(x, y, 0.95, stem=60) if i % 2 == 0 else grass(x, y - 4, 1.8))
    return "".join(out)


def round_tree(x, y, s=1.0):
    """Tall park tree; (x, y) = base of trunk."""
    return G([R(-22, -260, 44, 260, sw=SWD), C(0, -330, 120), C(-80, -260, 70), C(80, -260, 70)], x, y, s)


def bench(x, y, s=1.0):
    return G([R(-130, -150, 260, 30, rx=10), R(-130, -100, 260, 30, rx=10),
              R(-110, -70, 24, 70, sw=SWD), R(86, -70, 24, 70, sw=SWD)], x, y, s)


def wheelie_bin(x, y, s=1.0):
    return G([R(-45, -140, 90, 130, rx=10), R(-55, -158, 110, 22, rx=8), C(-24, -6, 14, sw=SWD), C(24, -6, 14, sw=SWD),
              Ln("M-20,-110 L-20,-40 M20,-110 L20,-40", sw=SWD - 3)], x, y, s)


def traffic_light(x, y, s=1.0):
    return G([R(-14, -520, 28, 520, sw=SWD), R(-50, -700, 100, 230, rx=24),
              C(0, -650, 26, sw=SWD), C(0, -585, 26, sw=SWD), C(0, -520, 26, sw=SWD)], x, y, s)


def tall_house(x, y, w=220, h=380, s=1.0, chimney=False):
    """Tall house; (x, y) = bottom-left. Upper windows sit high so they show above the vehicles."""
    p = []
    if chimney:
        p.append(R(w * 0.66, -h - 120, 40, 90, sw=SWD))
    p += [R(0, -h, w, h), P(f"M-24,{-h} L{w/2},{-h-120} L{w+24},{-h} Z"),
          R(w * 0.18, -h + 40, w * 0.26, 70, rx=8, sw=SWD), R(w * 0.56, -h + 40, w * 0.26, 70, rx=8, sw=SWD),
          C(w / 2, -h - 50, 20, sw=SWD)]
    return G(p, x, y, s)


# ================================================================ pages

def fire_engine():
    it = [sun(870, 130, 50), cloud(170, 120, 0.75), road(GY)]
    # fire station behind: big hall with arched doors, tall hose tower with a bell
    it += [R(60, 230, 600, 590), P("M40,230 L360,120 L680,230 Z"), C(360, 185, 32, sw=SWD),
           R(100, 270, 110, 80, rx=10, sw=SWD), R(250, 270, 110, 80, rx=10, sw=SWD), R(400, 270, 110, 80, rx=10, sw=SWD),
           R(540, 270, 90, 80, rx=10, sw=SWD)]
    it += [R(690, 140, 170, 680), P("M675,140 L775,50 L875,140 Z"), P("M745,230 Q745,180 775,180 Q805,180 805,230 Z", sw=SWD),
           Ln("M775,180 L775,165", sw=SWD), R(725, 280, 100, 60, rx=10, sw=SWD)]
    # rear body with lockers
    it += [R(40, 440, 640, 290, rx=24),
           R(70, 500, 140, 170, rx=14, sw=SWD), R(230, 500, 140, 170, rx=14, sw=SWD)]
    for yy in (535, 570, 605, 640):
        it += [Ln(f"M82,{yy} L198,{yy}", sw=SWD - 3), Ln(f"M242,{yy} L358,{yy}", sw=SWD - 3)]
    it += [C(520, 585, 92), C(520, 585, 66, sw=SWD), C(520, 585, 42, sw=SWD), C(520, 585, 16, sw=SWD)]
    it += [Ln("M40,720 L680,720", sw=SWD)]
    it += cab(660, 930, 420, 730, "dog", hat="helmet")
    it += [star(740, 680, 30, sw=SWD - 1)]
    it += [R(120, 410, 40, 34, sw=SWD), R(560, 410, 40, 34, sw=SWD)]
    it += [R(50, 360, 700, 56, rx=12)]
    for xx in range(100, 720, 60):
        it.append(Ln(f"M{xx},364 L{xx},412", sw=SWD))
    it += [siren(800, 420, 1.0)]
    it += [arch_wheel(170), arch_wheel(370), arch_wheel(800)]
    return page(it)


def ambulance():
    it = [cloud(130, 110, 0.7), sun(880, 110, 48), road(GY)]
    # hospital behind: wide block, rows of windows, a heart sign on the roof
    it += [R(280, 160, 620, 660), R(490, 50, 200, 110, rx=20), heart(590, 110, 2.0, sw=SW)]
    for xx in (320, 460, 640, 780):
        it += [R(xx, 190, 90, 70, rx=10, sw=SWD), R(xx, 280, 90, 70, rx=10, sw=SWD) if xx != 460 else ""]
    # boxy back
    it += [R(40, 360, 600, 380, rx=34)]
    it += [Ln("M40,600 L640,600", sw=SWD), Ln("M40,640 L640,640", sw=SWD)]
    it += [P("M290,400 L370,400 L370,460 L430,460 L430,540 L370,540 L370,600 L290,600 "
             "L290,540 L230,540 L230,460 L290,460 Z", sw=SW)]
    it += [Ln("M110,380 L110,720", sw=SWD), R(64, 420, 30, 14, rx=7, sw=SWD - 2)]   # back door
    it += [R(510, 400, 100, 90, rx=16, sw=SWD)]                                       # side window
    # cab
    it += cab(620, 900, 440, 740, "bunny")
    it += [siren(560, 360, 1.0)]
    it += [arch_wheel(200), arch_wheel(520), arch_wheel(790)]
    return page(it)


def police_car():
    it = [sun(560, 130, 50), cloud(300, 150, 0.8), road(GY)]
    it += [tall_house(70, 820, 230, 430), traffic_light(890, 820, 1.0)]
    body = ("M70,745 L70,610 Q74,560 130,552 L280,546 Q350,420 460,410 L650,410 "
            "Q720,414 780,532 L880,550 Q930,560 930,615 L930,720 Q930,745 905,745 Z")
    it += [P(body)]
    rear = "M318,540 Q370,446 450,440 L470,440 L470,540 Z"
    front = "M500,440 L640,440 Q694,444 740,540 L500,540 Z"
    it += [P(rear, sw=SWD), clip_window(front, "bear", 610, 500, 0.85, hat="cap")]
    it += [Ln("M485,420 L485,745", sw=SWD), Ln("M70,640 L930,640", sw=SWD)]
    it += [R(560, 570, 40, 14, rx=7, sw=SWD - 2), R(380, 570, 40, 14, rx=7, sw=SWD - 2)]
    it += [star(260, 610, 34, sw=SWD), R(900, 580, 34, 40, rx=10, sw=SWD), R(52, 590, 30, 36, rx=8, sw=SWD)]
    # light bar
    it += [R(470, 376, 160, 36, rx=12), Ln("M550,376 L550,412", sw=SWD),
           Ln("M440,350 L410,320 M660,350 L690,320 M550,350 L550,306", sw=SWD)]
    it += [arch_wheel(250, 72), arch_wheel(750, 72)]
    return page(it)


def tow_truck():
    it = [cloud(560, 140, 0.75), sun(880, 120, 48), road(GY)]
    # hill with a winding road and a tree on top
    it += [P("M20,640 Q120,380 260,330 Q400,330 520,520 Q560,600 600,820 L20,820 Z"),
           P("M70,640 Q170,520 250,440 Q290,400 300,370 L330,372 Q330,420 290,470 Q220,560 160,650 Z", sw=SWD),
           tree(270, 345, 0.85)]
    # broken car being towed (front lifted)
    it += [G(small_car(0, 0, 1.0), 200, 800, 1.15, rot=-12)]
    # chain from hook to car
    it += [Ln("M420,330 L420,540", sw=SWD), Ln("M420,540 Q440,580 405,600 Q380,605 380,580", sw=SW)]
    # flatbed + boom
    it += [R(380, 600, 330, 120, rx=18)]
    it += [P("M540,610 L600,610 L450,320 L400,330 Z")]
    it += [C(420, 330, 26, sw=SWD), C(570, 610, 22, sw=SWD)]
    it += [R(400, 630, 120, 60, rx=10, sw=SWD), R(540, 630, 140, 60, rx=10, sw=SWD)]
    it += cab(690, 940, 430, 730, "monkey", hat="cap")
    it += [siren(780, 430, 0.8)]
    it += [arch_wheel(520), arch_wheel(830)]
    return page(it)


def garbage_truck():
    it = [sun(880, 110, 46), cloud(420, 90, 0.7), road(GY)]
    # houses behind
    it += [tall_house(40, 820, 240, 470), tall_house(360, 820, 220, 430, chimney=True), tall_house(660, 820, 240, 480)]
    it += [P("M190,730 L190,400 Q190,360 230,360 L640,360 L640,730 Z")]
    for xx in (290, 390, 490, 570):
        it.append(Ln(f"M{xx},380 L{xx},700", sw=SWD))
    it += [C(440, 540, 70), star(440, 544, 44, sw=SWD)]
    it += [tube("M150,640 L110,420", 34)]
    bin_ = [R(-60, -150, 120, 170, rx=14), R(-70, -170, 140, 26, rx=10), C(-34, 30, 20, sw=SWD), C(34, 30, 20, sw=SWD),
            Ln("M-30,-110 L-30,-10 M0,-110 L0,-10 M30,-110 L30,-10", sw=SWD - 2)]
    it += [G(bin_, 110, 330, 0.95, rot=150)]
    it += [C(110, 440, 16, sw=SWD), leaf(150, 470, 0.6, rot=40)]
    it += [P("M190,430 L80,480 L60,720 L190,730 Z"), Ln("M80,600 L190,600", sw=SWD),
           P("M96,480 L190,446 L190,560 L90,560 Z", sw=SWD)]
    it += cab(630, 900, 430, 730, "pig", hat="cap")
    it += [siren(720, 430, 0.85)]
    it += [arch_wheel(290), arch_wheel(520), arch_wheel(790)]
    # bins waiting on the pavement
    it += [wheelie_bin(955, GY, 0.75)]
    return page(it)


def street_sweeper():
    it = [cloud(500, 110, 0.7), sun(880, 110, 46), road(GY)]
    # park: tall trees behind, a bench on the lawn in front
    it += [round_tree(150, 820, 1.1), round_tree(440, 820, 0.95), round_tree(780, 820, 1.05)]
    it += [bench(500, GY + 230, 0.9), flower(250, GY + 230, 0.9, stem=70), flower(760, GY + 230, 0.9, stem=70),
           grass(120, GY + 230, 2.0), grass(890, GY + 230, 2.0)]
    # hopper body
    it += [P("M90,720 L90,470 Q90,420 140,420 L520,420 L540,720 Z")]
    it += [R(130, 470, 330, 180, rx=24, sw=SWD), heart(295, 545, 2.2, sw=SWD)]
    # tall cab with big glass
    cd = "M520,720 L520,320 Q520,290 550,290 L740,290 Q780,292 792,330 L830,720 Z"
    wd = "M550,320 L750,320 Q766,322 772,340 L792,500 L550,500 Z"
    it += [P(cd), clip_window(wd, "mouse", 662, 440, 0.95, hat="cap")]
    it += [R(560, 530, 190, 150, rx=14, sw=SWD), R(800, 600, 30, 40, rx=10, sw=SWD)]

    def brush(x, y, r):
        b = []
        for k in range(9):
            a = math.pi * (0.05 + 0.9 * k / 8)
            b.append(Ln(f"M{math.cos(a)*r*0.8:.0f},{math.sin(a)*r*0.3:.0f} L{math.cos(a)*(r+22):.0f},{math.sin(a)*(r*0.4)+22:.0f}", sw=SWD - 1))
        b += [E(0, 0, r, r * 0.36), E(0, -2, r * 0.4, r * 0.15, sw=SWD - 2)]
        return G(b, x, y)
    it += [tube("M790,690 L870,750", 20), brush(890, 780, 80)]
    it += [arch_wheel(220, 62), arch_wheel(640, 62)]
    it += [leaf(960, 700, 0.8, rot=30), leaf(900, 650, 0.7, rot=-40), puff(950, 760, 0.45)]
    return page(it)


def snowplow():
    it = [cloud(250, 140, 0.8), cloud(780, 120, 0.65)]
    for (fx, fy) in [(120, 300), (420, 250), (620, 320), (900, 270), (300, 380), (1000, 400)]:
        it.append(snowflake(fx, fy, 22))
    it += [pine(130, 690, 0.9), pine(270, 660, 0.7)]
    it += [P("M30,700 Q160,640 300,690 Q420,650 520,700 L520,820 L30,820 Z", sw=SW)]
    it += [Ln(f"M30,{GY} L1120,{GY}", sw=SW)]
    it += [verge(snow=True)]
    # dump body
    it += [P("M140,720 L120,500 L560,500 L580,720 Z")]
    it += [Ln("M180,540 L200,690 M280,540 L290,690 M380,540 L385,690 M480,540 L480,690", sw=SWD)]
    it += cab(570, 830, 440, 730, "panda", hat="helmet")
    # plough arm + curved blade
    it += [R(820, 660, 60, 30, rx=10, sw=SWD)]
    it += [P("M870,530 Q960,550 960,640 Q960,740 900,810 L860,810 Q900,720 880,550 Z")]
    # snow pile pushed ahead
    it += [P("M940,820 Q930,740 970,720 Q1010,690 1050,730 Q1100,720 1110,780 Q1130,800 1120,820 Z", sw=SW)]
    it += [C(1060, 685, 18, sw=SWD), C(990, 675, 12, sw=SWD)]
    it += [arch_wheel(250), arch_wheel(470), arch_wheel(720)]
    return page([G(it, 10, 40, 0.86)])


def mail_van():
    it = [sun(880, 110, 46), cloud(440, 100, 0.7), road(GY)]
    it += [tall_house(150, 820, 260, 450, chimney=True), tall_house(560, 820, 260, 470)]
    # mailbox on post
    it += [R(40, 520, 30, 300, sw=SWD), P("M0,520 L0,450 Q0,400 55,400 Q110,400 110,450 L110,520 Z"),
           Ln("M110,440 L140,440 L140,400 L170,400 L170,440", sw=SWD)]
    # van body
    vd = ("M170,740 L170,400 Q170,350 230,350 L640,350 Q720,352 760,440 L800,540 "
          "Q900,555 900,620 L900,720 Q900,740 880,740 Z")
    it += [P(vd)]
    wd = "M640,380 Q700,384 730,450 L760,540 L640,540 Z"
    it += [clip_window(wd, "dog", 694, 500, 0.8, hat="cap")]
    it += [Ln("M620,370 L620,740", sw=SWD), R(560, 580, 40, 14, rx=7, sw=SWD - 2)]
    # envelope with heart on the side
    it += [R(240, 420, 300, 200, rx=14, sw=SW), Ln("M240,430 L390,540 L540,430", sw=SWD),
           heart(390, 580, 1.0, sw=SWD)]
    it += [R(880, 590, 30, 40, rx=10, sw=SWD), R(860, 690, 60, 40, rx=12, sw=SWD), Ln("M170,660 L900,660", sw=SWD)]
    it += [arch_wheel(300, 70), arch_wheel(760, 70)]
    # parcels stacked by the van
    it += [R(890, 700, 120, 120, rx=8), Ln("M950,700 L950,820", sw=SWD),
           R(905, 610, 90, 90, rx=8), Ln("M905,655 L995,655", sw=SWD)]
    return page(it)


def snowmobile():
    it = [cloud(180, 140, 0.75), sun(860, 130, 50)]
    for (fx, fy) in [(420, 120), (640, 200), (110, 330), (900, 330)]:
        it.append(snowflake(fx, fy, 22))
    it += [pine(90, 690, 0.8), pine(910, 650, 0.85),
           Ln("M20,700 Q300,620 560,660 Q780,690 980,620", sw=SWD)]          # far snowy hill
    # gentle snow slope the snowmobile sits on
    it += [Ln("M20,872 L980,788", sw=SW), Ln("M120,910 Q200,890 280,900 M640,870 Q720,850 800,858", sw=SWD)]
    sm = []
    # track with bogie wheels
    sm += [R(-380, -130, 460, 130, rx=65)]
    for bx in (-310, -210, -110, -10):
        sm.append(C(bx, -65, 36, sw=SWD))
    # rescue box on the rear rack
    sm += [R(-440, -370, 150, 110, rx=14), P("M-380,-350 L-350,-350 L-350,-330 L-330,-330 L-330,-300 L-350,-300 "
                                              "L-350,-280 L-380,-280 L-380,-300 L-400,-300 L-400,-330 L-380,-330 Z", sw=SWD)]
    # long low body with a stripe and a headlight
    sm += [P("M-430,-120 L-430,-230 Q-430,-262 -400,-262 L60,-262 Q170,-262 270,-222 Q390,-176 410,-136 "
             "Q414,-110 386,-106 L-410,-106 Q-430,-106 -430,-120 Z"),
           Ln("M-400,-160 L330,-160", sw=SWD), heart(200, -205, 1.0, sw=SWD), headlight(360, -150, 18)]
    # seat
    sm += [R(-280, -300, 360, 50, rx=25)]
    # handlebar post + raised curved windscreen
    sm += [tube("M110,-255 L135,-335", 18),
           P("M150,-250 Q170,-380 250,-400 Q272,-392 266,-370 Q222,-336 224,-250 Z", sw=SW)]
    # rider: simple seated body, leg on the footrest, arm to the handlebar
    sm += [P("M-200,-300 Q-210,-460 -120,-480 Q-40,-484 -20,-410 L-10,-300 Z")]
    sm += [tube("M-100,-308 L40,-308 L60,-214", 58), E(86, -206, 46, 26)]
    sm += [tube("M-60,-428 Q40,-410 132,-342", 46), C(136, -338, 26)]
    sm += [driver("fox", -115, -560, 1.05, hat="helmet")]
    # ski on a short strut
    sm += [tube("M250,-110 L270,-26", 26),
           P("M110,-30 L380,-30 Q440,-30 452,-70 Q458,-92 478,-86 Q484,0 400,0 L110,0 Q92,-15 110,-30 Z")]
    it += [G(sm, 500, 830, 1.0, rot=-5)]
    return page(it)


def car_transporter():
    it = [cloud(240, 110, 0.75), sun(860, 110, 46), road(GY)]
    # rolling hills with a long road winding away over them
    it += [P("M20,520 Q180,330 380,420 Q560,260 760,380 Q880,300 980,360 L980,820 L20,820 Z"),
           Ln("M520,320 Q470,380 560,420 Q650,460 600,520", sw=SWD), Ln("M560,316 Q520,380 610,420 Q710,470 680,520", sw=SWD),
           tree(200, 420, 0.55), tree(880, 380, 0.5)]
    # trailer frame
    it += [R(30, 700, 720, 40, rx=10)]
    it += [R(40, 520, 700, 30, rx=10)]
    for xx in (60, 380, 700):
        it.append(R(xx, 550, 26, 150, sw=SWD))
    # cars: upper deck and lower deck
    it += [small_car(210, 520, 0.85), small_car(540, 520, 0.85, star_side=False)]
    it += [small_car(210, 700, 0.85, star_side=False), small_car(540, 700, 0.85)]
    # hitch + cab
    it += [R(730, 690, 80, 40, rx=10, sw=SWD)]
    it += cab(770, 990, 450, 740, "cat", hat="cap")
    it += [arch_wheel(140, 58), arch_wheel(280, 58), arch_wheel(870, 64)]
    return page(it)


ITEMS = [
    ("Fire Engine Rushes to Help", fire_engine, "Fire engines carry long ladders and hoses."),
    ("Ambulance Helps a Friend", ambulance, "Ambulances have flashing lights and a siren."),
    ("Police Car on Patrol", police_car, "Police cars have flashing lights on the roof."),
    ("Tow Truck Helps a Car", tow_truck, "A tow truck pulls cars that cannot drive."),
    ("Garbage Truck Keeps the Town Clean", garbage_truck, "Garbage trucks squash trash so more fits inside."),
    ("Street Sweeper Brushes the Road", street_sweeper, "Street sweepers clean roads with spinning brushes."),
    ("Snowplow Clears the Snow", snowplow, "A snowplow pushes snow off the road."),
    ("Mail Van Delivers the Post", mail_van, "Mail vans bring letters and parcels to homes."),
    ("Snowmobile Goes on a Rescue", snowmobile, "Snowmobiles have skis at the front to glide on snow."),
    ("Car Transporter Carries the Cars", car_transporter, "A car transporter can carry lots of cars at once."),
]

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


# ================================================================ pages

def fire_engine():
    it = [verge(), sun(130, 180, 60), cloud(560, 130, 1.0), cloud(850, 200, 0.7), road(GY)]
    # rear body with lockers
    it += [R(40, 440, 640, 290, rx=24),
           R(70, 500, 140, 170, rx=14, sw=SWD), R(230, 500, 140, 170, rx=14, sw=SWD)]
    for yy in (535, 570, 605, 640):
        it += [Ln(f"M82,{yy} L198,{yy}", sw=SWD - 3), Ln(f"M242,{yy} L358,{yy}", sw=SWD - 3)]
    # hose reel
    it += [C(520, 585, 92), C(520, 585, 66, sw=SWD), C(520, 585, 42, sw=SWD), C(520, 585, 16, sw=SWD)]
    it += [Ln("M40,720 L680,720", sw=SWD)]
    # cab
    it += cab(660, 930, 420, 730, "dog", hat="helmet")
    it += [star(740, 680, 30, sw=SWD - 1)]
    # ladder on top
    it += [R(120, 410, 40, 34, sw=SWD), R(560, 410, 40, 34, sw=SWD)]
    it += [R(50, 360, 700, 56, rx=12)]
    for xx in range(100, 720, 60):
        it.append(Ln(f"M{xx},364 L{xx},412", sw=SWD))
    it += [siren(800, 420, 1.0)]
    it += [arch_wheel(170), arch_wheel(370), arch_wheel(800)]
    return page(it)


def ambulance():
    it = [verge(), cloud(220, 170, 0.9), cloud(760, 140, 0.8), road(GY)]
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
    it = [verge(), sun(860, 160, 55), cloud(300, 170, 0.8), road(GY)]
    it += [house(60, 600, 200, 150, 0.95), pine(830, 600, 0.75)]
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
    it = [verge(), cloud(220, 140, 0.85), cloud(700, 120, 0.7), road(GY)]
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
    it = [verge(), sun(860, 140, 55), cloud(560, 140, 0.8), road(GY)]
    # body
    it += [P("M190,730 L190,400 Q190,360 230,360 L640,360 L640,730 Z")]
    for xx in (290, 390, 490, 570):
        it.append(Ln(f"M{xx},380 L{xx},700", sw=SWD))
    it += [C(440, 540, 70), star(440, 544, 44, sw=SWD)]
    # lift arm from the hopper up to the bin
    it += [tube("M150,640 L110,420", 34)]
    # bin tipping upside-down over the hopper
    bin_ = [R(-60, -150, 120, 170, rx=14), R(-70, -170, 140, 26, rx=10), C(-34, 30, 20, sw=SWD), C(34, 30, 20, sw=SWD),
            Ln("M-30,-110 L-30,-10 M0,-110 L0,-10 M30,-110 L30,-10", sw=SWD - 2)]
    it += [G(bin_, 110, 330, 0.95, rot=150)]
    # rubbish falling in: apple core, paper ball, banana-ish leaf
    it += [C(110, 440, 16, sw=SWD), leaf(150, 470, 0.6, rot=40)]
    # rear hopper
    it += [P("M190,430 L80,480 L60,720 L190,730 Z"), Ln("M80,600 L190,600", sw=SWD),
           P("M96,480 L190,446 L190,560 L90,560 Z", sw=SWD)]
    it += cab(630, 900, 430, 730, "pig", hat="cap")
    it += [siren(720, 430, 0.85)]
    it += [arch_wheel(290), arch_wheel(520), arch_wheel(790)]
    return page(it)


def street_sweeper():
    it = [verge(), cloud(220, 170, 0.8), sun(800, 150, 52), road(GY)]
    # hopper body
    it += [P("M90,720 L90,470 Q90,420 140,420 L520,420 L540,720 Z")]
    it += [R(130, 470, 330, 180, rx=24, sw=SWD), heart(295, 545, 2.2, sw=SWD)]
    # tall cab with big glass
    cd = "M520,720 L520,320 Q520,290 550,290 L740,290 Q780,292 792,330 L830,720 Z"
    wd = "M550,320 L750,320 Q766,322 772,340 L792,500 L550,500 Z"
    it += [P(cd), clip_window(wd, "mouse", 662, 440, 0.95, hat="cap")]
    it += [R(560, 530, 190, 150, rx=14, sw=SWD), R(800, 600, 30, 40, rx=10, sw=SWD)]
    it += [siren(640, 290, 0.85)]

    def brush(x, y, r):
        b = []
        for k in range(16):
            a = math.pi * 2 * k / 16
            b.append(Ln(f"M{math.cos(a)*r*0.55:.0f},{math.sin(a)*r*0.35:.0f} L{math.cos(a)*(r+26):.0f},{math.sin(a)*(r*0.42+18):.0f}", sw=SWD - 2))
        b += [E(0, 0, r * 0.7, r * 0.42), C(0, 0, 12, sw=SWD - 2)]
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
    it += [siren(660, 440, 0.85)]
    # plough arm + curved blade
    it += [R(820, 660, 60, 30, rx=10, sw=SWD)]
    it += [P("M870,530 Q960,550 960,640 Q960,740 900,810 L860,810 Q900,720 880,550 Z")]
    # snow pile pushed ahead
    it += [P("M940,820 Q930,740 970,720 Q1010,690 1050,730 Q1100,720 1110,780 Q1130,800 1120,820 Z", sw=SW)]
    it += [C(1060, 685, 18, sw=SWD), C(990, 675, 12, sw=SWD)]
    it += [arch_wheel(250), arch_wheel(470), arch_wheel(720)]
    return page([G(it, 10, 40, 0.86)])


def mail_van():
    it = [verge(), sun(140, 160, 55), cloud(680, 150, 0.85), road(GY)]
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
    it = [cloud(200, 150, 0.8), sun(840, 160, 52)]
    for (fx, fy) in [(400, 250), (620, 210), (120, 330), (700, 360)]:
        it.append(snowflake(fx, fy, 22))
    it += [pine(120, 640, 0.9), pine(880, 600, 1.0)]
    it += [P("M20,820 Q200,700 420,760 Q650,700 980,780 L980,900 L20,900 Z", sw=SW),
           E(120, 860, 50, 16, sw=SWD), E(880, 860, 50, 16, sw=SWD)]
    # track
    it += [R(160, 690, 380, 110, rx=55)]
    for xx in (230, 320, 410, 480):
        it.append(C(xx, 745, 30, sw=SWD))
    # rescue box at the back
    it += [R(140, 520, 130, 110, rx=14), P("M190,545 L220,545 L220,560 L235,560 L235,590 L220,590 L220,605 "
                                          "L190,605 L190,590 L175,590 L175,560 L190,560 Z", sw=SWD)]
    # rider: torso and far arm
    it += [P("M360,610 Q350,470 420,450 Q480,440 500,500 L520,610 Z")]
    it += [tube("M470,500 Q560,520 640,500", 40)]
    # body
    it += [P("M160,690 L180,620 Q200,600 260,600 L520,600 Q600,600 680,560 Q760,540 820,600 "
             "Q860,650 800,690 Z")]
    it += [heart(640, 640, 1.0, sw=SWD), R(260, 580, 230, 34, rx=16)]
    # rider leg on footrest
    it += [tube("M440,600 Q540,600 560,660", 54), E(580, 668, 40, 22)]
    # windscreen + handlebar + hand
    it += [P("M650,560 L700,460 Q716,450 726,470 L710,555 Z", sw=SWD), C(650, 500, 26)]
    it += [driver("fox", 430, 380, 0.95, hat="helmet")]
    # ski
    it += [tube("M730,690 L750,770", 20), P("M600,770 L860,770 Q920,770 930,730 Q940,700 960,705 "
                                           "Q960,800 870,800 L600,800 Q586,785 600,770 Z")]
    return page(it)


def car_transporter():
    it = [verge(), cloud(240, 150, 0.8), sun(860, 160, 50), road(GY)]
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

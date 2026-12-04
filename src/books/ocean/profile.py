"""Book 6: My First Big Ocean Colouring Book.

Interior line art was generated with Higgsfield (GPT Image 2.6) from the briefs in
pages.py, then traced to pure black vector paths (linetrace.py). Cover characters
are Higgsfield colourings of the same line-art characters.
"""
import base64
import io
import os

from PIL import Image

from books.ocean.ai_art import spot

TITLE = "My First Big Ocean Colouring Book"
SUBTITLE = "50 Cute and Easy Sea Animals to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "OCEAN", "Colouring Book"
RIBBON = "Fish, Whales, Turtles & More!"
NOUN = "sea animals"
SKY = ("#55C1F2", "#D8F4FF")
HILLS = ("#3FA9E6", "#1E86CF")        # rolling sea waves instead of grassy hills

MODULES = ["ocean_reef", "ocean_big", "ocean_shore", "ocean_cold", "ocean_fun"]
CATEGORY = {"ocean_reef": "Coral Reef Fish", "ocean_big": "Big Sea Animals",
            "ocean_shore": "Seashore and Rock Pools", "ocean_cold": "Polar and Deep Sea",
            "ocean_fun": "Under the Sea Fun"}
THUMBS = [0, 22, 30]                 # clownfish, turtle, penguin
STRIP_PREFIXES = ()

WELCOME_KID = [
    "Splish, splash! Dive under the waves and meet",
    "50 friendly sea animals - fish, whales, turtles,",
    "crabs, penguins and lots more ocean friends.",
    "Every page has an ocean fun fact to share.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read the animal names and fun facts aloud together.",
    "•  Ask: does it live on the reef, the beach or the icy sea?",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a splashing good time", "colouring these ocean friends."]
BACK_HEADING = "Splashing Colouring Fun!"
BACK_LINES = ["Reef fish, whales, dolphins, crabs, penguins,",
              "polar bears, submarines and seaside fun!"]
BACK_BULLETS = [
    "50 cute and easy pictures with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "An ocean fun fact on every page",
    "Builds pencil control, focus and creativity",
]

PW, PH = 850, 1100


# ------------------------------------------------------------ interior art

def title_art():
    return spot("turtle", 160, 960, 150) + spot("whale", PW/2, 975, 230) + spot("octopus", PW - 160, 960, 165)


def belongs_art():
    return spot("crab", PW/2 - 220, 905, 150) + spot("starfish", PW/2, 905, 150) + spot("clownfish", PW/2 + 220, 900, 135)


def welcome_art():
    return spot("clownfish", 175, 640, 120) + spot("turtle", PW/2, 645, 140) + spot("crab", PW - 175, 640, 125)


def cert_art():
    return spot("octopus", PW/2, 950, 210)


def thanks_art():
    return spot("whale", PW/2 - 165, 900, 190) + spot("starfish", PW/2 + 190, 900, 165)


# ------------------------------------------------------------ cover art

_COL = os.path.join(os.path.dirname(__file__), "art", "colour")


def _img(name, x, y, h, flip=False):
    """Colour character (transparent PNG), bottom-centred at (x, y), h units tall."""
    im = Image.open(os.path.join(_COL, f"{name}.png")).convert("RGBA")
    im = im.crop(im.getbbox())
    w = h * im.width / im.height
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    href = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    tf = f' transform="translate({2 * x:.1f} 0) scale(-1 1)"' if flip else ""
    return (f'<image x="{x - w / 2:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}"{tf} '
            f'preserveAspectRatio="xMidYMid meet" href="{href}"/>')


def _sand(x0, x1, y, H):
    w = x1 - x0
    return (f'<path d="M{x0},{y + 30} Q{x0 + w * 0.3},{y - 30} {x0 + w * 0.55},{y + 10} '
            f'Q{x0 + w * 0.8},{y + 45} {x1},{y - 5} L{x1},{H} L{x0},{H} Z" fill="#F7D98B" stroke="#000" '
            f'stroke-width="7"/>')


def _bubbles(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EAF8FF" fill-opacity="0.85" stroke="#000" '
                   f'stroke-width="5"/>' for x, y, r in pts)


def front_chars(fx, Wf, b, cx):
    H = b * 2 + PH + 50
    return (_bubbles([(fx + 95, b + 690, 16), (fx + 125, b + 650, 10), (fx + 560, b + 860, 13),
                      (fx + 590, b + 825, 8)]) +
            _img("whale", fx + 190, b + 880, 230) +
            _img("clownfish", fx + Wf - 175, b + 790, 115) +
            _sand(fx - b, fx + Wf + b, b + 900, H) +
            _img("turtle", fx + Wf - 165, b + 990, 150) +
            _img("octopus", cx + 15, b + 995, 225) +
            _img("crab", fx + 130, b + 995, 115))


def back_chars(x0, b):
    H = b * 2 + PH + 50
    return (_sand(x0 - b, x0 + 850, b + 975, H) +
            _img("starfish", x0 + 120, b + 1050, 95) + _img("crab", x0 + 300, b + 1050, 95) +
            _img("clownfish", x0 + 480, b + 1030, 85))

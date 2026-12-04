"""Book 4: My First Big Unicorn Colouring Book."""
from cover_art import bw
from lib import G, PAPER
import cover_chars as U
from mag_common import unicorn, sparkle, rainbow

TITLE = "My First Big Unicorn Colouring Book"
SUBTITLE = "50 Cute and Easy Unicorns and Magical Friends to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "UNICORN", "Colouring Book"
RIBBON = "Unicorns, Fairies, Mermaids & More!"
NOUN = "magical friends"

MODULES = ["mag_unicorns", "mag_unicorn_fun", "mag_fairies", "mag_mermaids", "mag_friends"]
CATEGORY = {"mag_unicorns": "Unicorns", "mag_unicorn_fun": "Unicorn Fun",
            "mag_fairies": "Fairies and Princesses", "mag_mermaids": "Mermaids",
            "mag_friends": "Magical Friends"}
THUMBS = [1, 24, 41]                 # rainbow unicorn, mushroom fairy, pegasus
STRIP_PREFIXES = ()

WELCOME_KID = [
    "Welcome to a magical world! Inside you will meet",
    "unicorns, fairies, princesses, mermaids, little dragons",
    "and lots of other magical friends.",
    "Every page has a happy, kind message just for you.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read each page's kind message aloud together.",
    "•  Ask: what colour is this unicorn's mane? What is its name?",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a magical time", "colouring with your new friends."]
BACK_HEADING = "Magical Colouring Fun!"
BACK_LINES = ["Unicorns, fairies, princesses, mermaids,",
              "little dragons and more magical friends!"]
BACK_BULLETS = [
    "50 cute and easy pictures with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "A kind, happy message on every page",
    "Builds pencil control, focus and creativity",
]

PW, PH = 850, 1100


def title_art():
    return (G(rainbow(0, 0, 230, 4, 34), PW/2, 760) + unicorn("stand", x=PW/2, y=930, s=0.5) +
            G(sparkle(0, 0, 26), 160, 640) + G(sparkle(0, 0, 20), PW - 160, 660))


def belongs_art():
    return (unicorn("sit", x=PW/2 - 170, y=1000, s=0.36, flip=True) +
            unicorn("stand", x=PW/2 + 170, y=1000, s=0.36))


def welcome_art():
    return (G(bw(U.castle()), 170, 640, 0.32) + unicorn("stand", x=PW/2, y=640, s=0.28) +
            unicorn("lie", x=PW - 170, y=640, s=0.3, eyes="sleepy"))


def cert_art():
    return unicorn("stand", x=PW/2, y=950, s=0.4, eyes="closed", mouth="open")


def thanks_art():
    return unicorn("sit", x=PW/2 - 160, y=900, s=0.34) + unicorn("lie", x=PW/2 + 180, y=900, s=0.34, eyes="sleepy")


def front_chars(fx, Wf, b, cx):
    return U.front_scene(fx, Wf, b, cx)


def back_chars(x0, b):
    return U.back_scene(x0, b)

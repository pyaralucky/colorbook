"""Book 5: My First Big Christmas Colouring Book."""
from cover_art import bw
from lib import G
import cover_chars as X
from xmas_common import santa, reindeer, snowman, xmas_tree, present, snowflake

TITLE = "My First Big Christmas Colouring Book"
SUBTITLE = "50 Cute and Easy Christmas Pictures to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "CHRISTMAS", "Colouring Book"
RIBBON = "Santa, Reindeer, Snowmen & More!"
TITLE_WORD_SIZE = 92                # "CHRISTMAS" is wide; keeps the title page inside the margins
NOUN = "Christmas pictures"
SKY = ("#3C7DD9", "#BFE6FA")
HILLS = ("#FFFFFF", "#E1F0FA")

MODULES = ["xmas_santa", "xmas_animals", "xmas_treats", "xmas_snow", "xmas_morning"]
CATEGORY = {"xmas_santa": "Santa and Friends", "xmas_animals": "Winter Animals",
            "xmas_treats": "Treats and Decorations", "xmas_snow": "Snowy Fun",
            "xmas_morning": "Christmas Morning"}
THUMBS = [1, 21, 30]                 # sleigh ride, gingerbread man, snowman
STRIP_PREFIXES = ()

WELCOME_KID = [
    "Ho ho ho! Christmas is coming! Inside you will meet",
    "Santa, his reindeer, busy elves, snowmen, cosy animals",
    "and lots of yummy treats and twinkly decorations.",
    "Every page has a happy holiday message for you.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read each page's holiday message aloud together.",
    "•  Finished pages make lovely cards and decorations for family.",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a merry time", "colouring these Christmas pictures."]
BACK_HEADING = "Merry Colouring Fun!"
BACK_LINES = ["Santa, reindeer, elves, snowmen, winter animals,",
              "yummy treats and Christmas morning surprises!"]
BACK_BULLETS = [
    "50 cute and easy pictures with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "A happy holiday message on every page",
    "A perfect stocking stuffer and advent activity",
]

PW, PH = 850, 1100


def title_art():
    return (santa(x=PW/2, y=950, s=0.55, arms="wave") + xmas_tree(185, 950, 0.38) +
            snowman(x=PW - 150, y=950, s=0.4))


def belongs_art():
    return (reindeer(x=PW/2 - 180, y=905, s=0.3, flip=True) + present(PW/2 - 60, 905, 120, 90) +
            snowman(x=PW/2 + 200, y=905, s=0.3))


def welcome_art():
    return (xmas_tree(170, 640, 0.3) + santa(x=PW/2, y=640, s=0.3, arms="wave") +
            snowman(x=PW - 170, y=640, s=0.26))


def cert_art():
    return santa(x=PW/2, y=950, s=0.42, arms="up")


def thanks_art():
    return reindeer(x=PW/2 - 170, y=900, s=0.3, pose="sit") + snowman(x=PW/2 + 190, y=900, s=0.3)


def front_chars(fx, Wf, b, cx):
    return X.front_scene(fx, Wf, b, cx)


def back_chars(x0, b):
    return X.back_scene(x0, b)

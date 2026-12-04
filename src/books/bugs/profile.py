"""Book 7: My First Big Bug Colouring Book."""
from lib import G
import cover_chars as X
from bug_common import ladybird, bee, butterfly_c, caterpillar, snail, daisy

TITLE = "My First Big Bug Colouring Book"
SUBTITLE = "50 Cute and Easy Bugs and Butterflies to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "BUG", "Colouring Book"
RIBBON = "Butterflies, Bees, Ladybirds & More!"
NOUN = "bugs"

MODULES = ["bug_butterfly", "bug_garden", "bug_flying", "bug_world", "bug_fun"]
CATEGORY = {"bug_butterfly": "Butterflies and Moths", "bug_garden": "Garden Bugs",
            "bug_flying": "Buzzing and Flying Bugs", "bug_world": "Bugs Around the World",
            "bug_fun": "Bug Friends Fun"}
THUMBS = [0, 10, 20]                 # monarch, ladybird, bee
STRIP_PREFIXES = ()

WELCOME_KID = [
    "Buzz, flutter, wiggle! Come and meet 50 friendly",
    "bugs - butterflies, bees, ladybirds, snails, beetles",
    "and lots of tiny garden friends from around the world.",
    "Every page has a bug fact to share.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read the bug names and fun facts aloud together.",
    "•  Go on a bug hunt outside and spot the bugs from the book!",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a buzzing good time", "colouring these little bug friends."]
BACK_HEADING = "Buzzing Colouring Fun!"
BACK_LINES = ["Butterflies, bees, ladybirds, snails, beetles,",
              "dragonflies and bug friends from around the world!"]
BACK_BULLETS = [
    "50 cute and easy bugs with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "A bug name and fun fact on every page",
    "Builds pencil control, focus and creativity",
]

PW, PH = 850, 1100


def title_art():
    return (butterfly_c(PW/2, 965, 0.62) + ladybird(170, 965, 0.5) + snail(PW - 170, 965, 0.45))


def belongs_art():
    return (bee(PW/2 - 210, 905, 0.4) + daisy(PW/2, 905, 0.6, stem=160) + ladybird(PW/2 + 210, 905, 0.4))


def welcome_art():
    return (caterpillar(185, 640, 0.36) + butterfly_c(PW/2, 645, 0.38) + bee(PW - 175, 640, 0.36))


def cert_art():
    return bee(PW/2, 950, 0.62)


def thanks_art():
    return snail(PW/2 - 170, 900, 0.5) + butterfly_c(PW/2 + 180, 900, 0.45)


def front_chars(fx, Wf, b, cx):
    return X.front_scene(fx, Wf, b, cx)


def back_chars(x0, b):
    return X.back_scene(x0, b)

"""Book 1: My First Big Animal Colouring Book."""
import cover_art as A
from cover_art import bw
from lib import G, R, Ln, star, heart, SW

TITLE = "My First Big Animal Colouring Book"
SUBTITLE = "50 Cute and Easy Animals to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "ANIMAL", "Colouring Book"
RIBBON = SUBTITLE
NOUN = "animals"                     # "for colouring all 50 animals"

# art modules (in src/) and their categories, in book order
MODULES = ["art_farm", "art_wild", "art_jungle", "art_birds", "art_sea", "art_baby"]
CATEGORY = {"art_farm": "Farm Animals", "art_wild": "Wild Animals", "art_jungle": "Jungle Animals",
            "art_birds": "Birds", "art_sea": "Sea Animals", "art_baby": "Cute Baby Animals"}
THUMBS = [20, 37, 45]                # interior pictures shown on the back cover
STRIP_PREFIXES = ("Baby", "Little", "Happy")   # for the species-uniqueness check

WELCOME_KID = [
    "Inside this book you will find 50 friendly animals",
    "waiting for you to give them beautiful colours.",
    "Visit the farm, the forest, the jungle, the sky",
    "and the deep blue sea. Have fun and be creative!",
    "There is no right or wrong way to colour.",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read each animal's name together to build early reading.",
    "•  Talk about the animal: where does it live? What sound does it make?",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had lots of fun colouring", "these animal friends."]
BACK_HEADING = "Hours of Colouring Fun!"
BACK_LINES = ["Meet 50 adorable animals from the farm, the forest,",
              "the jungle, the sky and the deep blue sea!"]
BACK_BULLETS = [
    "50 cute and easy pictures with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "Builds pencil control, focus and creativity",
    "Learn animal names on every page",
]


# ---------------------------------------------------- interior page art (B&W)
# Page coordinates: 850 x 1100 units (0.01 in).
PW, PH = 850, 1100


def title_art():
    return (G(bw(A.lion()), PW/2, 760, 0.62) + G(bw(A.elephant()), PW/2 + 255, 820, 0.42) +
            G(bw(A.bunny()), PW/2 - 245, 840, 0.42))


def belongs_art():
    return (G(bw(A.giraffe()), PW/2 + 10, 790, 0.5) +
            f'<rect x="100" y="900" width="{PW - 200}" height="120" fill="#fff"/>' +
            Ln(f"M110,900 Q{PW/2},870 {PW-110},900", sw=SW) +
            G(bw(A.panda()), 250, 830, 0.55) + G(bw(A.bunny()), PW - 250, 850, 0.5))


def welcome_art():
    return (G(bw(A.toucan()), 170, 560, 0.75) + G(bw(A.turtle()), PW - 205, 610, 0.55) +
            G(bw(A.sun_face(70)), PW/2 - 50, 560, 0.72))


def cert_art():
    return G(bw(A.lion()), PW/2, 790, 0.5)


def thanks_art():
    return G(bw(A.panda()), PW/2 - 150, 790, 0.5) + G(bw(A.elephant()), PW/2 + 160, 790, 0.45)


# ------------------------------------------------------- cover art (colour)

def front_chars(fx, Wf, b, cx):
    out = [
        G(A.giraffe(), fx + 160, b + 720, 0.62),
        G(A.elephant(), fx + Wf - 175, b + 820, 0.6),
        G(A.toucan(), fx + Wf - 200, b + 672, 0.45, flip=True),
        G(A.lion(), cx + 5, b + 840, 0.7),
        G(A.panda(), fx + 160, b + 965, 0.5),
        G(A.bunny(), fx + Wf - 150, b + 985, 0.45),
        G(A.butterfly_c(-20), fx + 330, b + 610, 0.9),
        G(A.butterfly_c(15), fx + Wf - 380, b + 640, 0.75),
    ]
    for x, y, c in [(fx + 300, b + 1000, A.PINK), (fx + Wf - 290, b + 1010, A.PURPLE),
                    (fx + 50, b + 1060, A.YELLOW), (fx + Wf - 45, b + 880, A.PINK)]:
        out.append(G(A.flower_c(c), x, y, 0.9))
    return "".join(out)


def back_chars(x0, b):
    return (G(A.bunny(), x0 + 120, b + 1010, 0.35) + G(A.turtle(), x0 + 320, b + 1035, 0.32) +
            G(A.panda(), x0 + 510, b + 1000, 0.33))

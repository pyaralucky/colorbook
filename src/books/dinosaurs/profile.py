"""Book 2: My First Big Dinosaur Colouring Book."""
import cover_art as A
from cover_art import bw
from lib import G, R, Ln, star, heart, SW
import cover_chars as D

TITLE = "My First Big Dinosaur Colouring Book"
SUBTITLE = "50 Cute and Easy Dinosaurs to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "DINOSAUR", "Colouring Book"
RIBBON = SUBTITLE
NOUN = "dinosaurs"

MODULES = ["dino_plant", "dino_meat", "dino_sky_sea", "dino_baby", "dino_prehistoric"]
CATEGORY = {"dino_plant": "Plant-Eaters", "dino_meat": "Meat-Eaters",
            "dino_sky_sea": "Flying and Swimming Reptiles", "dino_baby": "Baby Dinosaurs",
            "dino_prehistoric": "Prehistoric Friends"}
THUMBS = [0, 10, 30]                 # Triceratops, T. rex, baby Maiasaura
STRIP_PREFIXES = ("Baby",)

WELCOME_KID = [
    "Stomp, stomp, ROAR! Travel back in time to meet",
    "50 friendly dinosaurs and prehistoric animals.",
    "Some are huge, some are tiny, some fly and some swim.",
    "Every page has a dino name and a fun fact to share.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read the dinosaur names and fun facts aloud together.",
    "•  Ask: is it a plant-eater or a meat-eater? Can it fly or swim?",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a roaring good time", "colouring these dinosaur friends."]
BACK_HEADING = "Roaring Colouring Fun!"
BACK_LINES = ["Meet 50 friendly dinosaurs, flying reptiles,",
              "sea monsters, baby dinos and Ice Age animals!"]
BACK_BULLETS = [
    "50 cute and easy dinosaurs with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "A dino name and fun fact on every page",
    "Builds pencil control, focus and creativity",
]

PW, PH = 850, 1100


def title_art():
    return (G(bw(D.trex()), PW/2, 770, 0.6) + G(bw(D.triceratops()), PW/2 + 250, 860, 0.38, flip=True) +
            G(bw(D.egg_baby()), PW/2 - 255, 850, 0.45))


def belongs_art():
    return (G(bw(D.brachio()), PW/2 + 150, 875, 0.38) +
            f'<rect x="100" y="900" width="{PW - 200}" height="120" fill="#fff"/>' +
            Ln(f"M110,900 Q{PW/2},870 {PW-110},900", sw=SW) +
            G(bw(D.stego()), 230, 850, 0.38) + G(bw(D.egg_baby()), PW - 230, 860, 0.42))


def welcome_art():
    return (G(bw(D.pteranodon()), 180, 560, 0.42) + G(bw(D.volcano()), PW/2, 610, 0.5) +
            G(bw(D.triceratops()), PW - 190, 600, 0.36, flip=True))


def cert_art():
    return G(bw(D.trex()), PW/2, 800, 0.48)


def thanks_art():
    return G(bw(D.stego()), PW/2 - 170, 800, 0.4) + G(bw(D.egg_baby()), PW/2 + 180, 800, 0.45)


def front_chars(fx, Wf, b, cx):
    return D.front_scene(fx, Wf, b, cx)


def back_chars(x0, b):
    return (G(D.egg_baby(), x0 + 120, b + 1015, 0.33) + G(D.stego(), x0 + 330, b + 1025, 0.28) +
            G(D.triceratops(), x0 + 540, b + 1025, 0.27))

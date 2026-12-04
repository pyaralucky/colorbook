"""Book 3: My First Big Vehicle Colouring Book."""
import cover_art as A
from cover_art import bw
from lib import G, R, Ln, SW
import cover_chars as V

TITLE = "My First Big Vehicle Colouring Book"
SUBTITLE = "50 Cute and Easy Vehicles to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

COVER_LINE1, COVER_WORD, COVER_LINE3 = "My First Big", "VEHICLE", "Colouring Book"
RIBBON = SUBTITLE
NOUN = "vehicles"

MODULES = ["veh_road", "veh_build", "veh_help", "veh_sky", "veh_water_rail"]
CATEGORY = {"veh_road": "On the Road", "veh_build": "Construction and Farm",
            "veh_help": "Helpers and Big Trucks", "veh_sky": "Sky and Space",
            "veh_water_rail": "Boats and Trains"}
THUMBS = [20, 33, 47]                 # fire engine, rocket, steam train
STRIP_PREFIXES = ()

WELCOME_KID = [
    "Beep beep! Vroom! Get ready to meet 50 amazing",
    "vehicles: cars, trucks, diggers, planes, boats and trains.",
    "A friendly animal is driving every single one!",
    "Every page has the vehicle's name and a fun fact.",
    "Pick your favourite colours - there is no wrong way!",
]
WELCOME_GROWN = [
    "•  Pictures are printed on one side only - colour with confidence.",
    "•  Thick, simple lines suit little hands, ages 3 to 8.",
    "•  Read the vehicle names and fun facts aloud together.",
    "•  Ask: does it go on roads, rails, water or in the sky?",
    "•  Crayons and coloured pencils work best; slip card behind for markers.",
]
THANKS_LINES = ["We hope you had a beeping good time", "colouring these vehicles."]
BACK_HEADING = "Beep Beep! Colouring Fun!"
BACK_LINES = ["Cars, trucks, diggers, planes, rockets,",
              "boats and trains - with animal drivers!"]
BACK_BULLETS = [
    "50 cute and easy vehicles with big, bold lines",
    "Perfect for little hands - ages 3 to 8",
    "Single-sided pages - no bleed-through",
    "A vehicle name and fun fact on every page",
    "Builds pencil control, focus and creativity",
]

PW, PH = 850, 1100


def title_art():
    return (G(bw(V.fire_engine()), PW/2 + 60, 900, 0.55) + G(bw(V.balloon()), 150, 640, 0.36) +
            G(bw(V.plane()), PW - 170, 600, 0.34))


def belongs_art():
    return (G(bw(V.car()), PW/2 - 160, 920, 0.4) + G(bw(V.digger()), PW/2 + 190, 920, 0.36))


def welcome_art():
    return (G(bw(V.balloon()), 150, 560, 0.3) + G(bw(V.plane()), PW/2, 560, 0.32) +
            G(bw(V.rocket()), PW - 150, 560, 0.28))


def cert_art():
    return G(bw(V.fire_engine()), PW/2, 850, 0.45)


def thanks_art():
    return G(bw(V.car()), PW/2 - 180, 820, 0.36) + G(bw(V.rocket()), PW/2 + 190, 780, 0.3)


def front_chars(fx, Wf, b, cx):
    return V.front_scene(fx, Wf, b, cx)


def back_chars(x0, b):
    return V.back_scene(x0, b)

"""Book 6 page list: title, fun fact, and the scene brief used to generate the art.

Line art is generated with Higgsfield (GPT Image 2.6), saved as 1-bit PNGs in
art/NN.png, and traced to pure black vector paths at build time (trace.py).
"""

STYLE = ("Children's colouring book page for ages 3-8. Kawaii cartoon style, thick bold clean black "
         "outlines of uniform weight, large simple shapes with big open white spaces to colour, pure "
         "white background, black line art only, no shading, no grey, no hatching, no solid black "
         "fills except tiny eye pupils, no text, no letters, no numbers, no border, no frame. "
         "Portrait page composition that fills the page. Scene: ")

SECTIONS = {
    "reef": "Coral Reef Fish",
    "big": "Big Sea Animals",
    "shore": "Seashore and Rock Pools",
    "cold": "Polar and Deep Sea",
    "fun": "Under the Sea Fun",
}

# (section, title, fun fact, scene brief)
PAGES = [
    ("reef", "Clownfish Hides in the Anemone", "Clownfish live safely among stinging sea anemones.",
     "a cute happy clownfish peeking out of a sea anemone on a coral reef, with a few bubbles"),
    ("reef", "Angelfish Swims by the Coral", "Angelfish have tall, flat bodies.",
     "a cute angelfish with tall striped fins swimming past branching coral and wavy sea plants, bubbles"),
    ("reef", "Pufferfish Puffs Up", "A pufferfish can blow itself up like a ball.",
     "a round puffed-up pufferfish with short soft spikes and a surprised happy face, a small fish friend, seaweed and pebbles"),
    ("reef", "Seahorse Holds On Tight", "Seahorses hold on to seaweed with their tails.",
     "a cute seahorse curling its tail around a tall stalk of seagrass, bubbles and a few shells on the sand"),
    ("reef", "Butterflyfish and Bubbles", "Butterflyfish often swim in pairs.",
     "two cute butterflyfish swimming side by side blowing bubbles above a coral reef"),
    ("reef", "Parrotfish Munches Coral", "Parrotfish have teeth shaped like a parrot's beak.",
     "a cute parrotfish with big scales nibbling a piece of coral, sand and small rocks"),
    ("reef", "Lionfish Shows Its Fins", "Lionfish have long, frilly fins.",
     "a friendly cute lionfish with big fan-like striped fins spread out, rocks and sea plants"),
    ("reef", "Boxfish Says Hello", "Boxfish are shaped almost like a box.",
     "a cube-shaped cute boxfish with big round spots waving a fin, shells and starfish on the sandy sea floor"),
    ("reef", "Swordfish Zooms Past", "Swordfish are some of the fastest fish in the sea.",
     "a cute swordfish with a long pointed bill zooming through the water, swoosh lines and bubbles, seaweed below"),
    ("reef", "Moray Eel Peeks From Its Cave", "Moray eels hide in rocky holes on the reef.",
     "a friendly smiling moray eel peeking out of a round rock cave, small fish and coral around it"),

    ("big", "Humpback Whale Sings", "Humpback whales sing long, beautiful songs.",
     "a big cute humpback whale swimming underwater with musical notes and bubbles around it, small fish"),
    ("big", "Dolphin Jumps Over the Waves", "Dolphins breathe air through a blowhole on their head.",
     "a happy dolphin leaping in an arc over ocean waves, sun and fluffy clouds in the sky"),
    ("big", "Shark Says Hi", "Sharks grow new teeth all through their lives.",
     "a friendly cute shark with a closed-mouth smile waving a fin, little fish and seaweed, not scary"),
    ("big", "Orca Splashes in the Sea", "Orcas live in family groups called pods.",
     "a cute orca whale jumping out of the sea with a big splash, simple waves"),
    ("big", "Manta Ray Glides", "Manta rays glide through the water like birds.",
     "a cute manta ray gliding with wide wing-like fins, small fish following it, bubbles"),
    ("big", "Narwhal Shows Its Tusk", "A narwhal's tusk is really a very long tooth.",
     "a cute narwhal with a long spiral tusk swimming in icy water under floating ice, bubbles"),
    ("big", "Hammerhead Swims Along", "Hammerhead sharks have an eye on each end of their head.",
     "a cute friendly hammerhead shark swimming over a coral reef, small fish, not scary"),
    ("big", "Manatee Munches Seagrass", "Manatees are gentle giants, sometimes called sea cows.",
     "a cute chubby manatee eating seagrass on the sea floor, bubbles"),
    ("big", "Beluga Whale Smiles", "Beluga whales can make lots of different sounds.",
     "a cute smiling beluga whale with a round forehead swimming under floating ice, bubbles"),
    ("big", "Sunfish Floats Near the Surface", "The ocean sunfish is one of the heaviest fish in the world.",
     "a cute round ocean sunfish floating just below the water surface, the sun shining above the waves"),

    ("shore", "Crab Waves Its Claws", "Crabs walk sideways.",
     "a cute crab waving both claws on a sandy beach, shells, a palm tree and small waves behind"),
    ("shore", "Starfish on the Sand", "A starfish can grow back a lost arm.",
     "a cute smiling starfish lying on the sand with seashells, pebbles and gentle waves"),
    ("shore", "Turtle Swims Home", "Sea turtles can hold their breath for a long time.",
     "a cute sea turtle with a patterned shell swimming among seaweed and bubbles"),
    ("shore", "Octopus Juggles Shells", "An octopus has eight arms.",
     "a cute happy octopus holding seashells in its curly arms, rocks and sea plants"),
    ("shore", "Lobster in a Rock Pool", "Lobsters have a hard shell to protect them.",
     "a cute lobster sitting in a rock pool with pebbles, seaweed and a small shell"),
    ("shore", "Hermit Crab Finds a New Shell", "Hermit crabs move into bigger shells as they grow.",
     "a cute hermit crab peeking out of a big spiral shell next to an empty shell on the sand"),
    ("shore", "Jellyfish Floats By", "Jellyfish have no bones and no brain.",
     "two cute jellyfish with round domes and long wavy tentacles floating, bubbles"),
    ("shore", "Seagull on the Pier", "Seagulls love to fly over the beach.",
     "a cute seagull standing on a wooden pier post, sea, clouds and the sun behind"),
    ("shore", "Pelican Catches a Fish", "Pelicans scoop up fish in the pouch under their beak.",
     "a cute pelican floating on the water with a little fish in its big beak pouch, waves and clouds"),
    ("shore", "Sandcastle by the Sea", "Wet sand is best for building sandcastles.",
     "a big sandcastle with towers and a blank flag, a bucket and spade, seashells and small waves"),

    ("cold", "Penguin Dives In", "Penguins can't fly, but they are super swimmers.",
     "a cute penguin diving off the edge of an ice floe into the water, little fish below"),
    ("cold", "Seal Pup on the Ice", "Baby seals are called pups.",
     "a fluffy cute seal pup lying on an ice floe with snowflakes, water around"),
    ("cold", "Walrus Says Hello", "Walruses use their tusks to pull themselves onto the ice.",
     "a cute walrus with small tusks waving a flipper while sitting on ice, icebergs behind"),
    ("cold", "Polar Bear on the Iceberg", "Polar bears are excellent swimmers.",
     "a cute polar bear standing on an iceberg in the sea, small waves and snowflakes"),
    ("cold", "Puffin on the Cliff", "Puffins have bright, colourful beaks.",
     "a cute puffin standing on a grassy cliff top above the sea, flowers and clouds"),
    ("cold", "Anglerfish Lights the Way", "Anglerfish have a glowing light on their head.",
     "a cute friendly anglerfish with a little round light on its head, tiny fish following the light, bubbles, white background"),
    ("cold", "Squid Swims in the Deep", "Squid can squirt ink to escape.",
     "a cute squid with big eyes and wavy tentacles swimming, bubbles and small fish"),
    ("cold", "Nautilus Spins Its Shell", "A nautilus lives inside a spiral shell.",
     "a cute nautilus with a big striped spiral shell and little tentacles, bubbles and sea plants"),
    ("cold", "Shrimp Dance on the Seabed", "Some shrimp clean the teeth of bigger fish.",
     "two cute little shrimp dancing on the sea floor among sea plants and pebbles, bubbles"),
    ("cold", "Otter Floats on Its Back", "Sea otters hold hands while they sleep.",
     "a cute sea otter floating on its back holding a seashell on its tummy, gentle waves and kelp"),

    ("fun", "Treasure Chest on the Seabed", "Pirates once hid gold in treasure chests.",
     "an open treasure chest full of coins and pearls on the sea floor, small fish and a starfish"),
    ("fun", "Shipwreck Becomes a Home", "Old shipwrecks become homes for sea creatures.",
     "a sunken wooden sailing ship resting on the sea floor with coral and fish swimming around it"),
    ("fun", "Submarine Explores the Deep", "Submarines can travel deep under the sea.",
     "a round cute submarine with porthole windows and a periscope exploring underwater, fish and bubbles"),
    ("fun", "Diver Meets the Fish", "Divers carry air tanks so they can breathe underwater.",
     "a cute cartoon child scuba diver with a mask and flippers waving at friendly fish, coral and bubbles"),
    ("fun", "Lighthouse by the Sea", "Lighthouses shine a light to guide ships at night.",
     "a striped lighthouse on rocks by the sea, waves, seagulls and clouds"),
    ("fun", "Sailboat on the Waves", "Sailboats use the wind to move.",
     "a cute little sailboat on rolling waves, the sun, clouds and a leaping fish"),
    ("fun", "Kelp Forest Hide and Seek", "Kelp is a giant seaweed that grows like a forest.",
     "tall wavy kelp seaweed with small cute fish hiding and peeking between the leaves, bubbles"),
    ("fun", "Coral Reef Party", "Coral reefs are home to thousands of sea creatures.",
     "a happy group of cute fish, a sea turtle and a crab together on a colourful coral reef with bubbles"),
    ("fun", "Rockpool Explorer", "Look closely in rock pools to find tiny creatures.",
     "a cute cartoon child with a bucket and net looking into a rock pool with a crab and a starfish"),
    ("fun", "Beach Day with Friends", "Always wear sun cream at the beach!",
     "two cute cartoon children playing with a beach ball under a beach umbrella, waves and the sun"),
]

# Spot illustrations for the front/back matter and (coloured) for the cover.
SPOTS = {
    "turtle": "a single cute sea turtle swimming, side view",
    "whale": "a single cute smiling whale with a little water spout",
    "octopus": "a single cute happy octopus waving its arms",
    "crab": "a single cute crab waving its claws",
    "clownfish": "a single cute clownfish",
    "starfish": "a single cute smiling starfish",
}
SPOT_STYLE = ("Children's colouring book spot illustration. Kawaii cartoon style, thick bold clean black "
              "outlines of uniform weight, simple shapes, pure white background, black line art only, no "
              "shading, no grey, no text, no border, no background scenery, isolated character centred: ")

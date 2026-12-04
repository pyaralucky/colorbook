# My First Big Animal Colouring Book

*50 Cute and Easy Animals to Colour*: an original children's colouring book (ages 3–8), produced as print-ready files for **Amazon KDP** (8.5 x 11 in paperback, black-and-white interior, full-colour cover).

## Deliverables (`output/`)

| File | What it is |
|---|---|
| `interior.pdf` | Print-ready interior, 108 pages, 8.5 x 11 in, no bleed, vector line art, fonts embedded |
| `cover.pdf` | Full-colour wraparound cover (back + spine + front) at exact KDP size, 0.125 in bleed |
| `cover_preview.png` | Cover preview image |
| `cover_guides_preview.png` | Cover with trim (red), safe zone (pink), spine (blue) and barcode (orange) guides. **Not for upload** |
| `front_cover.png` | Front cover only (for marketing and thumbnail checks) |
| `illustrations/png/` | 50 individual illustrations, 300 dpi at printed size (2190 x 2518 px) |
| `illustrations/svg/` | 50 individual illustrations as scalable vector files |
| `illustration_list.csv` | Content checklist: number, category, title, interior page |
| `page_map.txt` | Page-by-page map of the interior |
| `QC_REPORT.md` | Automated quality-control results |

The listing copy, keywords, categories, pricing, royalty and publishing checklist are in **[PUBLISHING_GUIDE.md](PUBLISHING_GUIDE.md)**.

## Interior layout (108 pages)

| Page | Content |
|---|---|
| 1 | Title page |
| 2 | Copyright page |
| 3 | This Book Belongs To |
| 4 | blank |
| 5 | Welcome page + tips for grown-ups |
| 6 | Test Your Colours |
| 7–106 | 50 colouring pages, each on a right-hand page with a **blank reverse side** |
| 107 | "Great Job!" certificate (closing page) |
| 108 | Thank-you page |

## Content checklist (50 illustrations)

**Farm animals (10):** Cow in the Flower Field · Pig Splashes in the Mud · Sheep Watches the Clouds · Horse Gallops Through the Meadow · Goat Climbs a Little Hill · Hen Sits on Her Nest · Duck Goes for a Swim · Bunny and the Big Carrot · Donkey Carries the Apples · Rooster Says Good Morning

**Wild animals (10):** Bear Finds Some Honey · Fox Plays in the Leaves · Deer in the Forest · Raccoon Peeks from a Log · Squirrel Gathers Acorns · Hedgehog and the Mushroom · Wolf Sings to the Moon · Polar Bear on the Ice · Kangaroo Jumps High · Koala Hugs a Tree

**Jungle animals (10):** Lion Takes a Nap · Elephant Sprays Water · Giraffe Munches Leaves · Monkey Swings on a Vine · Tiger Hides in the Grass · Zebra Says Hello · Hippo Bathes in the River · Sloth Hangs Around · Happy Crocodile by the Pond · Panda Eats Bamboo

**Birds (5):** Owl Under the Stars · Toucan on a Branch · Penguin Slides on the Ice · Flamingo Stands on One Leg · Peacock Shows Its Feathers

**Sea animals (10):** Whale Says Hi · Dolphin Jumps the Waves · Octopus Waves Hello · Turtle Swims Along · Crab on the Beach · Seahorse in the Seaweed · Starfish and Seashells · Puffer Fish Puffs Up · Jellyfish Dance · Seal Plays with a Ball

**Cute baby animals (5):** Kitten and the Yarn Ball · Puppy's Favourite Bone · Hamster's Snack Time · Little Mouse Finds Cheese · Baby Otter Floats Along

## How the art is made

Every illustration is original vector line art written as code (`src/art_*.py`), built from the shared toolkit in `src/lib.py`. No image-generation model, clip art or third-party artwork was used. This guarantees:

- pure black outlines on pure white, with no grey, gradients or textures;
- thick, consistent line weights and large colouring areas;
- infinite print resolution, because the interior PDF is fully vector;
- no text, signatures or watermarks inside the artwork.

Fonts: **Fredoka** and **Nunito**, both under the SIL Open Font License (licence files in `fonts/`). The licence permits embedding them in commercial PDFs.

## Rebuilding

Requirements: Python 3, `cairosvg`, `pypdf`, `pymupdf`, `Pillow`, and `poppler-utils` (for `pdffonts`). Install the fonts in `fonts/` (e.g. copy them to `~/.fonts` and run `fc-cache -f`).

```bash
cd src
python build.py   # writes everything into ../output
python qc.py      # runs all quality checks -> ../output/QC_REPORT.md
```

To change the author or imprint name, edit `AUTHOR` in `src/config.py` and rebuild. The cover, spine, title page and copyright page all update. If the page count ever changes, the spine width and cover size are recalculated automatically.

To preview one category while editing art: `python render_preview.py art_jungle`.

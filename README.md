# My First Big Colouring Books

A series of original children's colouring books (ages 3–8), produced as print-ready files for **Amazon KDP**: 8.5 x 11 in paperback, black-and-white interior, full-colour cover.

| # | Book | Files | Publishing kit |
|---|---|---|---|
| 1 | **My First Big Animal Colouring Book**: *50 Cute and Easy Animals to Colour* | `output/animals/` | [docs/animals/PUBLISHING_GUIDE.md](docs/animals/PUBLISHING_GUIDE.md) |
| 2 | **My First Big Dinosaur Colouring Book**: *50 Cute and Easy Dinosaurs to Colour* | `output/dinosaurs/` | [docs/dinosaurs/PUBLISHING_GUIDE.md](docs/dinosaurs/PUBLISHING_GUIDE.md) |
| 3 | **My First Big Vehicle Colouring Book**: *50 Cute and Easy Vehicles to Colour* | `output/vehicles/` | [docs/vehicles/PUBLISHING_GUIDE.md](docs/vehicles/PUBLISHING_GUIDE.md) |
| 4 | **My First Big Unicorn Colouring Book**: *50 Cute and Easy Unicorns and Magical Friends to Colour* | `output/unicorns/` | [docs/unicorns/PUBLISHING_GUIDE.md](docs/unicorns/PUBLISHING_GUIDE.md) |
| 5 | **My First Big Christmas Colouring Book**: *50 Cute and Easy Christmas Pictures to Colour* | `output/christmas/` | [docs/christmas/PUBLISHING_GUIDE.md](docs/christmas/PUBLISHING_GUIDE.md) |
| 6 | **My First Big Ocean Colouring Book**: *50 Cute and Easy Sea Animals to Colour* (AI-assisted art) | `output/ocean/` | [docs/ocean/PUBLISHING_GUIDE.md](docs/ocean/PUBLISHING_GUIDE.md) |
| 7 | **My First Big Bug Colouring Book**: *50 Cute and Easy Bugs and Butterflies to Colour* | `output/bugs/` | [docs/bugs/PUBLISHING_GUIDE.md](docs/bugs/PUBLISHING_GUIDE.md) |

Each publishing kit has the listing description, keywords, categories, age range, pricing and royalty, and a step-by-step KDP checklist.

## Files for each book (`output/<book>/`)

| File | What it is |
|---|---|
| `interior.pdf` | Print-ready interior, 108 pages, 8.5 x 11 in, no bleed, vector line art, fonts embedded |
| `cover.pdf` | Full-colour wraparound cover (back + spine + front) at exact KDP size, 0.125 in bleed |
| `cover_preview.png` / `front_cover.png` | Cover previews (full wrap / front only) |
| `cover_guides_preview.png` | Cover with trim, safe-zone, spine and barcode guides. **Not for upload** |
| `illustrations/png/`, `illustrations/svg/` | The 50 illustrations: 300 dpi PNG and scalable SVG |
| `illustration_list.csv` | Content checklist: number, category, title, page |
| `page_map.txt` | Page-by-page map of the interior |
| `QC_REPORT.md` | Automated quality-control results |

## Interior layout (every book, 108 pages)

| Page | Content |
|---|---|
| 1 | Title page |
| 2 | Copyright page |
| 3 | This Book Belongs To |
| 4 | blank |
| 5 | Welcome page + tips for grown-ups |
| 6 | Test Your Colours |
| 7–106 | 50 colouring pages, each on a right-hand page with a **blank reverse side** (the dinosaur and vehicle books add a fun fact under each title; the unicorn book adds a kind, positive message, and the Christmas book a holiday message) |
| 107 | "Great Job!" certificate |
| 108 | Thank-you page |

## Content

**Book 1, Animals:** 10 farm, 10 wild, 10 jungle, 5 birds, 10 sea and 5 baby animals. Full list in `output/animals/illustration_list.csv`.

**Book 2, Dinosaurs:** 10 plant-eaters, 10 meat-eaters, 10 flying and swimming reptiles, 10 baby dinosaurs and 10 prehistoric friends. That's 50 different species, each with a fun fact. Full list in `src/books/dinosaurs/TITLES.md` and `output/dinosaurs/illustration_list.csv`.

**Book 3, Vehicles:** 10 on the road, 10 construction and farm, 10 helpers and big trucks, 10 sky and space, and 10 boats and trains. That's 50 different vehicles, each with a fun fact and a friendly animal driver. Vehicles have no faces and no brand names, so the art stays clearly original. Full list in `src/books/vehicles/TITLES.md`.

**Book 4, Unicorns:** 10 unicorns, 10 unicorn-fun activity pages, 10 fairies and princesses, 10 mermaids and 10 magical friends (pegasus, caticorn, narwhal, little dragons and more). Each page has a positive affirmation. All characters are original. Full list in `src/books/unicorns/TITLES.md`.

**Book 5, Christmas:** 10 Santa and friends, 10 winter animals, 10 treats and decorations, 10 snowy fun and 10 Christmas morning pages, each with a holiday message. Traditional folklore only: no trademarked characters and no religious scenes. Full list in `src/books/christmas/TITLES.md`.

**Book 6, Ocean:** 10 coral reef fish, 10 big sea animals, 10 seashore and rock pool pages, 10 polar and deep sea pages and 10 under-the-sea fun scenes, each with a fun fact. **The art in this book was generated with Higgsfield (GPT Image 2.6)** and traced to vector line art; KDP's AI disclosure must be answered "Yes" for images. Page briefs and facts are in `src/books/ocean/pages.py`.

**Book 7, Bugs:** 10 butterflies and moths, 10 garden bugs, 10 buzzing and flying bugs, 10 bugs from around the world and 10 bug-friends fun scenes, each with a fun fact. Hand-drawn vector style like Books 1–5. Full list in `src/books/bugs/TITLES.md`.

## How the art is made

**Books 1–5 and 7:** every illustration is original vector line art written as code, built from the shared toolkit in `src/lib.py`. No image-generation model, clip art or third-party artwork was used. This guarantees pure black outlines on white, with no grey, gradients or text inside the art, thick consistent lines, and infinite print resolution.

**Book 6 (Ocean):** line art generated with Higgsfield (GPT Image 2.6) from the briefs in `src/books/ocean/pages.py`, stored as 1-bit PNGs in `src/books/ocean/art/`, and traced to pure black vector paths at build time by `src/linetrace.py`. Cover characters are Higgsfield colourings of the same line art (`art/colour/`).

Fonts: **Fredoka** and **Nunito** (SIL Open Font License; licence files in `fonts/`). The licence permits embedding them in commercial PDFs.

## Project layout

```
src/
  lib.py            shared drawing toolkit (outlines, faces, scenery)
  build.py          builds interior, cover and exports for one book
  cover.py          wraparound cover generator (sizes from page count)
  qc.py             automated quality checks
  config.py         KDP print specifications
  book.py           selects the book via the BOOK environment variable
  books/animals/    profile.py (titles, text, characters) + art_*.py
  books/dinosaurs/  profile.py + dino_*.py + cover_chars.py + TITLES.md
  books/vehicles/   profile.py + veh_*.py + veh_common.py + cover_chars.py + TITLES.md
  books/unicorns/   profile.py + mag_*.py + mag_common.py + cover_chars.py + TITLES.md
  books/christmas/  profile.py + xmas_*.py + xmas_common.py + cover_chars.py + TITLES.md
  books/ocean/      profile.py + pages.py (briefs) + ocean_*.py + ai_art.py + art/ (Higgsfield line art)
  books/bugs/       profile.py + bug_*.py + bug_common.py + cover_chars.py + TITLES.md
  linetrace.py      bitmap line art -> pure black vector paths
```

## Rebuilding

Requirements: Python 3, `cairosvg`, `pypdf`, `pymupdf`, `Pillow`, `poppler-utils` (for `pdffonts`). Install the fonts in `fonts/` (copy them to `~/.fonts` and run `fc-cache -f`).

```bash
cd src
BOOK=animals python build.py && BOOK=animals python qc.py
```

```bash
cd src
BOOK=dinosaurs python build.py && BOOK=dinosaurs python qc.py
```

```bash
cd src
BOOK=vehicles python build.py && BOOK=vehicles python qc.py
```

```bash
cd src
BOOK=unicorns python build.py && BOOK=unicorns python qc.py
```

```bash
cd src
BOOK=christmas python build.py && BOOK=christmas python qc.py
```

```bash
cd src
BOOK=ocean python build.py && BOOK=ocean python qc.py
```

```bash
cd src
BOOK=bugs python build.py && BOOK=bugs python qc.py
```

To change the author or imprint name, edit `AUTHOR` in `src/books/<book>/profile.py` and rebuild.

To preview art while editing: `BOOK=dinosaurs python render_preview.py dino_meat`.

**Making another book:** copy `src/books/dinosaurs/` to a new folder and replace the titles, art modules and cover characters. Then run `BOOK=<name> python build.py`.

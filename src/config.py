"""Book metadata and print specifications (Amazon KDP paperback)."""

TITLE = "My First Big Animal Colouring Book"
SUBTITLE = "50 Cute and Easy Animals to Colour"
AGES = "Ages 3-8"
# Change this to your own author / imprint name before uploading, then rebuild.
AUTHOR = "Animal Friends Press"
YEAR = 2026

# ---- KDP print specs (verified against KDP help pages, Dec 2026) ----
TRIM_W, TRIM_H = 8.5, 11.0          # inches, large trim
INTERIOR_BLEED = False              # line art sits well inside margins -> no bleed
GUTTER_MIN = 0.375                  # inside margin for 24-150 pages
OUTSIDE_MIN = 0.25                  # outside margin, no bleed
COVER_BLEED = 0.125
SPINE_PER_PAGE_WHITE = 0.002252     # black ink, white paper
SPINE_TEXT_MIN_PAGES = 79
SPINE_CLEARANCE = 0.0625            # keep spine text this far from spine folds
SAFE = 0.25                         # keep cover text >= 0.25" inside trim (KDP min 0.125")
BARCODE_W, BARCODE_H = 2.0, 1.2     # back-cover barcode reserve, lower right
BARCODE_MARGIN = 0.25

# Interior page layout (inches)
ART_W = 7.3                         # illustration width on page
ART_TOP = 0.6

# My First Big Animal Colouring Book — KDP Publishing Kit

Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details (KDP "Paperback Details" page)

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Animal Colouring Book** |
| Subtitle | **50 Cute and Easy Animals to Colour** |
| Series | *(optional)* My First Big Colouring Books, #1 |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/animals/profile.py` and rebuild so the cover, spine and copyright page match |
| Primary audience | Not sexually explicit; reading age **3 to 8** |
| Age range | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork was drawn as original vector code (no image-generation model was used). Answer KDP's AI-content question accordingly. |
| Low-content book | **No.** A 50-illustration colouring book is regular content. KDP's low-content designation is for journals and planners and gives no ISBN. Use a free KDP ISBN so the book is distributed normally. |

### Title tip
Amazon.com shoppers search "**coloring**" (US spelling) and Amazon.in shoppers use both spellings. The title keeps the British "Colouring", and the keywords below cover "coloring". Optionally, for the US market, you can retitle to *My First Big Animal Coloring Book: 50 Cute and Easy Animals to Color*. Change `TITLE`/`SUBTITLE` in `src/books/animals/profile.py`, and replace "Colour" in the cover and page text, before rebuilding.

---

## 2. Book description (paste into KDP; basic HTML is allowed)

```html
<h2>A big, happy colouring adventure for little hands!</h2>
<p>Meet <b>50 adorable animal friends</b> on the farm, in the forest, deep in the jungle, up in the sky and under the sea! Each page shows one cute animal on its own little adventure, drawn with <b>thick, bold outlines and big, easy spaces</b> that are just right for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>: no repeats, no filler</li>
<li><b>Farm, wild, jungle, bird, sea and baby animals</b>: cows, lions, whales, owls, kittens and many more</li>
<li><b>Bold, simple lines</b> designed for children aged 3 to 8 and great for building early pencil control</li>
<li><b>Single-sided pages</b>: every picture has a blank back, so markers won't ruin the next drawing and finished art can be cut out and displayed</li>
<li><b>Animal names on every page</b> to support early reading and vocabulary</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring helps children develop <b>fine motor skills, focus, hand–eye coordination and creativity</b>, and it's a calm, screen-free activity for home, travel, classrooms and rainy days.</p>
<p>The perfect <b>gift for birthdays, holidays, Easter baskets and stocking stuffers</b> for boys and girls who love animals.</p>
<p><b>Scroll up and click "Add to Cart" to start the colouring fun today!</b></p>
```

---

## 3. Keywords (7 boxes, each under 50 characters, no repeats of title words where avoidable)

1. `animal coloring book for kids ages 4-8`
2. `coloring books for toddlers ages 2-4 3-5`
3. `easy coloring pages for preschool kindergarten`
4. `cute animals big simple bold line coloring`
5. `farm jungle sea animals activity book for kids`
6. `colouring books for kids boys girls animals`
7. `toddler gift easter basket stocking stuffer`

Rules followed: no brand names, no other authors or titles, no "best seller" or "free" claims, no Amazon program names.

---

## 4. Categories (KDP lets you pick up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Animals › General** (or *Animals › Farm Animals*)
3. **Children's Books › Activities, Crafts & Games › Activity Books**

Alternates: *Children's Books › Early Learning › Basic Concepts › Animals*, *Crafts, Hobbies & Home › Coloring Books for Grown-Ups* (avoid; wrong audience).

---

## 5. Print specifications (verified against KDP help pages)

| Setting | Value |
|---|---|
| Ink and paper | **Black & white interior, white paper** |
| Trim size | **8.5 x 11 in** (21.59 x 27.94 cm) |
| Bleed | **No bleed** (all art sits ≥ 0.6 in inside the trim) |
| Cover finish | **Matte** (premium feel, less glare) or Glossy (brighter colours). Both work. |
| Page count | **108 pages** |
| Interior file | `output/animals/interior.pdf` (8.5 x 11 in pages, vector art, fonts embedded) |
| Cover file | `output/animals/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
| Spine | 108 × 0.002252 in = 0.2432 in; spine text allowed (≥ 79 pages) |
| Barcode | Left clear: 2 x 1.2 in white box, lower right of the back cover; KDP prints the ISBN barcode there |

KDP sources consulted: Set Trim Size, Bleed, and Margins (GVBQ3CMEQW3W2VL6); Paperback Submission Guidelines (G201857950); Create a Paperback Cover (G201953020); Paperback Printing Cost (G201834340); Paperback Royalty (G201834330).

---

## 6. Pricing and royalty estimate

**Printing cost (Amazon.com, black ink, large trim, 108 pages):**
$1.00 fixed + 108 × $0.017 = **≈ $2.84 per copy**

**Royalty formula:** `royalty rate × list price − printing cost`. Since 10 June 2025, Amazon.com pays **60 %** for list prices of **$9.99 and above** and **50 %** below $9.99.

| US list price | Rate | Royalty / sale (Amazon.com) |
|---|---|---|
| $7.99 | 50 % | $4.00 − $2.84 = **$1.16** |
| $8.99 | 50 % | $4.50 − $2.84 = **$1.66** |
| **$9.99 (recommended)** | 60 % | $5.99 − $2.84 = **$3.16** |
| $10.99 | 60 % | $6.59 − $2.84 = **$3.75** |

**Recommendation:** list at **$9.99**. It unlocks the 60 % rate, nearly doubling the royalty compared with $8.99, and it's competitive for a large-format 50-page book. For a launch push you can run at $8.99 for the first 2–3 weeks, then move to $9.99.

**Amazon.in:** KDP prints locally for India and charges printing costs in INR. Enter your INR price on the pricing page and KDP shows the exact printing cost and royalty instantly. A typical price point for this format is **₹449–₹499**. Check the royalty shown before publishing (the India rate and threshold differ from the US). These INR figures couldn't be verified from this environment, so rely on the calculator.

Expanded Distribution (bookstores/libraries) pays a lower rate. It's optional; enable it only if a royalty above $0 is still shown at your price.

*Verify all figures in KDP's pricing page before publishing; Amazon can change rates.*

---

## 7. Publishing checklist

**Before upload**
- [ ] Set `AUTHOR` in `src/books/animals/profile.py` to your real name or imprint, then run `python build.py && python qc.py` from `src/`
- [ ] Confirm `output/animals/QC_REPORT.md` shows all checks PASS
- [ ] Flip through `output/animals/interior.pdf` and look at `output/animals/cover_preview.png`

**KDP: Paperback Details**
- [ ] Title, subtitle, author exactly as printed on the cover
- [ ] Description (section 2), 7 keywords (section 3), 3 categories (section 4)
- [ ] Reading age 3–8; "No" to sexually explicit content
- [ ] AI-content disclosure answered (no AI-generated images)

**KDP: Paperback Content**
- [ ] Get a free KDP ISBN (or use your own)
- [ ] Print options: Black & white interior, White paper, 8.5 x 11 in, **No bleed**, Matte or Glossy cover
- [ ] Upload `output/animals/interior.pdf`
- [ ] Upload `output/animals/cover.pdf` (choose "Upload a cover you already have")
- [ ] Launch Previewer: check that every colouring page has a blank back, nothing is flagged outside margins, and the barcode area is clear
- [ ] Confirm the spine width KDP shows equals 0.2432 in for 108 pages (if KDP reports a different page count, rebuild)

**KDP: Paperback Rights & Pricing**
- [ ] Territories: all
- [ ] Primary marketplace Amazon.com, $9.99; set Amazon.in price (e.g. ₹499) and check its royalty
- [ ] Order a printed proof copy before (or right after) publishing: check line darkness, margins, cover colour

**After publishing**
- [ ] Add the book to Amazon Author Central
- [ ] Upload interior preview images (from `output/animals/illustrations/png/`) to A+ Content and the listing
- [ ] Consider Amazon Ads (sponsored products) on keywords: "animal coloring book toddler", "coloring book ages 3-5", etc.

---

## 8. Commercial notes

- **Thumbnail appeal:** The front cover uses a huge rainbow "ANIMAL" word and five big-faced characters on a sky-blue and green background, so it stays readable at Amazon's small thumbnail size. Check `output/animals/front_cover.png` scaled down.
- **Parent appeal:** The age badge, the "50 Cute and Easy Animals" ribbon, single-sided pages and the certificate page are the purchase triggers parents look for.
- **Educational value:** Animal names on every page support early reading, and the welcome page gives grown-ups conversation prompts.
- **Series potential:** Reuse `src/lib.py` and the build pipeline for follow-ups such as *My First Big Dinosaur Colouring Book* or *My First Big Vehicles Colouring Book*.

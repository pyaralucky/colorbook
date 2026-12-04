# My First Big Christmas Colouring Book — KDP Publishing Kit

Book 5 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Christmas Colouring Book** |
| Subtitle | **50 Cute and Easy Christmas Pictures to Colour** |
| Series | My First Big Colouring Books, #5 (Animals #1, Dinosaurs #2, Vehicles #3, Unicorns #4) |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/christmas/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork is original vector code; no image-generation model was used. All characters are original: traditional Santa and folklore only, with no trademarked characters (no named reindeer or famous snowmen) and no religious scenes |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>Ho ho ho! A big, merry colouring book for little hands!</h2>
<p>Get ready for Christmas with <b>50 cheerful, original pictures</b>: Santa and his reindeer, busy elves, snowmen, cosy winter animals, gingerbread treats, twinkly trees and Christmas morning surprises. Every picture has <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>, with no repeated pictures</li>
<li><b>Five festive sections</b>: Santa and Friends, Winter Animals, Treats and Decorations, Snowy Fun, and Christmas Morning</li>
<li><b>A happy holiday message on every page</b> to read aloud together</li>
<li><b>Cute, friendly characters</b>: smiling Santa, sweet reindeer, penguins in woolly hats and more</li>
<li><b>Single-sided pages</b>: markers won't bleed through, and finished pictures make lovely homemade cards and decorations</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>. It's a perfect screen-free activity for the holidays, advent afternoons, long car trips and classroom parties.</p>
<p>The <b>perfect stocking stuffer</b>, advent gift or Christmas Eve box filler for every little one.</p>
<p><b>Scroll up and click "Add to Cart" for a merry, colourful Christmas!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `christmas coloring book for kids ages 4-8`
2. `christmas coloring books for toddlers 2-4`
3. `santa reindeer snowman easy coloring pages`
4. `stocking stuffers for kids christmas gifts`
5. `big simple bold line holiday activity book`
6. `christmas colouring book preschool kindergarten`
7. `advent christmas eve box gift for boys girls`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Holidays & Celebrations › Christmas**
3. **Children's Books › Activities, Crafts & Games › Activity Books**

## Timing tip

Christmas books sell from **October to December**. KDP review takes up to 72 hours and printing and shipping take several more days, so publish **by mid-September** in future years. If you publish this year in December, expect most sales next season. Keep the listing live all year; it will start selling again each autumn.

---

## 5. Print specifications

Same as Books 1–4:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/christmas/interior.pdf` |
| Cover file | `output/christmas/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
| Cover finish | Glossy (makes the rainbow title pop) or Matte |
| Barcode | 2 x 1.2 in white area, lower right of back cover, left clear |

---

## 6. Pricing and royalty

Printing cost on Amazon.com: $1.00 + 108 × $0.017 = **≈ $2.84 per copy**.
Royalty is 60 % of list price minus printing cost at $9.99 and above, and 50 % below $9.99.

| US list price | Royalty per copy |
|---|---|
| $8.99 | $1.66 |
| **$9.99 (recommended)** | **$3.16** |
| $10.99 | $3.76 |

Amazon.in: enter your INR price (e.g. ₹499) on KDP's pricing page to see the exact printing cost and royalty.

---

## 7. Publishing checklist

- [ ] Set `AUTHOR` in `src/books/christmas/profile.py`, then from `src/` run:
  `BOOK=christmas python build.py && BOOK=christmas python qc.py`
- [ ] Check `output/christmas/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #5, description, keywords, categories, ages 3–8, AI disclosure "No"
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear, spine 0.2432 in
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy
- [ ] After publishing: link all five books as a series and add all five to Author Central

---

## 8. Series strategy

- **Cross-selling:** list both books in the same series so Amazon shows "Book 1 / Book 2" on each page.
- **Matching look:** the same cover layout (rainbow title word, ribbon, age badge, character cluster) makes the series instantly recognisable in search.
- **Next titles:** using the same pipeline (`src/books/<name>/`): *Easter*, *Ocean Animals*, *Space*, *Bugs & Butterflies*.

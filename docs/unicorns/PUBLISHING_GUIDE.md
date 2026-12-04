# My First Big Unicorn Colouring Book — KDP Publishing Kit

Book 4 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Unicorn Colouring Book** |
| Subtitle | **50 Cute and Easy Unicorns and Magical Friends to Colour** |
| Series | My First Big Colouring Books, #4 (Animals #1, Dinosaurs #2, Vehicles #3) |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/unicorns/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork is original vector code; no image-generation model was used. All characters are original; none is based on any film or TV character |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>A magical colouring adventure for little dreamers!</h2>
<p>Step into a world of <b>unicorns, fairies, princesses, mermaids, baby dragons and magical friends</b>. There are 50 sweet, original pictures, each drawn with <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>, with no repeated pictures</li>
<li><b>Five magical sections</b>: Unicorns, Unicorn Fun, Fairies and Princesses, Mermaids, and Magical Friends (pegasus, caticorn, narwhal, little dragons and more)</li>
<li><b>A kind, positive message on every page</b>, like "You are one of a kind!" and "Friends make everything better!", to build confidence and kindness</li>
<li><b>Cute, gentle characters</b>: nothing scary, just smiles</li>
<li><b>Single-sided pages</b>: markers won't bleed onto the next picture, and finished art can be cut out and displayed</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>, and the happy messages make every page a little confidence boost. It's a perfect screen-free activity for home, travel and classrooms.</p>
<p>A wonderful <b>gift for birthdays, holidays, Easter baskets and stocking stuffers</b> for every little unicorn lover.</p>
<p><b>Scroll up and click "Add to Cart" to start the magic!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `unicorn coloring book for kids ages 4-8`
2. `unicorn coloring books for girls ages 2-4`
3. `mermaid fairy princess easy coloring pages`
4. `cute magical creatures big simple bold line`
5. `toddler preschool coloring with affirmations`
6. `colouring book for kids unicorns rainbows`
7. `unicorn gifts for girls easter basket stocking`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Fairy Tales, Folk Tales & Myths** (or *Animals › Unicorns* if offered)
3. **Children's Books › Activities, Crafts & Games › Activity Books**

---

## 5. Print specifications

Same as Books 1–3:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/unicorns/interior.pdf` |
| Cover file | `output/unicorns/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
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

- [ ] Set `AUTHOR` in `src/books/unicorns/profile.py`, then from `src/` run:
  `BOOK=unicorns python build.py && BOOK=unicorns python qc.py`
- [ ] Check `output/unicorns/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #4, description, keywords, categories, ages 3–8, AI disclosure "No"
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear, spine 0.2432 in
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy
- [ ] After publishing: link all four books as a series and add all four to Author Central

---

## 8. Series strategy

- **Cross-selling:** list both books in the same series so Amazon shows "Book 1 / Book 2" on each page.
- **Matching look:** the same cover layout (rainbow title word, ribbon, age badge, character cluster) makes the series instantly recognisable in search.
- **Next titles:** using the same pipeline (`src/books/<name>/`): *Ocean Animals*, *Unicorns & Fairy Tales*, *Bugs & Butterflies*.

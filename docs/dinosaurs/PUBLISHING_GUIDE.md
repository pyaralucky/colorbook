# My First Big Dinosaur Colouring Book — KDP Publishing Kit

Book 2 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Dinosaur Colouring Book** |
| Subtitle | **50 Cute and Easy Dinosaurs to Colour** |
| Series | My First Big Colouring Books, #2 (link it to the animal book as #1) |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/dinosaurs/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork is original vector code; no image-generation model was used |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>Stomp, stomp, ROAR! A giant colouring adventure for little dino fans!</h2>
<p>Travel back in time and meet <b>50 friendly dinosaurs and prehistoric animals</b>. There's a happy T. rex, a flower-loving Triceratops, flying Pteranodons, sea reptiles, adorable baby dinos hatching from their eggs, and even woolly mammoths from the Ice Age! Every picture is drawn with <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>: 50 different species, with no repeats</li>
<li><b>Five fun sections</b>: Plant-Eaters, Meat-Eaters, Flying & Swimming Reptiles, Baby Dinosaurs and Prehistoric Friends</li>
<li><b>A dinosaur name AND a fun fact on every page</b> to build early reading and a love of science</li>
<li><b>Cute, friendly dinosaurs</b>: no scary teeth or frightening scenes</li>
<li><b>Single-sided pages</b>: markers won't bleed onto the next picture, and finished art can be cut out and displayed</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>, and kids learn real dinosaur names and facts as they go. It's a perfect screen-free activity for home, travel and classrooms.</p>
<p>A great <b>gift for birthdays, holidays, Easter baskets and stocking stuffers</b> for every little dinosaur lover.</p>
<p><b>Scroll up and click "Add to Cart" to start the roaring fun!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `dinosaur coloring book for kids ages 4-8`
2. `dinosaur coloring books for toddlers ages 2-4`
3. `easy dino coloring pages preschool kindergarten`
4. `cute dinosaurs big simple bold line coloring`
5. `t rex triceratops activity book with fun facts`
6. `colouring books for kids boys girls dinosaurs`
7. `dinosaur gift for kids easter basket stocker`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Animals › Dinosaurs** (or *Science, Nature & How It Works › Dinosaurs*)
3. **Children's Books › Activities, Crafts & Games › Activity Books**

---

## 5. Print specifications

Same as Book 1:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/dinosaurs/interior.pdf` |
| Cover file | `output/dinosaurs/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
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

- [ ] Set `AUTHOR` in `src/books/dinosaurs/profile.py`, then from `src/` run:
  `BOOK=dinosaurs python build.py && BOOK=dinosaurs python qc.py`
- [ ] Check `output/dinosaurs/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #2, description, keywords, categories, ages 3–8, AI disclosure "No"
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear, spine 0.2432 in
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy
- [ ] After publishing: link both books as a series and add both to Author Central

---

## 8. Series strategy

- **Cross-selling:** list both books in the same series so Amazon shows "Book 1 / Book 2" on each page.
- **Matching look:** the same cover layout (rainbow title word, ribbon, age badge, character cluster) makes the series instantly recognisable in search.
- **Next titles:** using the same pipeline (`src/books/<name>/`): *Vehicles*, *Ocean Animals*, *Unicorns & Fairy Tales*, *Bugs & Butterflies*.

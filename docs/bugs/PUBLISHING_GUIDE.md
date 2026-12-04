# My First Big Bug Colouring Book — KDP Publishing Kit

Book 7 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Bug Colouring Book** |
| Subtitle | **50 Cute and Easy Bugs and Butterflies to Colour** |
| Series | My First Big Colouring Books, #7 |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/bugs/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork is original vector code (hand-drawn style, like Books 1–5); no image-generation model was used |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>Buzz, flutter, wiggle! A giant colouring adventure in the world of bugs!</h2>
<p>Meet <b>50 friendly bugs and butterflies</b>: a smiling ladybird, a busy bee, a wiggly caterpillar, a slow little snail, shimmering dragonflies, glowing fireflies, a waving praying mantis and lots more. Every picture has <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>, with no repeats</li>
<li><b>Five fun sections</b>: Butterflies and Moths, Garden Bugs, Buzzing and Flying Bugs, Bugs Around the World, and Bug Friends Fun</li>
<li><b>A bug name and a fun fact on every page</b> to build early reading and a love of nature</li>
<li><b>Cute, friendly bugs</b>: nothing creepy, even the spiders are smiling!</li>
<li><b>Single-sided pages</b>: markers won't bleed onto the next picture, and finished art can be cut out and displayed</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>, and kids learn real bug facts as they go. Take the book outside and go on a bug hunt together! It's a perfect screen-free activity for home, travel and classrooms.</p>
<p>A great <b>gift for birthdays, Easter baskets, spring and summer holidays</b> for every little nature explorer.</p>
<p><b>Scroll up and click "Add to Cart" to start the buzzing fun!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `bug coloring book for kids ages 4-8`
2. `insect coloring books for toddlers ages 2-4`
3. `easy butterfly coloring pages preschool kindergarten`
4. `cute ladybug bee caterpillar big simple bold line`
5. `bugs and insects activity book with fun facts`
6. `colouring books for kids boys girls nature`
7. `spring easter basket gift for kids bug lover`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Animals › Insects, Spiders, etc.**
3. **Children's Books › Activities, Crafts & Games › Activity Books**

---

## 5. Print specifications

Same as the other books in the series:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/bugs/interior.pdf` |
| Cover file | `output/bugs/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
| Cover finish | Glossy |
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

- [ ] Set `AUTHOR` in `src/books/bugs/profile.py`, then from `src/` run:
  `BOOK=bugs python build.py && BOOK=bugs python qc.py`
- [ ] Check `output/bugs/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #7, description, keywords, categories, ages 3–8, AI disclosure "No"
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy
- [ ] After publishing: add the book to the series and to Author Central

---

## 8. Timing tip

Bug and butterfly books sell best in **spring and summer** (Easter baskets, school-holiday activities). Publishing in January–February gives the listing time to collect reviews before the March–June peak.

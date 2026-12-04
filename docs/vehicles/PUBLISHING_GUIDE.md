# My First Big Vehicle Colouring Book — KDP Publishing Kit

Book 3 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Vehicle Colouring Book** |
| Subtitle | **50 Cute and Easy Vehicles to Colour** |
| Series | My First Big Colouring Books, #3 (Animals #1, Dinosaurs #2) |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/vehicles/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **No.** All artwork is original vector code; no image-generation model was used. Vehicles have no faces and carry no brand names or logos |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>Beep beep! Vroom! A giant colouring adventure for little vehicle fans!</h2>
<p>Hop aboard and meet <b>50 amazing vehicles</b>: cars, buses, diggers, dump trucks, fire engines, planes, rockets, boats and trains, each driven by a <b>cute animal friend</b>. Every picture is drawn with <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 original, one-of-a-kind illustrations</b>: 50 different vehicles, with no repeats</li>
<li><b>Five fun sections</b>: On the Road, Construction and Farm, Helpers and Big Trucks, Sky and Space, Boats and Trains</li>
<li><b>A vehicle name AND a fun fact on every page</b> to build early reading and curiosity</li>
<li><b>Friendly animal drivers</b>: pandas, bunnies, lions, bears and more behind the wheel</li>
<li><b>Single-sided pages</b>: markers won't bleed onto the next picture, and finished art can be cut out and displayed</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>, and kids learn the names of real vehicles as they go. It's a perfect screen-free activity for home, travel and classrooms.</p>
<p>A great <b>gift for birthdays, holidays, Easter baskets and stocking stuffers</b> for every little truck, train and plane lover.</p>
<p><b>Scroll up and click "Add to Cart" to start your engines!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `vehicle coloring book for kids ages 4-8`
2. `trucks coloring book for toddlers ages 2-4`
3. `cars trains planes boats easy coloring pages`
4. `construction digger fire truck activity book`
5. `big simple bold line coloring preschool`
6. `transportation coloring book for boys girls`
7. `gift for kids who love cars trucks diggers`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Cars, Trains & Things That Go** (pick the Cars & Trucks or Trains subcategory if offered)
3. **Children's Books › Activities, Crafts & Games › Activity Books**

---

## 5. Print specifications

Same as Books 1 and 2:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/vehicles/interior.pdf` |
| Cover file | `output/vehicles/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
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

- [ ] Set `AUTHOR` in `src/books/vehicles/profile.py`, then from `src/` run:
  `BOOK=vehicles python build.py && BOOK=vehicles python qc.py`
- [ ] Check `output/vehicles/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #3, description, keywords, categories, ages 3–8, AI disclosure "No"
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear, spine 0.2432 in
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy
- [ ] After publishing: link all three books as a series and add all three to Author Central

---

## 8. Series strategy

- **Cross-selling:** list both books in the same series so Amazon shows "Book 1 / Book 2" on each page.
- **Matching look:** the same cover layout (rainbow title word, ribbon, age badge, character cluster) makes the series instantly recognisable in search.
- **Next titles:** using the same pipeline (`src/books/<name>/`): *Ocean Animals*, *Unicorns & Fairy Tales*, *Bugs & Butterflies*.

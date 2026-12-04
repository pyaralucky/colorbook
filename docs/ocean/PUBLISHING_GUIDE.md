# My First Big Ocean Colouring Book — KDP Publishing Kit

Book 6 in the **My First Big Colouring Books** series. Everything needed to list and publish the paperback on Amazon KDP (Amazon.com and Amazon.in).

> **Important: this book uses AI-generated artwork.** The illustrations were generated with Higgsfield (GPT Image 2.6), checked page by page, and traced into clean vector line art. KDP requires you to disclose this. See section 1 and section 9.

---

## 1. Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | **My First Big Ocean Colouring Book** |
| Subtitle | **50 Cute and Easy Sea Animals to Colour** |
| Series | My First Big Colouring Books, #6 |
| Edition | 1 |
| Author / contributor | Your name or imprint. Set `AUTHOR` in `src/books/ocean/profile.py` and rebuild |
| Reading age | **3 – 8 years** |
| Grade range | **Preschool – Grade 3** |
| AI-generated content | **Yes.** Answer KDP's question like this. **Images:** "AI-generated", tool: Higgsfield (GPT Image 2.6), with "some editing" (traced to vector, pages selected and laid out by hand). **Text:** "None" (titles, fun facts and front matter were written, not generated as images). The cover characters are AI-generated colourings of the same characters; the cover lettering and layout are not. |
| Low-content book | **No.** Use a free KDP ISBN |

---

## 2. Book description (paste into KDP)

```html
<h2>Splish, splash! Dive into a giant colouring adventure under the sea!</h2>
<p>Meet <b>50 friendly ocean animals</b>: a smiling clownfish, a happy whale, a waving octopus, sea turtles, dolphins, crabs, penguins, polar bears and lots more. There are even submarines, shipwrecks and sunny beach days! Every picture has <b>thick, bold outlines and big, easy spaces</b>, perfect for toddlers, preschoolers and early learners.</p>
<h3>Inside this book:</h3>
<ul>
<li><b>50 different pictures</b>, with no repeats</li>
<li><b>Five fun sections</b>: Coral Reef Fish, Big Sea Animals, Seashore and Rock Pools, Polar and Deep Sea, and Under the Sea Fun</li>
<li><b>An animal name and an ocean fun fact on every page</b> to build early reading and curiosity about nature</li>
<li><b>Cute, friendly sea creatures</b>: even the sharks are smiling!</li>
<li><b>Single-sided pages</b>: markers won't bleed onto the next picture, and finished art can be cut out and displayed</li>
<li><b>Bonus pages</b>: "This Book Belongs To", a colour-test page and a "Great Job!" certificate</li>
<li><b>Large 8.5 x 11 inch pages</b> with a bright, glossy cover</li>
</ul>
<p>Colouring builds <b>fine motor skills, focus and creativity</b>, and kids learn real facts about the ocean as they go. It's a perfect screen-free activity for home, holidays, travel and classrooms.</p>
<p>A great <b>gift for birthdays, beach holidays, Easter baskets and stocking stuffers</b>.</p>
<p><b>Scroll up and click "Add to Cart" to dive in!</b></p>
```

---

## 3. Keywords (7 boxes)

1. `ocean coloring book for kids ages 4-8`
2. `sea animals coloring book for toddlers ages 2-4`
3. `under the sea coloring pages preschool kindergarten`
4. `cute fish whale shark turtle octopus big simple bold`
5. `marine animals activity book with fun facts`
6. `colouring books for kids boys girls ocean`
7. `beach vacation gift for kids easter basket`

---

## 4. Categories (up to 3)

1. **Children's Books › Activities, Crafts & Games › Coloring Books**
2. **Children's Books › Animals › Marine Life**
3. **Children's Books › Activities, Crafts & Games › Activity Books**

---

## 5. Print specifications

Same as the other books in the series:

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 8.5 x 11 in, **no bleed** |
| Page count | **108 pages** |
| Interior file | `output/ocean/interior.pdf` |
| Cover file | `output/ocean/cover.pdf` (**17.4932 x 11.25 in**, spine 0.2432 in, 0.125 in bleed) |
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

- [ ] Set `AUTHOR` in `src/books/ocean/profile.py`, then from `src/` run:
  `BOOK=ocean python build.py && BOOK=ocean python qc.py`
- [ ] Check `output/ocean/QC_REPORT.md`: all PASS
- [ ] KDP details: title, subtitle, series #6, description, keywords, categories, ages 3–8
- [ ] **AI disclosure: "Yes" for images** (see section 1)
- [ ] KDP content: free ISBN; B&W, white paper, 8.5 x 11, no bleed; upload `interior.pdf` and `cover.pdf`
- [ ] Launch Previewer: blank backs, no margin warnings, barcode area clear
- [ ] Price $9.99 (Amazon.com), set Amazon.in price and check its royalty
- [ ] Order a proof copy and check the line thickness on paper
- [ ] After publishing: add the book to the series and to Author Central

---

## 8. How the art was made

1. Each page brief in `src/books/ocean/pages.py` was sent to **Higgsfield (GPT Image 2.6)** with the same house style: thick bold outlines, big open spaces, no shading, no text.
2. Every image was reviewed; all 50 were usable.
3. The images are stored as 1-bit black/white PNGs in `src/books/ocean/art/`.
4. At build time `src/linetrace.py` traces them into **pure black vector paths**, so the interior has no grey, no rasters and crisp lines at any print size.
5. The six cover characters were coloured by Higgsfield from the same line art, so the cover matches the inside.

---

## 9. Notes on AI artwork

- **Disclosure is required.** KDP asks about AI-generated content when you publish. Not disclosing can get the book removed.
- **Copyright.** In many countries, including the US, purely AI-generated images may not be protected by copyright. Others could copy the pictures. Your titles, text, selection and layout are still yours.
- **Similarity.** All pages were checked for well-known characters; none were found. Look through the proof copy yourself before publishing.
- **Quality.** AI line art can have small quirks, like an extra line or odd fins. All 50 pages passed review, but check the proof copy.

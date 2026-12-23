# Character sheet: decision log (11 Dec 2026)

Kept separate from DECISIONS.md because a parallel job is editing DECISIONS.md. Florian's decide-first rule applies: each choice below is logged with the alternatives considered, for his later review and correction. No images were changed, and nothing was committed or pushed.

## Files
- `pogled-repo/characters.md`, `pogled-repo/characters.json`, `pogled-repo/CHARACTERS_LOG.md`, copied to `dvz_site/`.
- Pointer appended to `/workspace/personal/pogled_v_odlomek_knowledge_base.md`.
- Face crops used for the audit are in `/workspace/personal/characters_work/`.

## Method
Looked at all 19 images in `img/` plus `img/originals/lk-1-46-56_pre-older-mary_2026-12-11.jpg`, with zoomed face crops. Identified figures from the passage text and the `alt` fields in data.js. Checked the authenticity notes, the knowledge base, image_review.md and picture_review_2026-12-10.md.

## Decisions

### C1. Mary: mid-to-late teens, about 16–17
- **Decision:** Florian's direction. Reference look: the Visitation image (lk-1-39-45) and the Annunciation (lk-1-26-38), which read about 16–18. Clothing: cream veil-mantle, oatmeal tunic, madder-rust sash, as in the Visitation.
- **Alternatives:** (a) The younger, childlike Mary in mt-1-1-17, which image_review already flagged as "very young and European-pale". Rejected by Florian's rule. (b) An adult Mary in her twenties. Rejected: not the requested direction.
- **Blue mantle:** none of the current site images shows Mary in blue, so the sheet says "no blue mantle", in line with guideline 9.

### C2. Elizabeth: older, 45–55, grey-streaked hair
- **Decision:** Florian's rule. Taken from the Magnificat image (`img/originals/lk-1-46-56_pre-older-mary_2026-12-11.jpg`), which matches lk-1-39-45: grey at the temples and forehead, round face with laugh lines, off-white headscarf, cream shoulder shawl, rust mantle.
- **Alternatives:** the younger Elizabeth in lk-1-57-66 (about 30–35, dark hair). Rejected by Florian's rule. That image is marked for regeneration.

### C3. Isaiah: current look kept
- **Decision:** Florian's rule. iz-6-1-8 and iz-7-10-14 show the same man: about 35–40, wavy dark hair to the collar/shoulders, full trimmed beard, beige robe. Both match, so no regeneration.

### C4. Zechariah: elderly, white beard, off-white head wrap
- **Decision:** based on lk-1-5-25 and lk-1-57-66, where he is white-haired with a full white beard. The head wrap is kept from lk-1-5-25 and lk-1-46-56. Plain white priestly tunic in the Temple, earth-toned outer robe at home.
- **Alternatives:** (a) No head covering, as in lk-1-57-66. Rejected: two of the three images show the wrap, and it reads as an older man's dignity. (b) A grey rather than white beard, as it looks slightly in the doorway of lk-1-46-56. Rejected: white in the other two.

### C5. Joseph: about 25–30, curly dark hair, brown sleeveless outer garment
- **Decision:** mt-1-18-25 and mt-1-1-17 already match each other closely, so that look is fixed.
- **Alternatives:** none needed; the depictions are consistent.

### C6. Gabriel: young man, honey-brown wavy hair, white wings
- **Decision:** based on lk-1-26-38 (Annunciation), the clearest and calmest angel, with light-brown wavy chin-length hair, a clean-shaven face and white wings.
- **Alternatives:** (a) The fairer, longer-haired angel of lk-1-5-25, which image_review called "very Western". Rejected for authenticity. (b) The curly-haired, wingless dream angel in mt-1-18-25. Rejected: wings help the viewer recognise the angel.
- **Judgment call:** Mt 1,20 names only "an angel of the Lord", not Gabriel. The sheet treats him as Gabriel-like so all angels look alike. Florian may prefer a different angel there.

### C7. Jesus (adult): about 30, striped cream mantle
- **Decision:** lk-9-57-62 and lk-14-25-33 show the same man, so that look is fixed. Included because he recurs, although the request did not list him.
- **Note:** his hair is to the ears/collar, a little longer than the "shortish" hair in the authenticity notes. Kept because it is his current consistent look; flagged for Florian (?).

### C8. Infants
- **Decision:** infant Jesus (mt-1-1-17) and infant John (lk-1-57-66) get short entries: newborn, fine dark hair, warm olive skin, cream or off-white swaddling. They look alike, which is acceptable for newborns.
- **Not included:** the boy and toddler in iz-11-1-9, because nothing identifies them as Jesus (?).

### C9. Paul and others
- **Decision:** Paul appears clearly only in ef-3-14-21. The readers in ef-1-3-14 and kol-1-9-23 are unnamed, so no fixed sheet yet; Paul is listed under "other figures".

### C10. Regeneration ratings
- **yes:** lk-1-57-66 (young Elizabeth) and mt-1-1-17 (Mary too young and pale).
- **minor:** lk-1-5-25 and mt-1-18-25 (angel differences), iz-7-10-14 (vision mother looks like a pale, older European Madonna).
- **lk-1-46-56:** the parallel older-Mary job is editing it; the current file already looks older than the saved original. Marked "no (re-check)".

---

## 11 Dec 2026, evening: follow-up rules, palette, Christ personas, timer note, Zechariah re-audit

Backups of every file changed in this round are next to it as `<name>.bak-2026-12-11b` (pogled-repo and dvz_site copies, plus the knowledge base). No images were changed or regenerated, and nothing was committed or pushed. index.html, data.js, manifest.json, src/ and img/ were not touched.

### L1. New-character rule (Florian)
- **Rule:** The first time a new named character appears in a passage, the prompt must contain a full visual description: age, hair, face, build and clothing (with colours). Save it to the character sheet, in both md and json, as that character's canonical prompt block. Every later image reuses the same block verbatim or near-verbatim, so viewers can follow the character across pictures, like a film or cartoon character.
- **Checklist step:** before writing any image prompt, check the sheet; if the character exists, paste the block; if not, write the full block and add it to the sheet first.
- **Where:** top of `characters.md`; `characters.json` keys `new_character_rule` and `checklist_before_prompt`; new section "Image-prompt workflow" at the end of the knowledge base; short note at the end of `image_review.md` (it has the "Shared prompt rules" line). DECISIONS.md has no prompt or workflow section, so it was left alone.

### L2. Clothing palette note (Florian)
- **Note:** In 1st-century Judea clothing was not only white. Ordinary people wore dyed wool and linen in browns, blues, reds and greys, plus undyed natural tones. White linen was typical for the wealthy, priests and ritual purity. Future prompts use realistic period colours unless a character's sheet says otherwise (Zechariah's white priestly vestments in the Temple). Natural undyed tones are fine, and loved looks stay.
- **Where:** `characters.md` (under the shared base, with a palette review), `characters.json` (key `palette_note`, and a `palette` field on every character), knowledge base workflow section, `image_review.md` note.

**Sheet entries changed:**

| Entry | Before | After |
|---|---|---|
| Joseph, clothing | Cream long-sleeved tunic; sleeveless earth-brown / tan wool outer garment; brown sash | Muted blue-grey wool long-sleeved tunic; sleeveless earth-brown / tan wool outer garment; brown sash |
| Joseph, prompt block | "...wearing a cream long-sleeved tunic under a sleeveless earth-brown tan wool outer garment..." | "...wearing a muted blue-grey wool long-sleeved tunic under a sleeveless earth-brown tan wool outer garment..." |
| Zechariah, at home | cream tunic under a light brown / oatmeal outer robe | undyed cream or oatmeal tunic under a brown or muted blue-grey wool mantle (see L5 for the full tightened entry) |
| Ordinary neighbours and crowds (note under "Other recurring figures") | no palette guidance | mix of dyed period colours: brown, muted blue or blue-grey, madder red or russet, grey, with undyed cream and oatmeal; not everyone in white or cream |
| Shared base | "undyed cream, oatmeal, beige or light brown, with madder-red or muted indigo only as bands or stripes" | "period colours: dyed browns, blues, reds and greys plus undyed cream, oatmeal, beige, light brown; white linen for priests, the wealthy and ritual purity" |

**Reviewed and kept:**
- **Mary:** oatmeal tunic, rust sash, cream veil. Loved look; natural undyed tones are fine.
- **Elizabeth:** rust mantle with cream shawl and dress. Already has a dyed colour.
- **Isaiah:** undyed beige robe. Florian wants his current look kept.
- **Adult Christ:** undyed cream with brown stripes. Kept as the basis for `christ_adult`.
- **Infant Christ and infant John:** cream or off-white swaddling. Kept.
- **Gabriel:** luminous off-white robe. An angel, not ordinary clothing.
- **Zechariah in the Temple:** white linen priestly vestments. The allowed exception.

**Alternatives considered:**
- Joseph in a brown tunic instead of blue-grey. Rejected: the brown outer garment already gives brown, and blue-grey adds the dyed contrast Florian's example names ("brown and blue-grey wool").
- Giving Isaiah dyed colours. Rejected: Florian asked to keep his current look.
- Making adult Christ's tunic brown. Rejected: the steering says to keep the current adult look as the basis.
- Recolouring existing images to the new palette. Not done: no images were to be changed. The audit notes Joseph's cream tunic in mt-1-1-17 and mt-1-18-25 as a palette difference for future prompts only.

### L3. Christ personas (Florian)
- **Change:** "Jesus (adult)" (`jesus_adult`) and "Infant Jesus" (`infant_jesus`) became three personas: `christ_infant`, `christ_child`, `christ_adult`. The old ids are recorded in `characters.json` under `christ_personas.legacy_ids`.
- **Rule:** every future prompt reuses, word for word, the persona block matching his age in that passage; the personas must never be mixed.
- **Basis:** `christ_infant` keeps the infant look (newborn, fine dark hair, warm olive skin, cream swaddling). `christ_adult` keeps the adult look (about 30, wavy dark hair, trimmed beard, cream tunic and striped cream mantle).
- **New `christ_child`:** about 2–5, short soft slightly curly dark brown hair, round soft face with full cheeks, warm olive skin, small sturdy build; knee-length muted madder-brown wool tunic with a narrow undyed cord belt. Marked "defined, not yet used".
- **Audit:** lk-9-57-62 and lk-14-25-33 now list `christ_adult`; mt-1-1-17 lists `christ_infant`.
- **Alternatives considered:** a toddler in an undyed cream tunic, like the baby. Rejected: the palette rule favours a dyed period colour for an ordinary child, and the brown tunic sets him apart from the cream swaddling. A toddler about 6–8. Rejected: Florian said about 2–5.

### L4. Timer placement (Florian)
- **Note added** to the knowledge base workflow section: keep choosing the timer position per image from that image's `quiet` zones in `manifest.json`, and never fix it to one shared spot. Documentation only; no code changed.

### L5. Zechariah tightened and strictly re-audited (Florian)
- **Before:** "elderly Jewish priest of about 65–75: kind, lined face with deep smile lines, full fairly long white beard and white moustache, white wavy hair of medium length ... off-white linen head wrap; in the Temple a plain white linen priestly tunic with a brown sash, at home a cream tunic under a light brown oatmeal outer robe."
- **After:** "older Jewish priest of about 70: long narrow face with a high forehead, lined brow and deep smile lines, straight prominent nose and kind eyes, long full white beard reaching the upper chest and a white moustache, white wavy hair of medium length to the collar showing under his head wrap, warm olive lined skin, slim slightly stooped build of average height; always wearing an off-white linen head wrap; in the Temple wearing plain white linen priestly vestments with a brown sash, at home wearing an undyed cream or oatmeal tunic under a brown or muted blue-grey wool mantle."
- **Reference look chosen:** lk-1-5-25 (Temple), the oldest-looking and most clearly drawn of the three, with the long white beard and head wrap.
- **Strict re-audit** (side-by-side: `/workspace/personal/characters_work/zechariah_compare.jpg`):
  - lk-1-5-25: **ok**.
  - lk-1-46-56 (older-Mary version, and the saved pre-older-mary original, same Zechariah): **redo**. Looks about 60–65, shorter rounded white-grey beard, rounder face with fuller cheeks.
  - lk-1-57-66: **redo**. No head wrap, shorter rounded grey-white beard, broader face, fuller wavy grey hair.
  - No other image shows Zechariah; the doorway in lk-1-39-45 is dark and empty.
- **Correction:** the first audit said Zechariah matched in all three images. That was too lenient: it checked beard colour and head wrap only loosely and did not compare beard length or face shape side by side.
- **Alternatives considered:** using the lk-1-57-66 look (bareheaded, shorter beard) as the reference. Rejected: two of the three images show the head wrap, and Florian asked to keep it. Using the Magnificat doorway look. Rejected: he is smaller and dimmer there, and looks younger.


---

## 11 Dec 2026, 18:18 onwards: sheet updates (Mary's age, Zechariah's beard and head covering) and sample portraits

Backups made before the changes, in `/workspace/personal/backups/`: `characters.md.bak-2026-12-11c`, `characters.json.bak-2026-12-11c`, `CHARACTERS_LOG.md.bak-2026-12-11c`, and the dvz_site copies as `dvz_site_*.bak-2026-12-11c`. Nothing was committed or pushed. index.html, data.js, manifest.json, src/ and img/ were not touched.

### P1. Mary: late teens, about 17–18 (Florian)
- **Before:** "Mid-to-late teens, about 16–17"; prompt block "Mary, a young Jewish woman of mid-to-late teens (about 16-17), not a child: ..."
- **After:** "Late teens, about 17–18, \"a bit older than 15–16\""; prompt block "Mary, a young Jewish woman in her late teens (about 17-18), a bit older than 15-16, not a child: ..."
- **Reason (Florian):** so adult women feel comfortable relating to her.
- **Note added:** provisional; Florian may consult his spiritual director, p. Janez, about Mary's age before it is final. Also in json as `age_status`.
- The audit line for mt-1-1-17 now says Mary must look about 17–18.

### P2. Zechariah: one beard length and one canonical head covering (Florian)
- **Beard:** fixed to one length, the long full white beard reaching the upper chest (already in the block; now marked as the one fixed length in md and json).
- **Head covering, before:** "off-white linen head wrap".
- **Head covering, after (from lk-1-5-25, zoomed):** an off-white / cream linen cloth wrapped closely around the head like a low, rounded turban-cap: smooth on top with a few soft folds, a rolled lower edge across the forehead and above the ears, covering the crown and the back of the head; white wavy hair shows below it at the sides and back down to the collar. Not a tall priestly mitre, not a hood. Worn the same way in the Temple and at home.
- **Prompt block, before:** "...always wearing an off-white linen head wrap; ..."
- **Prompt block, after:** "...always wearing the same off-white cream linen head covering as in the Temple image: a cloth wrapped closely around the head like a low rounded turban-cap, smooth on top with soft folds and a rolled edge across the forehead and above the ears, with white wavy hair showing below it at the sides and back; ..."
- **Alternatives considered:** describing it as a plain white linen cap. Rejected: the zoom shows wrapped cloth with folds and a rolled edge, more a low turban than a sewn cap. The Magnificat doorway covering (lk-1-46-56) is a similar wrap with more visible bands; the Temple one was chosen because Florian named lk-1-5-25.

### P3. Sample portraits
Generated with the image generation tool, 3:4, with site images from img/ as references (read only). Each prompt contains the character's canonical prompt block word for word, as it stood after P1 and P2. Saved in `characters/portraits/`, mirrored to `dvz_site/characters/portraits/`. Earlier versions are kept in `/workspace/personal/characters_work/portraits/`.

**Portrait clothing choices:** Zechariah wears his at-home clothing (brown mantle over a cream tunic) so the dyed period colours show; the Temple variant is white. Everyone else has one fixed outfit on the sheet.

#### mary
- **File:** `characters/portraits/mary.jpg`
- **References:** img/lk-1-39-45.jpg, img/lk-1-46-56.jpg
- **Review:** Kept, first try. Late teens, cream veil, oatmeal tunic, rust sash, sandals. Alone, plain background.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Mary, a young Jewish woman in her late teens (about 17-18), a bit older than 15-16, not a child: oval, soft youthful face with dark arched eyebrows, large dark brown eyes and a small straight nose, warm olive skin, long softly wavy dark brown hair loose under her veil and falling over her shoulders, slender build; wearing an undyed cream wool mantle pulled over her head as a veil, a long loose undyed oatmeal tunic with wide sleeves, and a madder-rust red woven sash at the waist; no blue mantle.

Use the reference image only for Mary's face, clothing and the painterly style; do not copy its scene or other figures.
```

#### elizabeth
- **File:** `characters/portraits/elizabeth.jpg`
- **References:** img/originals/lk-1-46-56_pre-older-mary_2026-12-11.jpg, img/lk-1-39-45.jpg
- **Review:** Kept, first try. About 50, grey at the temples and forehead, off-white headscarf, cream shoulder shawl, rust mantle, striped cream dress. Alone.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Elizabeth, a Jewish woman of about 45-55, clearly older than Mary: round, full, warm face with laugh lines around the eyes and mouth, kind dark eyes, warm olive skin slightly weathered, dark hair strongly streaked with grey at the temples and forehead, loosely tied back; full, sturdy, motherly build; wearing an off-white linen headscarf over her hair, a cream shawl draped loosely over her shoulders, a rust-brown terracotta wool mantle, and a cream dress with fine vertical stripes tied with a rust sash.

Use the reference image only for Elizabeth's face, hair, clothing and the painterly style; do not copy its scene or other figures.
```

#### zechariah
- **File:** `characters/portraits/zechariah.jpg`
- **References:** img/lk-1-5-25.jpg
- **Review:** First try was a three-quarter view (kept as zechariah_v1_threequarter.jpg). Redone as full body for consistency with the others: long white beard to the upper chest, low wrapped turban-cap, brown mantle over cream tunic. Alone.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Zechariah, an older Jewish priest of about 70: long narrow face with a high forehead, lined brow and deep smile lines, straight prominent nose and kind eyes, long full white beard reaching the upper chest and a white moustache, white wavy hair of medium length to the collar showing under his head wrap, warm olive lined skin, slim slightly stooped build of average height; always wearing the same off-white cream linen head covering as in the Temple image: a cloth wrapped closely around the head like a low rounded turban-cap, smooth on top with soft folds and a rolled edge across the forehead and above the ears, with white wavy hair showing below it at the sides and back; in the Temple wearing plain white linen priestly vestments with a brown sash, at home wearing an undyed cream or oatmeal tunic under a brown or muted blue-grey wool mantle.

For this portrait he wears his at-home clothing: an undyed cream or oatmeal tunic under a brown wool mantle. The beard must be long and full, reaching the upper chest.

Use the reference image only for Zechariah's face, beard, head covering and the painterly style; do not copy its scene or other figures.
```

#### joseph
- **File:** `characters/portraits/joseph.jpg`
- **References:** img/mt-1-18-25.jpg, img/mt-1-1-17.jpg
- **Review:** Kept, first try. Curly dark hair, short beard, muted blue-grey tunic, brown sleeveless outer garment, barefoot. The outer garment hangs long like a shawl rather than a short vest; acceptable.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Joseph, a Jewish carpenter of about 25-30: oval face with a neat short dark beard and moustache, straight nose and gentle dark eyes, warm olive-brown skin, dark brown curly hair, short to medium and full on top, lean strong build of average height; wearing a muted blue-grey wool long-sleeved tunic under a sleeveless earth-brown tan wool outer garment, with a brown sash; barefoot at home.

Use the reference image only for Joseph's face, hair, beard and the painterly style; the tunic colour follows the description above (muted blue-grey), not the reference.
```

#### isaiah
- **File:** `characters/portraits/isaiah.jpg`
- **References:** img/iz-7-10-14.jpg, img/iz-6-1-8.jpg
- **Review:** Redone once: the first try (kept as isaiah_v1.jpg) added a second outer mantle over the robe. The redo still shows a light shoulder drape over the single beige robe, so it is not fully clean; flagged for Florian.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Isaiah the prophet, a Jewish man of about 35-40: longish face with a straight prominent nose, full but trimmed dark beard and moustache, earnest dark eyes, olive-brown skin, thick wavy dark brown hair of medium length reaching the collar and shoulders, no grey, lean build; wearing a loose undyed beige light-oatmeal wool robe with wide sleeves and a V-neck, tied with a brown sash; bareheaded.

Use the reference image only for Isaiah's face, hair, beard, clothing and the painterly style; do not copy its scene or other figures.
```

#### gabriel
- **File:** `characters/portraits/gabriel.jpg`
- **References:** img/lk-1-26-38.jpg
- **Review:** Kept, first try. Young clean-shaven man, honey-brown wavy hair, cream robe, white wings. Alone.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): The angel Gabriel, appearing as a gentle young man of about 20-25: youthful clean-shaven face with a calm kind expression, light warm olive skin softly lit, light brown honey-brown softly wavy hair to the chin and collar, no beard, tall slender build; wearing a long flowing off-white cream robe with wide sleeves and a pale sash, with large soft white feathered wings.

Use the reference image only for Gabriel's face, hair, robe, wings and the painterly style; do not copy its scene or other figures.
```

#### christ_infant
- **File:** `characters/portraits/christ_infant.jpg`
- **References:** img/mt-1-1-17.jpg
- **Review:** Kept, first try. Newborn lying swaddled in cream linen on a cloth, no other person or arms visible.
- **Prompt:**
```
Standalone character portrait painting of ONE single baby only, lying swaddled on a simple folded undyed cloth, seen from a gentle three-quarter angle, full body visible, on a plain neutral warm parchment background with no scenery, no other people, no visible arms or hands, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light.

Character (canonical description, verbatim): Christ as a newborn (persona christ_infant): a tiny newborn baby with fine dark hair and warm olive skin, a tiny newborn face, wrapped snugly in an undyed cream linen swaddling cloth.

Use the reference image only for the newborn's look and the painterly style; do not copy its scene or other figures.
```

#### christ_child
- **File:** `characters/portraits/christ_child.jpg`
- **References:** img/iz-11-1-9.jpg (style only)
- **Review:** Kept, first try. About 3-4, curly dark hair, madder-brown knee-length tunic, cord belt, barefoot. Alone.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Christ as a toddler or young child (persona christ_child), about 2-5 years old: round, soft child face with full cheeks, large dark brown eyes and a small nose, warm olive skin, short soft slightly curly dark brown hair, small sturdy toddler build; wearing a simple knee-length tunic of muted madder-brown russet wool with short sleeves and a narrow undyed cord belt, barefoot or in small leather sandals.

The child should look about 3-4 years old. Use the reference image only for the painterly style.
```

#### christ_adult
- **File:** `characters/portraits/christ_adult.jpg`
- **References:** img/lk-9-57-62.jpg, img/lk-14-25-33.jpg
- **Review:** Redone once: in the first try (kept as christ_adult_v1.jpg) the mantle was tan rather than cream. The redo has a lighter mantle with stripes near the hem, but the stripes are faint and run across the end rather than clearly vertical; flagged for Florian.
- **Prompt:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face.

Character (canonical description, verbatim): Christ as an adult (persona christ_adult), a Jewish man of about 30: oval face with a full but trimmed dark beard and moustache, warm dark eyes, olive-brown skin, dark brown wavy hair, short to medium, reaching the ears and collar, lean build of average height; wearing an undyed cream tunic, a cream mantle with thin vertical brown stripes over his shoulders, a brown sash and leather sandals.

Use the reference image only for his face, hair, beard, clothing and the painterly style; do not copy its scene or other figures.
```

**Redo prompts (final versions):**
- zechariah v2: same prompt as above, but with "FULL-BODY view showing him from the top of his head down to his feet" in place of "full-body view from head to feet".
- isaiah v2: same prompt as above, plus "He wears ONLY that single beige robe: no second outer cloak, no mantle, no shawl over the shoulders."
- christ_adult v2: same prompt as above, plus "The mantle over his shoulders must be cream-coloured, the same undyed cream as the tunic, with clearly visible thin vertical brown stripes."

**Grid:** `characters/portraits/_grid.jpg`, 3×3, name and age caption under each portrait.

---

## 11 Dec 2026, 18:26 onwards: adult Christ, longer hair, and portrait fix

Backups in `/workspace/personal/backups/`: `characters.md.bak-2026-12-11d`, `characters.json.bak-2026-12-11d`, `CHARACTERS_LOG.md.bak-2026-12-11d`, the dvz_site copies `dvz_site_*.bak-2026-12-11d`, `christ_adult_portrait.bak-2026-12-11d.jpg` and `_grid.bak-2026-12-11d.jpg`. Nothing committed or pushed; site files not touched.

### Q1. Hair length (Florian: "gie adoult christ a bit longer hair")
- **Before:** "dark brown, wavy, short to medium, to the ears / collar"; prompt block "...olive-brown skin, dark brown wavy hair, short to medium, reaching the ears and collar, lean build..."
- **First change (18:26):** "wavy dark brown hair reaching just to the shoulders". Superseded before any portrait was made.
- **Final (after Florian's adjustment, 18:27):** "wavy dark brown hair falling just past the shoulders", similar to Jesus in the series "The Chosen". Prompt block: "...olive-brown skin, wavy dark brown hair falling just past the shoulders, lean build..."
- Everything else in the persona is unchanged. md and json updated identically; the prompt blocks match word for word.
- **Audit note:** the existing images lk-9-57-62 and lk-14-25-33 show the earlier collar-length hair. They are not changed; flagged for Florian in case he wants them to match later.

### Q2. Portrait regenerated
- Previous portrait moved to `/workspace/personal/characters_work/portraits/christ_adult_v2.jpg`.
- **Try 1** (`characters_work/portraits/christ_adult_v3_try1.jpg`): hair reached the shoulders but not past them, and the mantle still had horizontal stripes near the hem. Not used.
- **Try 2, kept** as `characters/portraits/christ_adult.jpg`: wavy dark brown hair falling past the shoulders onto the chest; cream mantle with vertical stripes and folds running top to bottom; no glow or halo; same face, pose and clothing otherwise.
- **Prompt, try 1:**
```
Standalone character portrait painting of ONE single character only, full-body view from head to feet, standing calmly, facing the viewer, on a plain neutral warm parchment background with no scenery, no props, no other people, no text. Painterly impressionist watercolour style like the reference image: soft brushwork, warm ochre light, slightly realistic gentle face. No glow, no halo, no light aura around the head.

Character (canonical description, verbatim): Christ as an adult (persona christ_adult), a Jewish man of about 30: oval face with a full but trimmed dark beard and moustache, warm dark eyes, olive-brown skin, wavy dark brown hair falling just past the shoulders, lean build of average height; wearing an undyed cream tunic, a cream mantle with thin vertical brown stripes over his shoulders, a brown sash and leather sandals.

Hair: wavy dark brown, shoulder-length, falling just past the shoulders, similar to Jesus in the series "The Chosen".
Mantle: the mantle over his shoulders is cream-coloured, the same undyed cream as the tunic, with thin brown stripes that run clearly VERTICAL (top to bottom) along the hanging mantle, not horizontal.

Use the previous portrait as reference for the face, pose and style, but change the hair length and the mantle stripes as described.
```
  References: christ_adult_v2.jpg, img/lk-9-57-62.jpg.
- **Prompt, try 2 (kept):**
```
Edit the first reference image (the portrait). Keep the same man, face, pose, tunic, sash, sandals, background and painterly watercolour style. Change only two things:
1. Hair: make his wavy dark brown hair longer, so it falls down past his shoulders onto the upper chest/shoulders, shoulder-length like Jesus in the series "The Chosen".
2. Mantle: the cream mantle draped over both shoulders and hanging down the front must show thin brown stripes running clearly VERTICAL, from the shoulders straight down to the hem, like vertical pinstripes. Remove the horizontal stripes near the hem.
Keep the mantle cream, the same undyed cream as the tunic. No glow, no halo, no light aura. Plain warm parchment background. One person only, no text.

Character (canonical description, verbatim): Christ as an adult (persona christ_adult), a Jewish man of about 30: oval face with a full but trimmed dark beard and moustache, warm dark eyes, olive-brown skin, wavy dark brown hair falling just past the shoulders, lean build of average height; wearing an undyed cream tunic, a cream mantle with thin vertical brown stripes over his shoulders, a brown sash and leather sandals.
```
  Reference: try 1.

### Q3. Grid
- `_grid.jpg` rebuilt with the new adult Christ portrait; mirrored to dvz_site.

## 11 Dec 2026, 18:30 onwards: costume pass (Mary, Joseph, Zechariah, Gabriel) and recognizable-detail rule

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11e`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, `pogled_v_odlomek_knowledge_base.md`, the dvz_site copies `dvz_site_*.bak-2026-12-11e`, and the portraits `portrait_{mary,joseph,zechariah,gabriel,_grid}.bak-2026-12-11e.jpg`. Nothing committed or pushed; site files not touched. Elizabeth left exactly as she is (Florian loves her).

### General rule
- Added at the top of the sheet and in the knowledge base workflow: each main character gets ONE recognizable detail; keep every flourish restrained; secondary male figures vary slightly in tunic length, fabric weight or trim instead of all wearing identical robes.

### Decisions per character (autonomous, for Florian's later review)
- **Mary:** rust/red sash removed. Cream veil and light oatmeal/cream tunic kept.
  - Chosen detail: a narrow woven border, about two fingers wide, along the front edge of her cream veil where it frames her face, in soft muted dusty-blue thread with a small repeating diamond-and-dot pattern.
  - Alternatives considered: a small embroidered star or lily at the veil's edge (too icon-like, could read as a halo symbol); a thin blue cord at the waist (too close to the removed sash); a woven border in muted ochre (too similar to Zechariah's ochre border). The soft-blue border recalls Mary's traditional blue without bringing back the blue mantle, and it sits where the eye looks first, the face.
- **Joseph:** blue-grey tunic and brown outer garment kept.
  - Chosen detail: a plain undyed natural leather cord belt, about two fingers wide, tied simply at the front with the short ends hanging down, over the blue-grey tunic. Simple and workmanlike, fitting a carpenter.
  - Alternatives considered: a woven brown sash (the earlier wording; less distinct from a sash), a leather tool pouch at the belt (a prop, not a costume detail).
- **Zechariah:** beard, turban-cap and colours kept.
  - Chosen detail: slightly finer, softly finished wool and linen; a narrow woven border in muted ochre-brown along the edges of his mantle (at home) or priestly vestments (in the Temple); well-kept, good-quality brown leather sandals. Reads as a nicer, well-kept priestly household together with Elizabeth.
  - Alternatives considered: a decorated belt or clasp (too showy for a priest), white linen throughout (would blur his home and Temple looks).
- **Gabriel:** all white/cream kept.
  - Chosen detail: a thin gold cord belt at the waist plus thin gold trim along the hem and the sleeve cuffs; restrained, not flashy.
  - Alternatives considered: a gold headband or circlet (too regal), gold edging on the wings (too decorative).

### Portraits
- Previous versions moved to `/workspace/personal/characters_work/portraits/{mary,joseph,zechariah,gabriel}_v-pre-costume.jpg`.
- **Mary:** regenerated from the updated block. No sash; cream veil and tunic; soft blue-grey patterned woven border along the veil's front edges. Accepted. Note: the generator also put the same border on the sleeve cuffs and the veil hem; it is muted and the same motif, so kept. Florian may want it limited to the veil's front edge.
- **Joseph, try 1** (`characters_work/portraits/joseph_costume_try1.jpg`): belt came out as a brown cloth sash with fringed ends, not a leather cord. Miss.
- **Joseph, redo (once):** belt still reads as a wrapped brown cloth sash with hanging ends. Kept as the best available (Joseph's one allowed redo used). **Open for Florian:** the belt should be a plain leather cord; needs a further redo or manual fix if he wants it exact.
- **Zechariah:** long white beard, turban-cap, brown mantle with narrow woven ochre border, good leather sandals. Accepted.
- **Gabriel:** white robe, thin gold cord belt, thin gold trim at hem and cuffs; restrained. Accepted.
- `_grid.jpg` rebuilt. New labelled 2×2 grid: `characters/portraits/_costume_update_2x2.jpg`.

## 11 Dec 2026, 18:31 onwards: adult Christ hair, just above the shoulders (with The Chosen references)

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11f`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, the dvz_site copies, `portrait_christ_adult.bak-2026-12-11f.jpg`, `portrait__grid.bak-2026-12-11f.jpg`. Nothing committed or pushed; site files not touched.

### Reference stills (hair and beard only)
Official press stills of The Chosen released on Wikimedia Commons (source press.thechosen.tv, CC BY-SA 4.0). Saved only as hair/beard references; NOT used as image-generation references, and the actor's face is not copied.
- `/workspace/personal/characters_work/refs/chosen_wedding_kids.jpg`: https://commons.wikimedia.org/wiki/File:The_Chosen_-_Jesus_at_wedding_with_kids.jpg
- `/workspace/personal/characters_work/refs/chosen_leper.jpg`: https://commons.wikimedia.org/wiki/File:The_Chosen_-_Jesus_touches_the_leper.jpg
- `/workspace/personal/characters_work/refs/chosen_nicodemus.jpg`: https://commons.wikimedia.org/wiki/File:The_Chosen_-_Nicodemus_and_Jesus.jpg

### What the stills show
- Wedding (three-quarter front): dark brown loose waves and soft curls, soft slightly off-centre part, hair falling beside the temples and cheeks and covering the ears; the side ends reach about the jaw to the base of the neck; beard full but trimmed, following the jaw and chin.
- Leper (profile): waves fall down the back of the neck; the back ends rest on the nape around the collar, at or just above the shoulder line.
- Nicodemus (from behind): curly dark hair ends at the nape / collar, at or just above the shoulders, not down the back.
- **Conclusion:** Florian's statement is confirmed: the hair usually sits just above the shoulders, not longer (side ends jaw to neck, back ends on the nape).

### Sheet change (md and json identical; prompt blocks match word for word)
- Before: "wavy dark brown hair falling just past the shoulders".
- After: precise description with wave pattern, parting, framing, length (sides jawline to base of neck; back on the nape, ending just above the shoulders, never touching them) and a new Beard row (full but neatly trimmed, joined to a full moustache, about a finger to two fingers long below the chin, rounded tidy lower edge). The face is unchanged.

### Portrait
- Previous portrait (past the shoulders) moved to `/workspace/personal/characters_work/portraits/christ_adult_v4_past-shoulders.jpg`.
- `christ_adult.jpg` regenerated ONCE from the final description, using only the previous portrait as reference (face, mantle, pose, style). No actor photo was used. This replaces the simple trim; no separate trim portrait was made.
- Result: same face; wavy dark brown hair with a soft part, framing the face, ends at the sides around the jaw / neck, back on the nape, clearly above the shoulders; trimmed beard; vertical-striped cream mantle; no glow. Comparison: `/workspace/personal/characters_work/portraits/christ_adult_hair_compare.jpg`.
- `_grid.jpg` rebuilt.

## 11 Dec 2026, 18:36 onwards: Joseph's belt fixed (leather cord), and official adult Christ confirmed

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11g`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, `portrait_joseph`, `portrait__grid`, `portrait__costume_update_2x2` (.jpg). Nothing committed or pushed; site files not touched. Done under Florian's standing rule: fix images without waiting for his OK, keep the originals, log every change.

### Joseph's belt
- The cloth-sash version that was `joseph.jpg` is kept as `/workspace/personal/characters_work/portraits/joseph_costume_try2.jpg`.
- **Try 3** (first of the two allowed extra generations; the earlier attempt at 18:37 was aborted by the tool and produced no image): edited from try2 as the identity reference. The prompt said very explicitly that the belt is a thin, smooth, plain undyed natural leather cord / thong, NOT fabric, not woven, not a sash, not wrapped cloth, about two fingers wide, tied simply at the front with two short plain leather ends, no fringes or tassels; everything else to stay identical. Saved as `/workspace/personal/characters_work/portraits/joseph_belt_try3.jpg`.
- **Comparison** (try2 left, try3 right): `/workspace/personal/characters_work/portraits/joseph_cmp_full.jpg` and `joseph_cmp_detail.jpg`.
  - Belt: try2 is a wrapped brown cloth sash with folds and fringed ends. Try3 is a smooth, flat, pale tan leather strap with a simple knot and two short plain-cut ends, no fringes; it clearly reads as leather, not cloth. It is a flat leather thong rather than a round cord, but it matches "plain undyed natural leather, about two fingers wide".
  - Face: try3 keeps the same face, curly hair, beard, smile and pose; only tiny rendering differences.
  - Overall quality: try3 is as clean as try2; colours of tunic and outer garment unchanged.
- **Choice:** try3 kept as `characters/portraits/joseph.jpg`, because the belt now reads as leather and the face and quality match. try2 archived in `characters_work/portraits/`. The earlier open point about Joseph's belt is resolved.
- No second extra generation was needed. The Joseph prompt block and sheet text were already correct and are unchanged.

### Official adult Christ
- Confirmed: the shorter-haired `characters/portraits/christ_adult.jpg` (hair ending just above the shoulders) is the official adult Christ portrait. `/workspace/personal/characters_work/portraits/christ_adult_v4_past-shoulders.jpg` is retired and archived (it is identical to `christ_adult_v3_try2.jpg`).
- The earlier log entry did not say "official"/"retired" explicitly, so this note adds it. The sheet now has an "Official portrait" row in the adult Christ table, and json has `official_portrait` and `retired_portraits`. Prompt blocks unchanged; md and json prompt blocks still match word for word.

### Grids and mirror
- `_grid.jpg` and `_costume_update_2x2.jpg` rebuilt with the new Joseph.
- Sheet files, log, portraits and grids mirrored to `/workspace/personal/dvz_site/`.

## 11 Dec 2026, 18:38 onwards: Joseph's carpenter's square and Gabriel's woven gold-thread sash (Florian's confirmed choices)

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11h`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, the dvz_site copies, and portraits `portrait_{joseph,gabriel,_grid,_costume_update_2x2}.bak-2026-12-11h.jpg`. Nothing committed or pushed; site files not touched.

### Joseph
- Change: his ONE recognizable detail is now a small wooden carpenter's square, an L-shaped tool of plain light-brown wood with two flat arms joined at a right angle, tucked into his leather belt at the hip or held in one hand. The blue-grey tunic and the plain leather cord belt stay.
- Placement chosen: tucked into the belt at his right hip (viewer's left), longer arm hanging down, shorter arm horizontal at the belt. Alternative: held in his hand. The belt position leaves both hands free and keeps the calm standing pose used by all portraits; "held in one hand" stays allowed in the sheet for action scenes.
- Earlier detail (the leather belt itself) is noted as earlier in the sheet. The belt remains part of his clothing.
- Prompt block: added "; his one recognizable detail: a small wooden carpenter's square, an L-shaped tool of plain light-brown wood with two flat arms joined at a right angle, tucked into his leather belt at the hip" before "; barefoot at home." Signature row adds the square.

### Gabriel
- Change: the earlier gold accents (thin gold cord belt and thin gold trim at hem and cuffs) are replaced by ONE detail: a woven gold-thread sash at the waist, made of gold threads woven into a narrow band (not solid metal, not plate), that softly catches the light; no gold trim on hem or cuffs.
- Alternatives: a woven gold-thread belt without hanging ends (also fine; the sash with one short woven end reads more clearly as textile); a woven gold border on the hem instead of the sash (rejected: Florian named a sash or belt, and a hem border spreads the accent around the figure).
- The one-restrained-detail rule is kept: the sash is his only gold.

### Portraits
- Archived: `/workspace/personal/characters_work/portraits/joseph_v-leather-belt_pre-square.jpg` and `gabriel_v-gold-cord-trim_pre-woven-sash.jpg`.
- **Joseph try 1** (`characters_work/portraits/joseph_square_try1.jpg`), from the current joseph.jpg as identity reference: clear wooden L-shaped square at his right hip in the leather belt; leather belt unchanged; same face, beard, tunic and outer garment. Accepted; no redo needed.
- **Gabriel try 1** (`characters_work/portraits/gabriel_woven_sash_try1.jpg`), from the current gabriel.jpg as identity reference: woven / braided gold-thread sash with a visible textile pattern and one hanging woven end; gold trim gone from hem and cuffs; same face, hair, wings and robe. Accepted; no redo needed.
- Detail check: `characters_work/portraits/check_square_sash.jpg`, `check_gabriel_trim.jpg`.
- `_grid.jpg` and `_costume_update_2x2.jpg` rebuilt; everything mirrored to dvz_site.

## 11 Dec 2026, 18:40 onwards: Joseph back to the brown cloth sash, carpenter's square kept

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11i`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, the dvz_site copies, portraits and grids. Nothing committed or pushed; site files not touched.

- Florian (18:40) changed his mind about the belt: he wants the brown CLOTH sash (the version kept as `/workspace/personal/characters_work/portraits/joseph_costume_try2.jpg`), NOT the leather cord. The small wooden carpenter's square stays as his recognizable detail.
- Sheet and json: Joseph's clothing now reads "a wrapped brown cloth sash tied at the waist with the ends hanging down, worn over the blue-grey tunic (Florian, 11 Dec 2026: the brown cloth-sash version, not a leather belt)"; the square is tucked into / behind his brown cloth sash. Prompt blocks match word for word.
- The leather-belt-with-square version was archived as `/workspace/personal/characters_work/portraits/joseph_v-leather-belt_with-square.jpg`.

## 11 Dec 2026, 18:41 onwards: Joseph's square tucked BEHIND the cloth sash, with measurement markings

Backups suffix `.bak-2026-12-11j` (same file set). Nothing committed or pushed.

- Florian's refinement: the square must be tucked BEHIND the cloth sash, about halfway hidden, with one arm of the L going down under the sash, so it looks naturally carried; the visible part has rough measurement markings (simple evenly spaced notches). Up to 2 tries allowed.
- Sheet and json updated accordingly (Joseph recognizable-detail row and prompt block; word-for-word match verified).
- **Generation try 1 and try 2** (`characters_work/portraits/joseph_sash_square_behind_try1.jpg`, `..._try2.jpg`, copies `joseph_sash_square_gen-try1_on-top.jpg`, `gen-try2_on-top.jpg`): both show the square ON TOP of or beside the sash, not tucked behind it. Both allowed tries used.
- **Manual edit** (allowed as an alternative to a third generation): the square from the generation was cut out with a manual polygon mask (`square_mask_poly.npy`), moved onto `joseph_costume_try2.jpg` (clean cloth-sash base), the long arm shortened so it ends inside the sash, and the sash painted back on top using a brown-colour sash mask (`sashmask.npy`). Candidates `joseph_final_cut610/625/640.jpg`; cut625 chosen.
- Result installed as `characters/portraits/joseph.jpg`: brown cloth sash with fringed ends; the square's corner and marked horizontal arm are visible above the sash, and the vertical arm goes down behind the top edge of the sash. Close-up: `/workspace/personal/characters_work/portraits/joseph_sash_square_closeup.jpg`.
- Honest limits: the square sits at chest height above the sash rather than at the hip; less than half of it is hidden; a small lighter rectangular patch shows where the arm meets the sash; the markings are fine engraved lines rather than rough notches. It reads as tucked behind the sash, but not perfectly. Florian can ask for a different placement.

## 11 Dec 2026, 18:42 onwards: Gabriel's open white over-coat with thin gold-lined edges

Backups suffix `.bak-2026-12-11k` (same file set plus `portrait_gabriel`). Nothing committed or pushed.

- Florian: add back the open white over-coat with thin golden lining on the sleeve cuffs and bottom hem from the old version; keep the woven gold-thread sash.
- Sheet and json: Gabriel's clothing includes "over the robe, an open white over-coat (mantle) with wide sleeves, with a thin golden lining showing on the sleeve cuffs and along the bottom hem". Recognizable-detail row: the sash PLUS the gold-lined over-coat edges, "Florian's choice, 11 Dec 2026, 18:42: an exception to the one-detail rule". Prompt blocks match word for word.
- Previous Gabriel archived as `/workspace/personal/characters_work/portraits/gabriel_v-woven-sash_pre-coat.jpg`.
- **Coat try 1** (`characters_work/portraits/gabriel_coat_try1.jpg`): open white over-coat with wide sleeves, thin gold lining at the cuffs and bottom hem, woven gold-thread sash with a hanging end kept, same face, hair and wings. Accepted without a redo; installed as `characters/portraits/gabriel.jpg`.

## 11 Dec 2026, 18:46 onwards: Christ's three ages, same face (aged down from the adult)

Backups suffix `.bak-2026-12-11l`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, dvz_site copies, `portrait_christ_child`, `portrait_christ_infant`, both grids. Nothing committed or pushed; site files not touched.

- Goal (Florian): the child and the newborn should read as the same person as the adult, working backwards from `christ_adult.jpg`, which he loves, like an anime character sheet.
- Filename note: the newborn portrait is `christ_infant.jpg` (there is no `christ_newborn.jpg`).
- Sheet and json: new rule added to the Christ section: "Same face across ages rule (Florian, 11 Dec 2026): Christ's adult portrait (`characters/portraits/christ_adult.jpg`) is the **master**. The child and the newborn are **aged down from the adult** ..." (json key `christ_personas.same_face_across_ages_rule`).
  - Child hair: the same dark-brown loose S-waves and the same soft, slightly off-centre part as the adult, only shorter (ear to jaw length) and a touch lighter, not frizzy or tight curls sticking out. Face: the adult's eye shape, brows and nose line, softened into child roundness. Clothing unchanged.
  - Newborn hair: fine, dark, softly wavy wisps at the forehead and crown; face with the adult's brow shape and eye line. Swaddle unchanged.
  - Child and newborn prompt blocks updated; all 10 prompt blocks in json appear verbatim in md.
- Old portraits archived as `/workspace/personal/characters_work/portraits/christ_child_v-pre-same-face.jpg` and `christ_infant_v-pre-same-face.jpg` (also in backups as `.bak-2026-12-11l`).
- References for each generation: `christ_adult.jpg` for identity, plus the current child or baby portrait for pose and clothing.
- **Child try 1** (`christ_child_same_face_try1.jpg`): still a fluffy, curly, tousled mop, no clear off-centre part or loose S-waves, close to the old child. Not accepted.
- **Child try 2 (the one redo)** (`christ_child_same_face_try2.jpg`): dark-brown loose soft waves lying close to the head, a visible soft, slightly off-centre part, ends at the ears and jaw, not frizzy; round child face with the adult's eye and brow shape; same russet tunic, cord belt and bare feet. Accepted; installed as `characters/portraits/christ_child.jpg`. Small note: the hair is a little fluffier at the ends than the adult's, but it clearly reads as the adult's hair aged down.
- **Newborn try 1** (`christ_infant_same_face_try1.jpg`): sleeping newborn in the cream swaddle, fine dark softly wavy hair at the forehead and crown, soft brow line. Accepted without using the redo; installed as `characters/portraits/christ_infant.jpg`. Limit: the eyes are closed, so the eye line cannot be compared directly.
- Side-by-side of the three heads: `/workspace/personal/characters_work/portraits/christ_ages_compare.jpg` (newborn, child, adult). First-try comparison: `ages_try1_heads.jpg`.
- `_grid.jpg` and `_costume_update_2x2.jpg` rebuilt (also picking up Joseph's cloth sash with the square and Gabriel's coat). Sheet files, log, portraits, grids and archives mirrored to `/workspace/personal/dvz_site/`.

## 11 Dec 2026, 19:01 onwards: Joseph's carpenter's square redone from references

Florian (19:01): "josephs tool doesnt look good enough. please redo. Try to find some reference how it would look". Clarification (19:02): the reference does not have to be historical; any photo or painting of anyone carrying a carpenter's square tucked behind their belt is fine; don't spend long on archaeology. Goal: the square sits directly behind the sash at the hip, the way a real carpenter tucks it, one arm down behind the sash and the corner sticking up. Natural, solid look over historical detail.

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11m`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, the dvz_site copies, `portrait_joseph`, `portrait__grid`, `portrait__costume_update_2x2`. Nothing committed or pushed; site files not touched.

### References (saved in `/workspace/personal/characters_work/refs/`, details and URLs in `joseph_square_refs.md`)
- `joseph_square_ref_met_wooden_square_egypt.jpg`: https://commons.wikimedia.org/wiki/File:Carpenter%27s_Square_MET_20.3.90.jpeg (MET 20.3.90, CC0). Ancient wooden L-square, 15.1 x 11.5 cm; thin flat arms of similar width joined by an overlapping lap joint; no brace; no markings.
- `joseph_square_ref_wooden_try_square.jpg`: https://commons.wikimedia.org/wiki/File:2016-07-17-Holzwinkel-5972.jpg (CC BY-SA 4.0). Wooden try square: thick stock with a thinner blade set into it.
- `joseph_square_ref_wooden_angle_square.jpg`: https://commons.wikimedia.org/wiki/File:Wooden-angle-gauge-90-degrees-01.jpg (CC BY-SA 3.0). Two flat wooden arms joined at the corner.
- `joseph_square_ref_cabinetmakers_try_square.jpg`: https://commons.wikimedia.org/wiki/File:Trysquare.jpg (CC BY-SA 2.0 ca). Wooden stock, steel blade.
- `joseph_square_ref_apron_tools_in_pocket.jpg`: https://commons.wikimedia.org/wiki/File:Woodworking_apron.webp (CC0). Tools carried at the waist in apron pockets; not a square tucked behind a belt.
- `joseph_square_ref_aquincum_carpenter_tools.jpg`: https://commons.wikimedia.org/wiki/File:Aquincum_BHM_carpenter_tools_IMG_0619.jpg (CC BY-SA 4.0). Roman carpenter tools, no square clearly visible.
- Read, no open image saved: Ulrich, "Roman Woodworking" (https://archive.org/details/RomanWoodworking): Pompeii bronze normae, two arms at a right angle, equal arms about 16 cm, arm widths about 1.2-1.9 cm, one with a flange; squares on tomb reliefs. Penn Museum MS3634 reproduction of the Pompeii square (https://www.penn.museum/collections/object/99842, page fetch got a 403). Smith 1873 "Norma" (https://etc.usf.edu/clipart/16700/16731/norma_16731.htm).
- No image of a square actually tucked behind a belt was found in the short search; the placement follows Florian's own description.

### Sheet change (md and json word for word)
- Joseph recognizable-detail row and prompt block now describe: "a plain wooden L-shaped carpenter's square, a realistic size for a hand tool (the longer arm about a forearm long), made of two solid, flat arms of plain light-brown wood of similar width, joined firmly at a right angle, with simple carved or incised measurement notches spaced evenly along one arm, carried tucked directly behind his brown cloth sash at the hip, the way a real carpenter tucks a square behind his belt: one arm goes straight down behind the sash and is hidden by it, while the corner and part of the other arm stick up above the sash; the square lies flat against his body, solid and natural, not floating on top and not on the chest".
- Alternatives considered: (1) keep "small" and "about halfway hidden" from the 18:41 wording: dropped, because "small" produced odd proportions and the earlier result sat on the chest; (2) a try-square shape with a thick stock: not chosen, because the references and the sheet already use a plain L of two flat arms, and a plain L reads clearly at portrait size; (3) bronze Roman norma: not chosen, Joseph's tool is wooden in the sheet and a wooden tool fits a village carpenter. Size "about a forearm long" chosen as a realistic hand-tool size (the Pompeii bronze square is about 16-22 cm).
- All 10 prompt blocks in json appear verbatim in md.

### Portrait
- Previous `joseph.jpg` (hand-edited square on the chest) archived as `/workspace/personal/characters_work/portraits/joseph_v-manual-square-chest.jpg`.
- Base for all tries: `joseph_costume_try2.jpg` (cloth-sash version) as identity, costume and pose reference.
- **Try 1** (`joseph_square_ref_try1.jpg`, object reference: MET wooden square): failed. Joseph's left hand moved to his hip, and the tool became a long straight ruler-like board with a small triangular piece, not an L; it lies in front.
- **Try 2** (`joseph_square_ref_try2.jpg`, object reference: wooden angle square): good solid wooden L-square with a mitred corner and carved notches, same face, pose and costume; but the vertical arm hangs down IN FRONT of the sash and below it.
- **Try 3** (`joseph_square_ref_try3.jpg`, edit of try 2 asking only for the depth order): essentially the same as try 2; the arm is still in front of the sash. All 3 allowed tries used.
- **Chosen:** a manual finishing step on try 2 (`joseph_square_tuck_manual2.jpg`, script `joseph_square_tuck2.py`). Because try 2 matches the base `joseph_costume_try2.jpg` almost pixel for pixel outside the square, the part of the vertical arm below the top edge of the sash (and its shadow) was replaced with the original base pixels: the sash and garment as they were before the square. The result is seamless: the corner and the horizontal arm with notches stick up above the sash at the hip, and the downward arm disappears behind the sash. A first mask attempt (`joseph_square_tuck_manual.jpg`) left a ghost of the arm and was discarded. Installed as `characters/portraits/joseph.jpg`.
- Close-up: `/workspace/personal/characters_work/portraits/joseph_square_tucked_closeup.jpg`. Before/after: `joseph_square_before_after.jpg` (close-ups) and `joseph_square_before_after_full.jpg`. Close-ups of tries: `joseph_square_ref_try{1,2,3}_closeup.jpg`.
- Limits: the visible part is mostly the horizontal arm and the corner, so the L shape is only partly visible (the downward arm is hidden, as intended); the lower edge of the horizontal arm touches the sash top, so it looks slightly resting on the sash rather than clearly rising from behind it; the notches are thin lines.
- `_grid.jpg` and `_costume_update_2x2.jpg` rebuilt; sheet files, log, portraits, grids, archives and references mirrored to `/workspace/personal/dvz_site/`.

## 11 Dec 2026, 19:09 onwards: Joseph's carpenter's square dropped; clean cloth-sash portrait restored

Florian (19:09): "Why it cant be nicelybleded behind the cloths? If you cant do it smooth than we rather not do it". Decision relayed: if the square can't be blended smoothly behind the sash, don't do it, so drop the square.

Backups in `/workspace/personal/backups/`, suffix `.bak-2026-12-11n`: `characters.md`, `characters.json`, `CHARACTERS_LOG.md`, the dvz_site copies, `portrait_joseph`, `portrait__grid`, `portrait__costume_update_2x2`. Nothing committed or pushed; site files not touched.

- Archived the current `joseph.jpg` (square at the hip, manual fix) as `/workspace/personal/characters_work/portraits/joseph_v-square-hip-manual.jpg`.
- Restored the clean cloth-sash version `/workspace/personal/characters_work/portraits/joseph_costume_try2.jpg` as `pogled-repo/characters/portraits/joseph.jpg` (identical, checked by md5).
- Why it can't be blended smoothly: the image tool kept drawing the square ON TOP of the sash (all generation tries, including the 3 reference-based tries at 19:01), because it does not reliably control which object is in front. The only way to get the arm behind the sash was a manual pixel edit, and that leaves a visible cut where the arm meets the sash and an unnatural edge. Florian's rule: smooth or not at all.
- Sheet (md and json word for word):
  - Joseph recognizable detail is now: "the wrapped brown cloth sash with fringed hanging ends, tied at the waist over the blue-grey tunic. No carpenter's square. Note: a wooden carpenter's square tucked behind the sash was tried and dropped on 11 Dec 2026, because the image tool can't tuck objects behind cloth smoothly (Florian: smooth or not at all)." The earlier history note (leather cord belt, cloth sash chosen at 18:40) is kept after it.
  - Joseph prompt block: "his one recognizable detail: the wrapped brown cloth sash with fringed hanging ends, tied at the waist over the blue-grey tunic;" replaces the square text.
  - Joseph signature: "Brown sleeveless outer garment over a blue-grey tunic, curly hair, wrapped brown cloth sash with fringed hanging ends" (json signature updated to match).
  - All 10 prompt blocks in json appear verbatim in md. No other "square" mention remains in characters.md except unrelated words ("squarer" face in the Zechariah table).
- `_grid.jpg` and `_costume_update_2x2.jpg` rebuilt; sheet files, log, portraits, grids and the archive mirrored to `/workspace/personal/dvz_site/`.


## 2026-12-23 — DVŽ 2 - 6
- Reused canonical character blocks and portraits for Mary, Joseph, Christ (infant, child, adult), and Angel Gabriel.
- Added new named characters to `characters.json` and `characters.md`: `christ_boy` (12-year-old Jesus, Lk 2,41-52), `simeon` and `anna` (Lk 2,22-38), `magi` (Mt 2,1-12), and `john_baptist` (Mt 3,13-17).
- Kept `img/originals/lk-2-1-7_try1_2026-12-23.jpg` alongside the regenerated `img/lk-2-1-7.jpg`.

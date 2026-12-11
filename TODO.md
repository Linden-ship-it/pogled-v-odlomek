# TODO: every request Florian has made for Pogled v odlomek (app and site)

Lasting tracker. Updated 11 Dec 2026, about 14:40 (Ljubljana time).
Status: **done** (before today) · **done now** (11 Dec, this pass) · **needs Florian** (only images that couldn't be fixed, or things the texts can't decide) · **blocked** · **open** (not done yet).
Sources: BQ = `../pogled_v_odlomek_build_queue.md`, KB = `../pogled_v_odlomek_knowledge_base.md`, PR = `../picture_review_2026-12-10.md`, IR = `image_review.md`, IG = `../ignatius_reading_method.md`, MEM = the bot's memory notes on Florian's decisions, CHAT = the chat with Florian. Decisions made under his decision method are in `DECISIONS.md` (J = judgment, G = grounded).
Note: the 16-item to-do list posted in chat could not be read from this run, so this list is rebuilt from the files above and from his 11 Dec decisions. The parent should cross-check it against the chat once.

## Site and app
| # | Request | Source | Status | Note |
|---|---|---|---|---|
| 1 | A site with ALL DVŽ 2 passages (emails and PDFs from janez.poljansek@rkc.si), excluding the "Ljubezen do modrosti" series | CHAT 11 Dec | done | 19 passages from gradivo 1–5 |
| 2 | Opens on the latest passage; you can go back, but the link always lands on the newest | BQ | done | checked (newest gradivo by default) |
| 3 | Passage switching: labelled toggles, 2–3 per gradivo, 44–48 px, active one highlighted, timer keeps running | BQ, 11 Dec | done + done now | aria-selected/labels added; timer across 19 switches checked |
| 4 | Ignatian repetition support (go back to the 1st, then the 1st and 2nd together) | BQ, IG | done now | toggles plus "Ponavljanje odlomka" in Potek molitve; no extra mode button (J20) |
| 5 | Onboarding tour on first visit (passage, timer, dark mode, text size), Next and Skip, shown once | BQ 11 Dec | done now | 8 steps, built in, replayable (J19) |
| 6 | Title text size scales with A−/A+ | v3 item 1 | done | |
| 7 | Light/dark: follow the device on the first visit, then remember | MEM 11 Dec, v3 item 2 | done | checked on phone and PC after a reload |
| 8 | Slow fade kept | v3 item 3 | done | plus prefers-reduced-motion |
| 9 | Passage panel placed automatically in each image's calm (quiet) zone, draggable | MEM 11 Dec, v3 item 4 | done | |
| 10 | Timer stays a separate panel | MEM 11 Dec, v3 item 5 | done | |
| 11 | Faces never covered by the panel or timer (manifest zones, one tag for two uses) | PR, BQ | done now | timer placement reworked, icons/nav are blockers too; 0 face overlaps in the check |
| 12 | Phone: main subject centred, faces never cut off (e.g. Gabriel in Lk 1,26-38) | MEM 11 Dec, BQ | done now | "fit faces" framing plus the face clamp (J15) |
| 13 | Manifest zones checked on all 19 images, updated for the new images | brief | done now | `src/zones.py`; 7 entries re-tagged; Kol subject narrowed so the panel uses the sky |
| 14 | Pages-subpath safe, no broken relative paths | brief | done now | checked under `/pogled-v-odlomek/`; `.nojekyll`, favicon added |
| 15 | Accessibility | brief | done now | focus rings, keyboard focus shows the icons, dialog focus handling, tab semantics, alt texts, 44 px targets, reduced motion |
| 16 | Show the grace (Prošnja za milost) for each passage | G1 | done now | verbatim; gradivo 3 per-passage graces added |
| 17 | Father Janez's words verbatim (no paraphrase) | Florian 11 Dec | done now | data fixes (G2); iz-11 editorial note removed; Iz 7 title kept with the PDF typo (J17) |
| 18 | Composition of place: place label (keep the "Ein Karem" label) | PR ("Keep the Ein Karem place label"), DVŽ 2-3 | done now | "Kraj: …" line for the 10 passages that have a place (from `../prayer-map/odlomki.md`); Lk 1,39 quoted from SSP |
| 19 | Potek molitve (method) and the colloquy at the end of the timer | G3, G4 | done now | verbatim from DVŽ 2-3 |
| 20 | README with how to push to GitHub Pages | brief | done now | `README.md` |
| 21 | Automated check (phone/PC × light/dark × 19 passages) | CHAT pt226u, brief | done now | `src/check.mjs` → `CHECK_REPORT.md`, `shots/check/` |
| 22 | Repo not bloated by working files | brief | done now | `.gitignore`: shots/, img/rejected/, img/originals/ (repo about 4.5 MB) |
| 23 | Build self-contained in the folder | — | done now | template, sources and font inside `src/` / `fonts/` |
| 24 | Put it online on GitHub Pages | CHAT 11 Dec | **blocked → Florian** | he pushes and enables Pages himself at the office (README steps). Not pushed by the bot. |
| 25 | Which GitHub account / public or private repo | — | **needs Florian** | free Pages needs a public repo, which exposes Father Janez's notes and the SSP text to anyone with the link. The old connector account is Linden-ship-it (a hotel bot), so a personal account is probably better. |
| 26 | Passage workflow: when a new DVŽ email arrives → extract → image → push | BQ | open | not built. It needs a scheduled routine and a push, and Florian prefers no long-running tasks unless asked. Next gradivo: meeting Wed 23 Dec 2026 |
| 27 | "Pogled v odlomek v2" canvas Page | CHAT | done (left untouched) | not touched in this pass |

## Images (Florian approved fixing them himself on 11 Dec; originals in `img/originals/`)
| # | Request | Source | Status | Note |
|---|---|---|---|---|
| I1 | Iz 6: God not a Jesus-like man; seraphim with 6 wings | IR | done (batch 2, B5) | the seraph now holds the coal, Isaiah's hands are empty, God only as light; **4 visible wings, not 6** → Florian to review |
| I2 | Kol 1: no explicit cross on the tree | IR | done now | |
| I3 | Flp 3: run into the sunrise, no handbag, no cypresses | IR | done now | |
| I4 | Animals small (about 1/5 of Mary) and soft | MEM 11 Dec | done now (mostly) | Lk 1,39-45 rev3 candidate in use; Mt 1,18-25 gecko removed; Lk 1,46-56 gecko locally replaced; Lk 9 ox smaller but still about 1/3 |
| I5 | Iz 11: animals gentle (they belong to the passage), calf missing | IR | **needs Florian** | 2 tries were not better, so the original is kept (J7) |
| I6 | Squared ceiling beams → round poles | IR, KB | done now (Lk 1,26-38); partial (Mt 1,18-25) | |
| I7 | Fortress towns | IR | mostly done (batch 2) | Lk 1,57-66, Lk 1,5-25 and Lk 9 have no tower towns now; Iz 7 still has square towers on the right; Ef 3 unchanged |
| I8 | Pseudo-letters on the tablet (Lk 1,57-66) | IR | done now | |
| I9 | Repeated grinning faces | IR | done now (Lk 1,57-66); open (Ps 126, try 1 rejected) | |
| I10 | Ef 3: modern lever handle | IR | done now | |
| I11 | Lk 1,5-25: ornate altar, Western angel, towers | IR | done (batch 2, B7) | sheet Gabriel, no towers; nits: carved altar, sash reads grey |
| I12 | Iz 7,10-14: no calm area | IR | done (batch 2, B6) | left half calm; the vision mother still looks Western |
| I13 | Ps 131 bird, Ef 1 crowded, Lk 14 scaffolding, Mt 1,1-17 ancestors | IR | partly done (batch 2) | Lk 14 scaffolding ✓, Mt 1,1-17 ancestors ✓; Ps 131 bird and Ef 1 still open |
| I14 | Wooden door lintel is fine, don't flag | PR 11 Dec | done | not changed anywhere |
| I15 | Joseph feedback (sleeping, vessel, small bird, no fig bowl, style C) | PR | done | in Mt 1,18-25 |
| I16 | No blue Marian mantle; authentic first-century clothing | PR, KB | done | kept in all regenerations |
| I17 | v3 / Visitation hyrax-size candidate (rev3_animals_r2) | BQ v3 item 8 | done now | used for Lk 1,39-45 (J14) |
| I18 | Batch 2 (11 Dec 20:02): Lk 1,57-66, Mt 1,1-17, Lk 9,57-62, Lk 14,25-33, Iz 6, Iz 7, Lk 1,5-25, Lk 1,26-38, Mt 1,18-25 reimagined | BQ | done | see DECISIONS B1–B16 and image_review "Batch 2" |

## After batch 3 (11 Dec 2026)
- Florian to review C1–C7 in DECISIONS.md and `/workspace/personal/batch3/old_vs_new.jpg`.
- Optional: soften the Iz 6 seraph cut-out edges; repaint the Lk 1,46-56 roof/sky seam; Kol 1,9-23 Lycus valley and Iz 11 if he wants them distinct too.

## After batch 3b (11 Dec 2026)
- Florian to review C8–C15 in DECISIONS.md, `/workspace/personal/batch3/before_after_b3b.jpg` and `/workspace/personal/batch3/method_compare.jpg`.
- Optional: Mt 1,1-17 pairs further back; Bathsheba without wheat; Kol 1,9-23 and Iz 11 distinct places.

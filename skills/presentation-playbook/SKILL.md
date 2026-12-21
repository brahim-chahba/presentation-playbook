---
name: presentation-playbook
description: Builds professional presentations and pitch decks as self-contained HTML slides (fixed 1920x1080 stage) with speaker notes, click-by-click reveals, automated visual QA, and PDF/PPTX export. Use when the user asks for a presentation, slides, slide deck, pitch deck, investor deck, keynote, thesis or PhD defence, conference talk, lecture, workshop, business review, product launch or sales deck, or wants to restyle, improve or convert an existing deck. Ships 17 style recipes (Apple-style keynote minimal, royal black-and-gold, futuristic HUD, engineering blueprint, Swiss minimal, editorial, Figma-like playful, Canva-like friendly, boardroom consulting and more), 11 deck-type outlines, a tested starter deck, and QA/export scripts.
license: MIT
---

# Presentation Playbook

Produce decks that look designed, not generated, and produce them the same way every time. The method: write a short design brief, pick a style recipe, outline with action titles, build on the starter deck, screenshot every slide and fix what you see, then export.

## Non-negotiables

1. **Fixed 1920×1080 stage**, scaled as a whole to the screen. Never reflow slides for phones. Start from [assets/starter-deck.html](assets/starter-deck.html), which already has the stage, navigation, notes, click steps, count-ups, print CSS and a `window.deck` API for QA.
2. **Design brief first.** Six lines (VOICE, IDEA, PICTURE, COLOUR, TYPE, LAYOUT) as the first comment in `<style>`. They lock the style so slide 30 matches slide 3 and a later session can continue the deck.
3. **Colour and one recurring visual device come from the subject**, not from defaults. Spend boldness on that one device; keep everything else quiet.
4. **One idea per slide, and every title is the takeaway** ("Prediction is not enough", not "Limitations").
5. **Speaker-ready**: every content slide has `data-time` and a script in `<aside class="notes">`; **N** toggles notes.
6. **Honest content**: sources on evidence slides, illustrative data labelled, no invented numbers.
7. **Look before you hand over**: run `scripts/qa.mjs`, open the contact sheet, fix, repeat until clean.

## Workflow

| Step | Do | Read |
|---|---|---|
| 1. Brief | Ask the 8 brief questions in one message (or infer them and state the assumptions in one line if the user says "just do it"). | [references/workflow.md](references/workflow.md) §1 |
| 2. Design brief | Write the 6-line brief; for big projects also a `DESIGN.md`. | [references/workflow.md](references/workflow.md) §2 |
| 3. Style | Map the user's words to a recipe with the lookup table. If unsure, build 3 one-slide previews with the real title and let the user pick. | [references/styles.md](references/styles.md) |
| 4. Outline | Numbered list: slide, action title, pattern, time. Check it against the deck-type playbook. | [references/deck-types.md](references/deck-types.md), [references/slide-patterns.md](references/slide-patterns.md) |
| 5. Build | Copy the starter, paste the recipe tokens over block 1, swap the font link, write slides and notes. Long decks: keep content in Markdown and generate HTML with a script. | [references/slide-patterns.md](references/slide-patterns.md) |
| 6. QA | `node scripts/qa.mjs deck.html qa-shots` → fix every flagged slide → **look at `qa-shots/contact-sheet.png`** → run the checklist. | [references/checklist.md](references/checklist.md) |
| 7. Export | HTML master + vector PDF (`scripts/export-pdf.mjs`), PPTX if asked (`scripts/pptx-from-shots.mjs` or a native build), speaker guide. | [references/export.md](references/export.md) |

Load reference files only when you reach their step.

## Scripts

Install once next to the scripts: `cd scripts && npm install` (Node 18+). They find Chromium automatically (`$CHROME`, Playwright's download, installed Chrome/Edge, or common Linux paths).

| Command | Result |
|---|---|
| `node scripts/qa.mjs deck.html qa-shots` | One PNG per slide (after the last click step), `contact-sheet.png`, and a report of elements outside the stage, clipped content, text under 18 px and JS errors. Exit code 1 on any issue. |
| `node scripts/export-pdf.mjs deck.html deck.pdf` | Vector PDF, one 1920×1080 page per slide, all steps visible, selectable text. |
| `node scripts/pptx-from-shots.mjs deck.html qa-shots deck.pptx` | Pixel-perfect PPTX with speaker notes (slide text is an image). |

## Companion skills (optional)

When these skills are installed, use them for their part: **frontend-slides** (34 bold templates and style previews), **frontend-design** (taste), **pptx** (native editable PowerPoint), **diagram-design** (architecture, flow and timeline diagrams), **theme-factory** (10 extra palettes), **canvas-design** (posters and covers), **gsap-*** (advanced motion). See [references/companion-skills.md](references/companion-skills.md). This skill works fully without them.

## Common failures to avoid

- Switching slides with `display:none` (a later `display:flex` shows every slide at once): use the starter's visibility/opacity classes.
- Negating CSS functions: `-clamp()` is ignored; write `calc(-1 * clamp(...))`.
- Shrinking text to fit: split the slide instead. Never below 18 px at 1920×1080.
- Generic AI look: purple gradient on white, Inter/Roboto as display face, the same 3-card grid on every slide, emoji bullets, stock "AI brain" art.
- Fonts in PPTX: use fonts installed on the presenting machine, or the image-per-slide PPTX.
- Hard-coding temporary URLs (tunnels, preview links) on slides.

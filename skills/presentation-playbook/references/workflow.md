# Workflow

## 0. The quality bar

Every deck must meet all of these. They come from real decks that were presented to juries and conference audiences.

1. **One fixed 1920×1080 stage**, scaled as a whole. What you check is what the audience sees.
2. **A written design brief before slide 1** (§2). It locks the style for the whole deck and for later sessions.
3. **Colour comes from the subject.** Blueprint blue and white linework for an engineering talk; field green, lime and tomato for a food-waste pitch; black and gold for a gala.
4. **One recurring visual device** (a drawing grid, a loop diagram, a radar). Boldness goes there; everything else stays quiet.
5. **Design tokens in CSS variables.** About 15 variables re-theme the whole deck, so variants are produced by script, not by hand.
6. **Diagrams are inline SVG**: crisp, animatable (lines that draw themselves), editable.
7. **Motion has a job**: staggered entrance (`--d`), click steps (`data-step`) that reveal a point when the speaker reaches it. Nothing loops for decoration (one signature loop, like a radar sweep, is the exception). `prefers-reduced-motion` is respected.
8. **Speaker-ready**: `data-time` and a full script in `<aside class="notes">` on every content slide, plus a slide-by-slide speaker guide with likely questions.
9. **Honest content**: sources on the slide, illustrative data labelled, careful claims.
10. **Several outputs from one source**: HTML master, PDF handout, PPTX for venue machines.

## 1. Brief: ask once, all together

Ask in **one message** (use a multiple-choice UI if the agent has one). If the user says "just do it", infer everything and state the assumptions in one line.

1. **Type**: pitch, academic/defence, conference talk, lecture/workshop, business review, product launch, sales, report, other (`deck-types.md`).
2. **Audience and stakes**: who decides what after watching?
3. **Delivery**: speaker-led (low density, big type) or reading-first (self-contained, denser)?
4. **Length**: minutes or slide count. Speaker-led ≈ 1 slide per 45–90 s; reading-first ≈ 1 slide per key point.
5. **Content**: ready text, rough notes or topic only. Ask for the files (Markdown, PDF, scripts, data).
6. **Style words**: e.g. "Apple-style minimal", "royal", "futuristic", "like our last deck" (`styles.md`).
7. **Assets**: logo, photos, screenshots, brand colours and fonts, an existing template.
8. **Outputs**: HTML only, + PDF, + PPTX (editable or pixel-perfect?), + live link; language(s).

## 2. Design brief: write it, never drift

The first comment inside `<style>`:

```
VOICE   occasion, audience, length, speaker-led or reading-first
IDEA    the one sentence the audience must remember
PICTURE the recurring visual device
COLOUR  ground / ink / one lead accent / one alert accent, and why they fit the subject
TYPE    display face + text face (+ mono)
LAYOUT  fixed 1920x1080 stage; where the statement sits, where the picture sits
```

For bigger projects also write `DESIGN.md` beside the deck: subject, the one memorable thing, a palette table (name, hex, role), type, a layout sketch, principles, and a short "review against generic defaults".

**Palette from the subject:** name 4–6 colours after real things in the subject's world (mint tea, saffron, oxblood, radar cyan), then give each a role: ground, panel, ink, lead accent, alert accent, success. If you cannot name them after the subject, the palette is probably generic.

## 3. Style

- The user named a style or "same as last time" → take the recipe from `styles.md` and go.
- The user is unsure → build **3 one-slide previews** (title slide, the real title): one restrained, one bold, one designed for this subject. Never put labels like "Option A", "preview" or template names on the slides. Let the user pick or mix.
- Brand guidelines exist → brand overrides the recipe's colours and fonts; keep the recipe's layout grammar.

## 4. Outline

Before any HTML, write a numbered list: slide number, **action title** (the takeaway as a sentence), pattern (`slide-patterns.md`), time. Check it against the playbook in `deck-types.md`. For long or high-stakes decks, confirm the outline with the user.

## 5. Build

- Copy `assets/starter-deck.html`. Replace block 1 (tokens + background) with the recipe, swap the font `<link>`, write the brief.
- Per slide: one idea, one pattern, entrance stagger with `--d`, click steps where the argument builds, notes with `data-time`.
- **Long decks (30+ slides) or decks with variants**: keep the content in Markdown and generate the HTML with a short script (splice slides, fill notes, recolour tokens, pre-render formulas). Edit the source and rebuild; never hand-edit the output. Assert the slide count in the script so a lost `</section>` fails loudly.

## 6. QA loop

1. `node scripts/qa.mjs deck.html qa-shots`. Fix every flagged slide.
2. **Open `qa-shots/contact-sheet.png` and look at every slide.** Check alignment, empty bands, crowding, contrast, labels colliding with lines, repeated layouts.
3. Run `checklist.md`.
4. Repeat until clean. Do not hand over a deck you have not looked at.

## 7. Copywriting rules

- **Action titles**: state the conclusion, not the topic.
- **One idea per slide** when speaker-led; split rather than shrink.
- **Speaker-led**: ≤ 3 bullets of ≤ 12 words. **Reading-first**: ≤ 6 bullets, or a table/diagram with captions.
- **Numbers with sources** ("38 % · Source, year"). Never invent data; label illustrative values.
- **Sentence case**, plain verbs, short words. Avoid "In today's fast-paced world", "revolutionary", "seamless", "unlock", "leverage", emoji bullets.
- **A takeaway line** (`.take`) on dense slides.
- **Notes as a script**: opening line, the point, the transition, the time.
- **Language**: write in the audience's language; check accents and local typography (French puts a space before `: ; ? !`).

## 8. Lessons learned

- Switch slides with `visibility`/`opacity`, never `display:none`.
- Never negate CSS functions (`-clamp()` is ignored); use `calc(-1 * clamp(...))`.
- Keep the original deck unchanged; generate variants (recolours, editions, languages) by script.
- Pre-render formulas to SVG.
- Fonts are the first thing to break in PPTX.
- Screenshot PDFs grow fast (≈ 200 KB per slide); prefer the vector PDF for handouts.
- Temporary URLs change on restart; never bake them into slides.
- Be explicit on the slide about what an example is ("illustrative", "inspired by", "about 2018 models, not today's"). Juries reward it.
- Spend boldness on one device. That is what people remember.

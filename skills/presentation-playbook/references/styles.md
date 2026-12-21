# Style library

Seventeen tested recipes. Each gives fonts, `:root` tokens for the starter deck, the signature device, motion, and where it fits. Live examples of A, C, D, E, F, G and K are in the repository `examples/` folder.

## Preference words → recipe

| The user says | Use recipe | Also consider |
|---|---|---|
| technical, engineering, scientific, architecture, "blueprint" | **A Blueprint** | B, H |
| academic, thesis, defense, jury, serious, university | **B Midnight Academic** | I Swiss, frontend-slides bold `vellum`, `signal` |
| startup pitch, competition, energetic, fresh, impact | **C Fresh Pitch** | G Design-tool Playful, `coral`, `bold-poster` |
| top-tier pitch deck, investor, VC, Series A | **K Boardroom Investor** (content) + **E Keynote** (look) | H High-tech |
| Apple style, keynote, minimal, premium, product launch | **E Keynote Minimal** | I Swiss |
| elegant, minimal-elegant, refined, quiet luxury | **I Swiss Minimal** or **E Keynote (light)** | frontend-slides `cartesian`, `soft-editorial` |
| royal, luxury, gala, ceremony, award, prestige | **F Royal** | `pink-script`, J Editorial |
| futuristic, sci-fi, cyber, AI, gaming, eye-catching | **D Futuristic HUD** | H High-tech, `8-bit-orbit`, Neon Cyber preset |
| high tech, SaaS, developer, AI product, modern dark | **H High-tech Dark** | D, A |
| Figma style, creative, design team, workshop, playful | **G Design-tool Playful** | `creative-mode`, `scatterbrain` |
| Canva style, friendly, school, community, easy to edit | **L Friendly Bright** (export editable PPTX) | `capsule`, `daisy-days` |
| magazine, editorial, storytelling, culture | **J Editorial** | `broadside`, `emerald-editorial` |
| consulting, board, data, quarterly review, report | **K Boardroom** | `blue-professional`, `signal` |
| sustainability, nature, health, food | **M Organic** | C Fresh Pitch |
| bold, raw, loud, provocative | **N Brutalist** | `raw-grid`, `peoples-platform` |
| hacker, terminal, CLI, security talk | **O Terminal** | D |
| kids, primary school, fun lesson | **P Playground** | L |
| photo-led, cinematic, travel, documentary | **Q Cinematic** | E |

Backtick names are bold templates from the optional **frontend-slides** skill (`frontend-slides/bold-template-pack/` (read its `selection-index.json`, then only the chosen template's `preview.md`/`design.md`). Skip them if that skill is not installed. The optional **theme-factory** skill (`theme-factory/themes/*.md`) adds 10 more ready palettes (Arctic Frost, Midnight Galaxy, Golden Hour, ...).

## Recipes

Each recipe gives: the Google Fonts link, the `:root` tokens for the starter deck, the signature device, motion, and where it fits. **Paste the tokens over block 1 of the starter deck and swap the font `<link>`.** Build the link as `https://fonts.googleapis.com/css2?family=<A>&family=<B>&display=swap` from the `fonts:` comment, set `--f-disp/--f-text/--f-mono` to those families (with a `system-ui,sans-serif` fallback) where a recipe does not list them, set `color-scheme:light` for light recipes, and replace the starter's blueprint-grid `.slide{background-image:...}` with the recipe's signature background. All fonts are free on Google Fonts, so they work offline once cached and are safe to embed.

---

#### A · Blueprint

Engineering drawing sheet: bright blue paper, white linework, amber highlights.
```css
/* fonts: Space+Grotesk:wght@400;500;600;700 & IBM+Plex+Mono:wght@400;500;600 */
--stage-bg:#054F96; --bg:#087BE5; --panel:rgba(5,79,150,.35);
--ink:#FFFFFF; --ink-2:#CFF4FF; --ink-3:rgba(255,255,255,.72); --line:rgba(255,255,255,.55);
--accent:#FFD166; --accent-2:#00BFFF; --ok:#B8FFD9; --bad:#FF4136;
--f-disp:'Space Grotesk'; --f-text:'Space Grotesk'; --f-mono:'IBM Plex Mono'; --radius:4px;
```
- **Signature**: double grid (120 px major / 24 px minor white lines), an inset border frame `inset:28px` with ruler ticks, dimension lines and arrowheads, mono labels in CAPS with letter-spacing, section and page number in a title block.
- **Motion**: SVG lines draw in (`.draw`), boxes fade up in order, click steps for each stage of an argument.
- **Fits**: technical explainers, AI/ML, engineering, architecture, science classes.

#### B · Midnight Academic

Same grammar as A, but calm navy for a long, dense defence.
```css
/* fonts: same as A */
--stage-bg:#06111f; --bg:#0b1c31; --panel:rgba(255,255,255,.04);
--ink:#f2f7ff; --ink-2:#b4c8e2; --ink-3:#8ba4c6; --line:rgba(169,191,220,.42);
--accent:#ffb547; --accent-2:#62c6ff; --ok:#3ddc97; --bad:#ff6b5e; --radius:8px;
```
- **Signature**: faint blue grid at 10 %/5 % opacity, small-caps source lines (`.srcs`) at the bottom of every evidence slide, tables with mono headers, formulas pre-rendered by MathJax.
- **Fits**: thesis/PFE defences, seminars, literature reviews, 40–80 slide reading decks.

#### C · Fresh Pitch

Dark-green ground, one fresh accent and one danger accent, huge statements.
```css
/* fonts: Syne:wght@700;800 & Manrope:wght@400;500;700 */
--stage-bg:#06120b; --bg:#0b1f14; --panel:rgba(239,250,241,.06);
--ink:#effaf1; --ink-2:#9fc0a9; --ink-3:#7a9a84; --line:rgba(239,250,241,.14);
--accent:#b8f35a; --accent-2:#ffb53d; --ok:#b8f35a; --bad:#ff5a3c;
--f-disp:'Syne'; --f-text:'Manrope'; --f-mono:'Manrope'; --radius:28px;
```
- **Signature**: two soft radial glows (accent top-right, danger bottom-left), `h1` 150 px / `.big` 220 px Syne 800 with tight tracking, animated bars (`width:var(--w)` transition), count-up numbers, quote cards, a funnel, "big statement left, picture right".
- **Fits**: startup/innovation competitions, social-impact pitches, student projects with a product.

#### D · Futuristic HUD

Command-centre interface: deep space, cyan light, data readouts. Eye-catching without being purple-gradient slop.
```css
/* fonts: Chakra+Petch:wght@500;600;700 & JetBrains+Mono:wght@400;600 */
--stage-bg:#020409; --bg:#05080F; --panel:rgba(0,229,255,.05);
--ink:#E6FBFF; --ink-2:#8FB8C4; --ink-3:#4F7380; --line:rgba(0,229,255,.28);
--accent:#00E5FF; --accent-2:#FF3DCB; --ok:#7CFF6B; --bad:#FF4D4D;
--f-disp:'Chakra Petch'; --f-text:'Chakra Petch'; --f-mono:'JetBrains Mono'; --radius:2px;
```
- **Signature**: corner brackets on panels (`::before/::after` L-shapes), a hex or dot grid at 6 % opacity, a horizontal scanline gradient, mono readouts (`SYS 04 · LATENCY 12 ms`), thin glowing rules (`box-shadow:0 0 24px var(--accent)` used once per slide).
- **Motion**: text scramble on titles (GSAP ScrambleText or a 20-line JS), sweep line across the stage on slide enter, numbers ticking.
- **Fits**: AI demos, gaming, defence/space, hackathon finals. Avoid for medical, legal or very formal juries.

#### E · Keynote Minimal ("Apple-style")

Black stage, one thought per slide, very large type, a single gradient word, the product as hero.
```css
/* fonts: Inter+Tight:wght@400;500;600;700;800 (SF Pro is not licensed for web use; Inter Tight / Geist are the closest free) */
--stage-bg:#000; --bg:#000; --panel:#111113;
--ink:#F5F5F7; --ink-2:#A1A1A6; --ink-3:#6E6E73; --line:rgba(255,255,255,.12);
--accent:#2997FF; --accent-2:#BF5AF2; --ok:#30D158; --bad:#FF453A;
--f-disp:'Inter Tight'; --f-text:'Inter Tight'; --f-mono:'JetBrains Mono'; --radius:28px;
/* gradient word: background:linear-gradient(90deg,#2997FF,#BF5AF2 60%,#FF375F);-webkit-background-clip:text;color:transparent */
```
- **Signature**: `h1` 160–200 px weight 700, letter-spacing −0.04em, centred; product image on pure black with a soft reflection; spec slides as 3 huge numbers with tiny captions; no borders, no bullets, no footers on hero slides. Light variant: `--bg:#FBFBFD; --ink:#1D1D1F; --ink-2:#6E6E73`.
- **Motion**: slow 1 s fades and gentle scale (0.96 → 1); one hero animation per slide.
- **Fits**: product launches, premium pitches, portfolio reveals, conference keynotes.

#### F · Royal

Black-and-gold or royal navy, serif display, hairline frames. Ceremony and prestige.
```css
/* fonts: Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500 & Montserrat:wght@300;400;500 */
--stage-bg:#070605; --bg:#0E0B08; --panel:rgba(201,164,92,.06);
--ink:#F3EBDD; --ink-2:#CDBFA6; --ink-3:#8E8270; --line:rgba(201,164,92,.45);
--accent:#C9A45C; --accent-2:#7A1F2B; --ok:#9DB87A; --bad:#B4453A;
--f-disp:'Cormorant Garamond'; --f-text:'Montserrat'; --f-mono:'Montserrat'; --radius:0;
/* gold text: background:linear-gradient(180deg,#F1DDA0,#C9A45C 45%,#8C6A2C);-webkit-background-clip:text;color:transparent */
/* navy variant: --bg:#0D1B3E; --stage-bg:#081129; --accent:#D4AF37 */
```
- **Signature**: a double hairline frame (1 px + 1 px, 10 px apart) in gold, small ornaments or a monogram, labels in Montserrat 300 caps with 0.3em tracking, roman numerals for sections, italic serif for quotes, centred symmetrical layouts.
- **Motion**: slow fades (1.2 s), a gold line drawing across under the title. Nothing bouncy.
- **Fits**: galas, awards, luxury brands, heritage, private banking, weddings, institutional anniversaries.

#### G · Design-tool Playful ("Figma-style")

White canvas, bright primaries, stickers, cursors and sticky notes, like a live design file.
```css
/* fonts: Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800 & DM+Sans:wght@400;500;700 */
--stage-bg:#E9E9EC; --bg:#FFFFFF; --panel:#F5F5F7;
--ink:#111111; --ink-2:#4A4A4F; --ink-3:#8A8A90; --line:#E2E2E6;
--accent:#FF5A36; --accent-2:#8B5CF6; --ok:#22C55E; --bad:#EF4444;
--f-disp:'Bricolage Grotesque'; --f-text:'DM Sans'; --f-mono:'DM Mono'; --radius:24px;
/* extra: --sky:#38BDF8; --sun:#FACC15 */
```
- **Signature**: dot-grid canvas background (`radial-gradient(#d9d9de 1.2px,transparent 1.2px) 0 0/28px 28px`), named cursor flags pointing at elements, sticky notes slightly rotated (±2°), selection boxes with blue handles around a key element, rounded component cards.
- **Motion**: springy pop-in (`cubic-bezier(.34,1.56,.64,1)`), a cursor moving to the next point.
- **Fits**: design reviews, UX case studies, workshops, creative agencies, hackathon kick-offs.

#### H · High-tech Dark (modern SaaS / developer)

Near-black, precise 1 px borders, a spotlight glow, bento grids of real product UI.
```css
/* fonts: Geist:wght@400;500;600;700 & Geist+Mono:wght@400;500 */
--stage-bg:#050506; --bg:#08090A; --panel:#111214;
--ink:#EDEDEF; --ink-2:#A0A0A8; --ink-3:#62626B; --line:rgba(255,255,255,.08);
--accent:#4ADE80; --accent-2:#60A5FA; --ok:#4ADE80; --bad:#F87171;
--f-disp:'Geist'; --f-text:'Geist'; --f-mono:'Geist Mono'; --radius:14px;
```
- **Signature**: a radial spotlight from the top (`radial-gradient(800px 400px at 50% -10%,rgba(255,255,255,.08),transparent)`), bento grid (cards of 1×1, 2×1, 1×2), gradient borders on the hero card, code blocks with syntax colour, keyboard-key chips, real screenshots in device frames.
- **Motion**: cards stagger in; one border glow travelling around the hero card.
- **Fits**: AI products, APIs, dev tools, technical startup pitches, engineering all-hands.

#### I · Swiss Minimal-Elegant

International typographic style: white, black, one red, a strict grid. Timeless and calm.
```css
/* fonts: Hanken+Grotesk:wght@400;500;600;700;800 */
--stage-bg:#E8E8E4; --bg:#FAFAF7; --panel:#F0F0EB;
--ink:#111111; --ink-2:#3C3C3C; --ink-3:#8A8A85; --line:#111111;
--accent:#E30613; --accent-2:#111111; --ok:#1B7F3B; --bad:#E30613;
--f-disp:'Hanken Grotesk'; --f-text:'Hanken Grotesk'; --f-mono:'IBM Plex Mono'; --radius:0;
```
- **Signature**: a visible 12-column rhythm, flush-left ragged-right text, huge numerals, rules of 2 px black, red used once per slide, lots of white.
- **Motion**: almost none: clean cuts or 300 ms fades.
- **Fits**: architecture, design schools, strategy, research summaries, juries that dislike decoration.

#### J · Editorial Magazine

A printed feature story: paper, serif headlines, pull quotes, column rules.
```css
/* fonts: Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800 & Instrument+Sans:wght@400;500;600 */
--stage-bg:#DCD5C7; --bg:#F4EFE6; --panel:#EAE3D6;
--ink:#1B1A17; --ink-2:#4B463E; --ink-3:#8C8577; --line:#1B1A17;
--accent:#C2410C; --accent-2:#1E3A5F; --ok:#3F6212; --bad:#B91C1C;
--f-disp:'Fraunces'; --f-text:'Instrument Sans'; --f-mono:'IBM Plex Mono'; --radius:0;
```
- **Signature**: masthead line with issue/date, drop caps, pull quotes at 72 px italic, two- and three-column text with 1 px rules, full-bleed photo with a caption. Warning: cream + serif + rust is a known AI default; use only when the subject is genuinely editorial, and pick accents from the subject.
- **Fits**: storytelling talks, culture, journalism, NGO reports, brand stories.

#### K · Boardroom (consulting / investor content)

Clarity first: action titles, charts, sources, one recommendation.
```css
/* fonts: IBM+Plex+Sans:wght@400;500;600;700 & IBM+Plex+Serif:wght@500;600 & IBM+Plex+Mono:wght@400;500 */
--stage-bg:#DCE1E8; --bg:#FFFFFF; --panel:#F3F5F8;
--ink:#0B2545; --ink-2:#3E4C63; --ink-3:#8592A6; --line:#D5DBE5;
--accent:#13A89E; --accent-2:#0B2545; --ok:#2E7D32; --bad:#C62828;
--f-disp:'IBM Plex Sans'; --f-text:'IBM Plex Sans'; --f-mono:'IBM Plex Mono'; --radius:6px;
```
- **Signature**: a full-sentence action title on every slide, a tracker of the agenda in the top-right, chart + 3 bullet "so what" panel, source line bottom-left, the executive summary first and the recommendation last.
- **Fits**: business reviews, strategy, investor updates, project steering committees, grant applications. Combine with E's look for a "top-tier pitch".

#### L · Friendly Bright ("Canva-style")

Approachable, colourful, photo-and-icon driven, easy for non-designers to edit later.
```css
/* fonts: Outfit:wght@400;600;700;800 & Nunito:wght@400;600;700 */
--stage-bg:#FFE8D6; --bg:#FFF8F1; --panel:#FFFFFF;
--ink:#1F2340; --ink-2:#4B4F6E; --ink-3:#8C8FA8; --line:#F0E2D3;
--accent:#FF6B4A; --accent-2:#4F7CFF; --ok:#2BB673; --bad:#E5484D;
--f-disp:'Outfit'; --f-text:'Nunito'; --f-mono:'Nunito'; --radius:32px;
/* extra fills: --sun:#FFC94A; --mint:#7ED9C3; --lilac:#C9B6FF */
```
- **Signature**: organic blob shapes behind photos (`border-radius:60% 40% 55% 45%/50% 60% 40% 50%`), round photo masks, flat icons (Lucide/Phosphor), coloured cards per topic, a big friendly number per section.
- **Output tip**: users who want "Canva-like" usually want to **edit it themselves** → deliver an **editable PPTX** (see `export.md`) and/or import it into Canva or Google Slides.
- **Fits**: schools, community events, onboarding, nonprofits, social media carousels.

#### M · Organic

```css
/* fonts: Fraunces:wght@500;700 & Manrope:wght@400;500;700 */
--stage-bg:#0A1A12; --bg:#10261C; --panel:rgba(232,239,224,.06);
--ink:#E8EFE0; --ink-2:#AFC2A9; --ink-3:#7A9175; --line:rgba(232,239,224,.16);
--accent:#D9F99D; --accent-2:#F4A261; --ok:#86EFAC; --bad:#F87171; --radius:24px;
```
Leaf/grain texture via SVG noise at 4 %, hand-drawn underline on key words. **Fits** sustainability, health, food, agriculture.

#### N · Brutalist

```css
/* fonts: Archivo+Black & Space+Mono:wght@400;700 */
--stage-bg:#000; --bg:#F2F2F2; --panel:#FFFFFF;
--ink:#000; --ink-2:#222; --ink-3:#666; --line:#000;
--accent:#D4FF00; --accent-2:#FF3B00; --ok:#00C853; --bad:#FF3B00; --radius:0;
```
4 px black borders, hard offset shadows (`8px 8px 0 #000`), giant type touching the edges, marquee strip. **Fits** manifestos, design students, bold opinions.

#### O · Terminal

```css
/* fonts: JetBrains+Mono:wght@400;700 */
--stage-bg:#000; --bg:#0C0C0C; --panel:#121212;
--ink:#D7FFD9; --ink-2:#7FBF85; --ink-3:#4E7A53; --line:rgba(57,255,20,.25);
--accent:#39FF14; --accent-2:#FFB000; --ok:#39FF14; --bad:#FF5555; --radius:0;
```
Prompt line `$ ` before titles, typed text, blinking cursor, ASCII boxes. **Fits** security talks, CLI tools, CTF write-ups.

#### P · Playground (kids)

```css
/* fonts: Fredoka:wght@400;600;700 & Nunito:wght@400;700 */
--stage-bg:#7AD3FF; --bg:#FFFBEA; --panel:#FFFFFF;
--ink:#26215C; --ink-2:#4A4580; --ink-3:#8A86B5; --line:#E9E2C9;
--accent:#FF7A59; --accent-2:#4CC9F0; --ok:#57CC99; --bad:#EF476F; --radius:36px;
```
Thick outlines, bouncy pops, characters/emoji illustrations (one style only), 40 px minimum text. **Fits** primary school, family events.

#### Q · Cinematic (photo-led)

```css
/* fonts: Big+Shoulders+Display:wght@600;800 & Work+Sans:wght@400;500 */
--stage-bg:#000; --bg:#0A0A0A; --panel:rgba(0,0,0,.45);
--ink:#FFFFFF; --ink-2:rgba(255,255,255,.78); --ink-3:rgba(255,255,255,.55); --line:rgba(255,255,255,.25);
--accent:#FFB800; --accent-2:#FF5A1F; --ok:#7CFC9A; --bad:#FF4D4D; --radius:0;
```
Full-bleed photos with a bottom gradient (`linear-gradient(transparent 40%,rgba(0,0,0,.85))`), condensed uppercase titles, slow Ken Burns zoom (scale 1 → 1.06 over 8 s). **Fits** travel, documentary, events, real-estate, sports.

## Style rules that apply to every recipe

- **One lead accent** per deck, used for ≤ 10 % of the pixels. A second accent only for meaning (warning, comparison).
- **Two font families maximum** (+ mono). Display weight 600–800 with negative tracking; body 400–500.
- **Sizes at 1920×1080**: title slide 104–200 px · slide title 56–72 px · lead 34–40 px · body 28–32 px · captions/labels ≥ 20 px. Never below 18 px.
- **Safe area**: 104 px top, 128 px sides, 128 px bottom (footer sits at 48 px).
- **Contrast**: body text ≥ 4.5:1 against its ground. Muted ink (`--ink-3`) only for labels.
- **Avoid the generic look**: no purple-to-blue gradient on white, no Inter/Roboto/Arial as display face, no identical 3-card grids on every slide, no stock "AI brain" images, no emoji as icons, no centred text walls, no shadows on everything.
- **Vary the slide patterns**: never use the same layout more than 3 times in a row.

---

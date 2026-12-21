# Deck-type playbooks

Each outline is a starting point: keep the order logic, adjust the count. Pattern names refer to `slide-patterns.md`, recipe letters to `styles.md`.

## Pitch deck (investors, jury, competition) · 10–15 slides · speaker-led

1. **Title**: name, one-line promise, presenter.
2. **Problem**: one painful, specific scene + one big number with source.
3. **Why now**: what changed (tech, regulation, behaviour).
4. **Solution**: the product in one sentence + hero visual.
5. **How it works / demo**: 3 steps or a live demo/QR.
6. **Market**: TAM / SAM / SOM as nested circles or bars, bottom-up math.
7. **Business model**: who pays, how much, unit economics.
8. **Traction / validation**: users, revenue, pilots, survey results, quotes.
9. **Competition**: a 2×2 map or comparison table with an honest position.
10. **Go-to-market**: the first channel and the first 1,000 customers.
11. **Team**: why these people win.
12. **Roadmap / financials**: 3 milestones, 3-year projection.
13. **The ask**: amount, use of funds (bar or donut), milestone it unlocks.
14. **Closing**: repeat the promise + contact + QR.

Look: E Keynote or H High-tech for investors; C Fresh Pitch for competitions. When a jury grades method (school or innovation programmes), add a needs study (evidence, survey), personas, PESTEL and budget slides.

## Academic talk / thesis defence · 20–80 slides · reading-first or mixed

Title (institution logo, supervisor) → Plan → Context → Problem statement / research question → Objectives → State of the art (table) → Method (diagram) → Implementation → Experiments → Results (charts + takeaway) → Discussion / limits → Conclusion & perspectives → References → Thank you / questions → **backup slides** for expected questions.
Look: B Midnight Academic, A Blueprint, I Swiss. Add `data-sec` section footers, sources on every evidence slide, formulas via MathJax (see `slide-patterns.md`). For team talks, split parts between presenters and put their names on the dividers.

## Conference talk / keynote · 20–40 slides · speaker-led

Hook (question, story or surprising number) → the promise → 3 acts each with a divider → a recurring visual device → one "aha" demo → recap → call to action. Many statement and big-number slides, few bullets. Look: E, D, Q, or a bold template.

## Lecture / course / workshop · reading-first

Learning objectives → prerequisite check → concept → worked example → **exercise slide** (timer) → solution (click steps) → common mistakes → summary → quiz. Use click steps heavily, interactive widgets (see `slide-patterns.md`), and a handout PDF.

## Business review / report / steering committee · reading-first

Executive summary first (3 bullets + decision needed) → KPIs (stat tiles) → what went well / what did not → deep dives (chart + so-what) → risks and mitigations → plan → decisions requested → appendix. Look: K Boardroom, I Swiss.

## Product launch / demo day · speaker-led

Tension → reveal (hero, black stage) → 3 headline features (one per slide, video/screenshot) → specs as huge numbers → pricing/availability → one more thing. Look: E Keynote, H High-tech.

## Sales / client proposal

Their situation (in their words) → cost of the problem → our approach → proof (case study, logos, numbers) → offer and pricing options (3 tiers) → timeline → next step. Put the client's logo and colours as accents only.

## Project status / hackathon / school project

Problem → users → solution → architecture diagram → demo → results → what we learned → next steps → team. Diagrams: the optional `diagram-design` or `isogram` skills.

## Portfolio / case study

Cover → role & constraints → problem → process (sketches → wireframes → final) → outcome with metrics → reflection. Look: G, I, J.

## Scroll-story / vision page (not slides)

When the work is read on a phone or shared as a link (a product vision, a north-star page): full-width bands, one `h2` per band written as a sentence ("One number tells us if the product is working."), sticky nav, `IntersectionObserver` reveals, canvas/SVG animations, responsive (`clamp()` is allowed here, unlike slides). Optional companion skills: **design-taste-frontend** and **gsap-scrolltrigger**. Sections: hero → north-star metric → user journey → product UI → features → network/ecosystem → roadmap → principles.

## Other formats

- **Poster / one-pager / cover**: the optional `canvas-design` skill → PNG/PDF.
- **Video pitch / social clip**: build the deck, then Remotion (optional `remotion-best-practices` skill) or screen-record the HTML at 1920×1080.
- **Google Slides**: build PPTX, upload to Drive, open with Google Slides (or use the Slides connector to edit in place).
- **Social carousel (1080×1350)**: same engine, change the stage size to 1080×1350 in CSS and JS.

---

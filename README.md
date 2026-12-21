<div align="center">

# presentation-playbook

**An agent skill that builds designer-grade presentations and pitch decks as HTML slides, with speaker notes, automated visual QA, and PDF/PPTX export.**

Works with Claude Code, Codex, Cursor, Gemini CLI and any model that can read files.

[![License: MIT](https://img.shields.io/badge/license-MIT-0b1c31.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-087BE5.svg)](skills/presentation-playbook/SKILL.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-ffb547.svg)](#install)
[![QA](https://github.com/brahim-chahba/presentation-playbook/actions/workflows/qa.yml/badge.svg)](https://github.com/brahim-chahba/presentation-playbook/actions/workflows/qa.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-3ddc97.svg)](CONTRIBUTING.md)

[Install](#install) · [Examples](#examples) · [How it works](#how-it-works) · [Styles](#17-style-recipes) · [Deck types](#11-deck-types) · [FAQ](#faq)

<img src="docs/images/hero-mosaic.jpg" alt="Eight slides made with presentation-playbook: blueprint explainer, Apple-style product launch, royal gala, futuristic HUD pitch, startup pitch, boardroom review and Figma-style workshop" width="100%">

</div>

## What it is

**presentation-playbook** is an open-source [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) that teaches an AI coding agent to make presentations the way a good designer does. It writes a design brief first, picks a style that fits the subject, outlines with action titles, builds on a tested slide engine, screenshots every slide and fixes what it sees, then exports.

Asking for "a pitch deck" with no method gives you generic slides that change every time. This skill gives you:

- **A repeatable method.** The same 7 steps every time, so quality does not depend on luck.
- **17 style recipes** with exact fonts, colour tokens, background and motion: Apple-style keynote, royal black-and-gold, futuristic HUD, engineering blueprint, Swiss minimal, editorial, Figma-like playful, Canva-like friendly, boardroom consulting and more.
- **11 deck-type outlines**: pitch deck, thesis defence, conference talk, lecture, business review, product launch, sales, and others.
- **A tested starter deck**: fixed 1920×1080 stage, keyboard/click/swipe navigation, speaker notes on **N**, click-by-click reveals, count-ups, bar charts, print-ready CSS.
- **Visual QA built in.** `qa.mjs` screenshots every slide, makes a contact sheet, and flags overflow, clipped text, tiny text and JavaScript errors.
- **Real outputs**: one HTML file to present, a vector PDF handout, and a PowerPoint file with your speaker notes.

## Install

### Claude Code (plugin)

```text
/plugin marketplace add brahim-chahba/presentation-playbook
/plugin install presentation-playbook@presentation-playbook
```

If the first command tries SSH and fails, use the HTTPS URL: `/plugin marketplace add https://github.com/brahim-chahba/presentation-playbook`.

### Any agent (skills CLI)

```bash
npx skills add brahim-chahba/presentation-playbook --skill presentation-playbook
# choose a target agent: --agent claude-code | codex | cursor | gemini-cli ...
```

### Manual

```bash
git clone https://github.com/brahim-chahba/presentation-playbook
cp -r presentation-playbook/skills/presentation-playbook ~/.claude/skills/     # user-wide
# or into .claude/skills/ inside a project
```

### Scripts (QA and export)

```bash
cd ~/.claude/skills/presentation-playbook/scripts && npm install   # Node 18+
```

The scripts use the Chrome or Edge you already have. Otherwise run `npx playwright install chromium`, or set `CHROME=/path/to/chrome`.

### No skill system?

Skills are plain Markdown. Tell any model with file access: *"Read `skills/presentation-playbook/SKILL.md` and follow it."*

## Quick start

Ask in plain words. The skill triggers on presentations, slides, decks and pitches.

```text
Make a 12-slide investor pitch deck for my startup from notes.md. Apple-style keynote look, speaker-led, export PDF and PPTX.
```
```text
Turn thesis.pdf into a 25-minute defence presentation in French, Midnight Academic style, with a speaker guide and likely jury questions.
```
```text
Restyle deck.html in the Royal recipe. Keep the content, run QA and show me the contact sheet.
```
```text
Just do it: a 6-slide workshop kickoff for a design sprint, Figma-like playful style.
```

## Examples

Seven decks built with the skill, one per style. Every company, product and number in them is fictional. Open any of them in a browser: arrow keys to move, **N** for notes, **F** for full screen. Once GitHub Pages is on, they're also live at `https://brahim-chahba.github.io/presentation-playbook/examples/`.

| | | |
|:-:|:-:|:-:|
| [<img src="docs/images/examples/blueprint-transformer.jpg" alt="Blueprint style technical explainer slide" width="100%">](examples/blueprint-transformer/index.html)<br>**Blueprint** · technical explainer | [<img src="docs/images/examples/keynote-launch.jpg" alt="Apple-style keynote minimal product launch slide" width="100%">](examples/keynote-launch/index.html)<br>**Keynote Minimal** · product launch | [<img src="docs/images/examples/royal-gala.jpg" alt="Royal black and gold gala slide" width="100%">](examples/royal-gala/index.html)<br>**Royal** · gala and awards |
| [<img src="docs/images/examples/hud-mission.jpg" alt="Futuristic HUD seed pitch slide with radar" width="100%">](examples/hud-mission/index.html)<br>**Futuristic HUD** · deep-tech pitch | [<img src="docs/images/examples/fresh-pitch.jpg" alt="Fresh green startup pitch slide" width="100%">](examples/fresh-pitch/index.html)<br>**Fresh Pitch** · startup competition | [<img src="docs/images/examples/boardroom-review.jpg" alt="Boardroom consulting style business review slide" width="100%">](examples/boardroom-review/index.html)<br>**Boardroom** · quarterly review |
| [<img src="docs/images/examples/playful-workshop.jpg" alt="Figma-like playful workshop slide with sticky notes" width="100%">](examples/playful-workshop/index.html)<br>**Design-tool Playful** · workshop | | |

<details>
<summary>See every slide of every example</summary>

**Blueprint** · ![Blueprint contact sheet](docs/images/examples/blueprint-transformer-sheet.jpg)
**Keynote Minimal** · ![Keynote contact sheet](docs/images/examples/keynote-launch-sheet.jpg)
**Royal** · ![Royal contact sheet](docs/images/examples/royal-gala-sheet.jpg)
**Futuristic HUD** · ![HUD contact sheet](docs/images/examples/hud-mission-sheet.jpg)
**Fresh Pitch** · ![Fresh Pitch contact sheet](docs/images/examples/fresh-pitch-sheet.jpg)
**Boardroom** · ![Boardroom contact sheet](docs/images/examples/boardroom-review-sheet.jpg)
**Design-tool Playful** · ![Playful contact sheet](docs/images/examples/playful-workshop-sheet.jpg)

</details>

## How it works

<img src="docs/images/workflow.png" alt="Workflow: brief, design brief, style, outline, build, QA, export; QA loops back into build until every slide passes" width="100%">

1. **Brief.** Eight questions in one message: type, audience, delivery, length, content, style words, assets, outputs. Say "just do it" and it uses sensible defaults and tells you what it assumed.
2. **Design brief.** Six lines (voice, idea, picture, colour, type, layout) written into the deck. They lock the style for every slide and every later session.
3. **Style.** Your words ("royal", "Apple-style", "futuristic") map to a recipe. If you're not sure, you get three one-slide previews to pick from.
4. **Outline.** Every title is a takeaway sentence, with one idea and a time budget per slide.
5. **Build.** The tested starter deck, recipe tokens, slide patterns and speaker notes.
6. **QA.** Every slide is screenshotted and checked automatically. The agent looks at the contact sheet, fixes problems and repeats until the deck is clean.
7. **Export.** HTML master, vector PDF, PPTX with notes, and a speaker guide with likely questions.

## What's inside

<img src="docs/images/capabilities.png" alt="Inputs (notes, brand assets, existing deck) go into SKILL.md, which reads the reference library and builds from the starter deck and scripts into an HTML deck, PDF and PPTX, and a speaker guide" width="100%">

```
skills/presentation-playbook/
├── SKILL.md                    # the router: rules + 7-step workflow (loaded first)
├── references/                 # loaded only when a step needs them
│   ├── workflow.md             # brief, design brief, outline, QA loop, copywriting, lessons
│   ├── styles.md               # 17 recipes + "your words → recipe" table
│   ├── deck-types.md           # 11 outlines: pitch, defence, keynote, review, ...
│   ├── slide-patterns.md       # 19 slide patterns + charts, count-ups, formulas, interactivity
│   ├── export.md               # HTML, PDF, PPTX (pixel-perfect or editable), Google Slides, hosting
│   ├── checklist.md            # final hand-over checklist
│   └── companion-skills.md     # optional skills that add depth
├── assets/starter-deck.html    # tested 1920×1080 slide engine with sample slides
└── scripts/
    ├── qa.mjs                  # screenshots + contact sheet + overflow/clipping/tiny-text/JS checks
    ├── export-pdf.mjs          # vector PDF, one page per slide
    ├── pptx-from-shots.mjs     # PPTX with speaker notes
    ├── tex2svg.mjs             # LaTeX formulas → inline SVG at build time
    └── browser.mjs             # finds Chrome/Edge/Chromium on Linux, macOS, Windows
```

The skill uses progressive disclosure: the agent reads the short `SKILL.md` first and opens each reference only when it needs it, which keeps context small and results consistent.

## 17 style recipes

<img src="docs/images/style-map.png" alt="Style map: recipes placed from calm to bold and from light to dark" width="100%">

| Say this | Recipe | Good for |
|---|---|---|
| "technical", "engineering", "blueprint" | **A · Blueprint** | explainers, AI/ML, architecture, science |
| "academic", "thesis", "defence" | **B · Midnight Academic** | defences, seminars, long reading decks |
| "startup pitch", "energetic", "impact" | **C · Fresh Pitch** | competitions, social impact, student startups |
| "futuristic", "sci-fi", "eye-catching" | **D · Futuristic HUD** | AI demos, space, gaming, hackathons |
| "Apple style", "keynote", "premium minimal" | **E · Keynote Minimal** | product launches, premium pitches |
| "royal", "luxury", "gala" | **F · Royal** | awards, ceremonies, luxury, heritage |
| "Figma style", "creative", "workshop" | **G · Design-tool Playful** | design reviews, sprints, agencies |
| "high tech", "SaaS", "developer" | **H · High-tech Dark** | dev tools, APIs, AI products |
| "minimal elegant", "Swiss" | **I · Swiss Minimal** | architecture, strategy, research |
| "magazine", "editorial", "storytelling" | **J · Editorial** | culture, NGOs, brand stories |
| "consulting", "board", "top-tier pitch content" | **K · Boardroom** | business reviews, investor updates |
| "Canva style", "friendly", "easy to edit" | **L · Friendly Bright** | schools, community, onboarding |
| "sustainability", "nature" | **M · Organic** | climate, food, health |
| "bold", "raw", "loud" | **N · Brutalist** | manifestos, design students |
| "hacker", "terminal" | **O · Terminal** | security, CLI tools |
| "kids", "fun lesson" | **P · Playground** | primary school, family events |
| "photo-led", "cinematic" | **Q · Cinematic** | travel, events, documentary |

"Apple-style", "Figma-like" and "Canva-like" describe a visual register: type scale, spacing and palette logic. The skill never uses their logos, trademarks or licensed fonts.

## 11 deck types

Pitch deck (investors, jury, competition) · Academic talk and thesis defence · Conference keynote · Lecture and workshop · Business review and steering committee · Product launch and demo day · Sales and client proposal · Project status and hackathon · Portfolio and case study · Scroll-story vision page · Posters, video pitches, Google Slides and social carousels.

Each comes with a slide-by-slide outline, a recommended density and matching recipes. See [deck-types.md](skills/presentation-playbook/references/deck-types.md).

## Scripts

```bash
node scripts/qa.mjs deck.html qa-shots                       # screenshots, contact sheet, layout checks (exit 1 on issues)
node scripts/export-pdf.mjs deck.html deck.pdf               # vector PDF, 1 page per slide
node scripts/pptx-from-shots.mjs deck.html qa-shots deck.pptx  # PPTX + speaker notes
node scripts/tex2svg.mjs deck.src.html deck.html             # pre-render <tex> formulas
```

## Plain prompt vs. presentation-playbook

| | Plain "make me slides" | presentation-playbook |
|---|---|---|
| Style | Different every time, often generic | A named recipe, locked by a design brief |
| Layout | Reflows and overflows on other screens | Fixed 16:9 stage, identical everywhere |
| Quality check | None | Every slide screenshotted, checked and looked at |
| Speaker support | Rarely | Notes, timings, speaker guide, likely questions |
| Outputs | One format | HTML, PDF, PPTX with notes |
| Consistency across sessions | Lost | Brief + tokens let any session continue the deck |

## FAQ

**How do I make a pitch deck with Claude Code?**
Install the plugin (see [Install](#install)), then ask: *"Make a 12-slide investor pitch deck from notes.md, Keynote Minimal style, export PDF and PPTX."* The skill follows the pitch-deck outline (problem, why now, solution, market, model, traction, competition, team, ask) and checks every slide before it hands the deck over.

**Can it export to PowerPoint or Google Slides?**
Yes. `pptx-from-shots.mjs` makes a PPTX that looks exactly like the HTML and keeps your speaker notes. If you need to edit the text afterwards, use the editable route in [export.md](skills/presentation-playbook/references/export.md), then import the PPTX into Google Slides or Canva.

**Does it work without Claude?**
Yes. It's a standard Agent Skill (a folder with `SKILL.md`), so Codex, Cursor, Gemini CLI and other agents can use it through the `skills` CLI. Any model with file access can just read `SKILL.md`.

**Can it make Apple-style, luxury or futuristic slides?**
Yes. Those are recipes E (Keynote Minimal), F (Royal) and D (Futuristic HUD). Each has an example deck in [examples/](examples/).

**How is it different from frontend-slides, Slidev, reveal.js or Marp?**
Slidev, reveal.js and Marp are presentation frameworks that you write by hand. frontend-slides is an excellent agent skill for HTML decks and their visual style. presentation-playbook adds the parts around the design: a brief and outline method, deck-type playbooks, copywriting rules, an automated screenshot QA loop, and PDF and PPTX export with notes. It works with frontend-slides when both are installed.

**Do I need internet access?**
Only for Google Fonts. For an offline venue, install the fonts on the presenting machine or present the exported PDF.

**Is it free?**
Yes, MIT licensed.

## Roadmap

- Editable PPTX export that maps the starter's slide patterns to native shapes
- More recipes (Bauhaus, medical conference, government), and an RTL/Arabic-ready recipe
- A presenter view with a timer and the next slide
- Optional live-poll and QR patterns

Ideas and votes are welcome in [issues](https://github.com/brahim-chahba/presentation-playbook/issues).

## Contributing

New recipes, deck types and example decks are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md). Every deck must pass `qa.mjs`, and example content must be fictional.

## Acknowledgements

Built on ideas from [frontend-slides](https://github.com/zarazhangrui/frontend-slides) (the fixed-stage approach and style discovery), [Anthropic's skills](https://github.com/anthropics/skills) (the Agent Skills format and document skills), and [diagram-design](https://github.com/cathrynlavery/diagram-design) (the README diagrams). Fonts are from [Google Fonts](https://fonts.google.com) under the SIL Open Font License.

## License

[MIT](LICENSE) © brahim-chahba

<sub>Keywords: AI presentation generator, Claude Code skill, agent skill, HTML slides, slide deck, pitch deck template, investor deck, keynote, thesis defence slides, PowerPoint export, PPTX, PDF slides, presentation design system.</sub>

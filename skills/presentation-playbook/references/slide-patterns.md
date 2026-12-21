# Slide patterns and techniques

Use these names in the outline. `assets/starter-deck.html` contains working examples of the starred ones.

| Pattern | Layout | Use when |
|---|---|---|
| ★ Title | kicker + h1 (2 lines, key word in accent) + lead + names | Opening |
| ★ Agenda | 3–5 tall numbered cards | Long talks |
| ★ Divider | huge section number + question | Between parts |
| ★ Big number | 220–300 px figure left, meaning right, source, takeaway | One striking fact |
| Statement | one sentence at 96–120 px, nothing else | Turning points, quotes |
| ★ Diagram + steps | SVG left (drawing in), click-step list right | Mechanisms, processes |
| ★ Table | mono headers, 3–5 rows, takeaway line | Comparisons |
| Two columns vs | left "before / human / them", right "after / AI / us" | Contrasts |
| Timeline | horizontal line with dated nodes, click to advance | History, roadmap |
| Staircase / levels | rising blocks (e.g. narrow → general → super AI) | Maturity levels |
| Chart + so-what | chart 60 % width, 3 insights right | Data |
| Stat tiles | 3–4 KPI tiles with delta and sparkline | Dashboards, traction |
| Quote cards | 3 quotes with name/role | Social proof, user research |
| Funnel / nested | stacked bars or circles | Market size, conversion |
| 2×2 matrix | axes + positioned logos/dots | Competition, prioritisation |
| Puzzle / interactive | grid or widget the audience solves (number sequence, pattern puzzle) | Engagement |
| Live / QR | QR + URL + instructions, big | Polls, games, demos |
| Team | photos in one shape, name, role, one credential | Pitch |
| ★ Closing | callback to the opening question + thanks | End |

---

### Entrance, click steps and line drawing

Already wired in the starter deck:
```html
<h2 class="reveal">Appears first</h2>
<p class="reveal" style="--d:2">Appears 240 ms later</p>
<li data-step="1">Shows on click 1</li>
<li data-step="2" data-until="4">Shows on click 2, hides on click 4</li>
<path class="draw" pathLength="1" d="M0 0 H400" style="--d:3"/>
```

### Charts

- **Small, static, on-brand**: hand-written SVG bars (`<rect>` heights from data), fully token-coloured. Best for 3–8 values.
- **Many points / axes**: Chart.js from a CDN, colours read from CSS variables: `getComputedStyle(document.documentElement).getPropertyValue('--accent')`. Initialise when the slide becomes active (animation plays on arrival).
- Rules: one highlighted series in `--accent`, others in `--ink-3`; direct labels instead of legends; start bars at zero; source line under the chart.

### Count-up numbers

Built into the starter deck: `<b data-count="38" data-suffix="%">38%</b>`. The snippet below is for decks that do not use the starter engine.

```js
// <b class="count" data-to="38" data-suffix="%">0</b>; call countUp(slide) when a slide becomes active
function countUp(slide){slide.querySelectorAll('.count').forEach(el=>{const to=+el.dataset.to,s=el.dataset.suffix||'',t0=performance.now(),d=1400;
  const f=t=>{const k=Math.min(1,(t-t0)/d),e=1-Math.pow(1-k,3);el.textContent=Math.round(to*e).toLocaleString()+s;if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f);});}
```
Hook it into `Deck.go()` after `s.classList.add('active')`. Write the final number in the HTML too, so PDF/print shows it.

### Formulas (pre-rendered, no runtime dependency)

Write `<tex>θ \leftarrow θ - η \nabla L</tex>` (inline) or `<tex block>...</tex>` in the source, then replace them with MathJax SVG at build time:
```bash
cd scripts && npm i mathjax-full@3 && node tex2svg.mjs ../deck.src.html ../deck.html
```
Never depend on a MathJax CDN during the talk.

### Interactivity and live audience

- Grids/puzzles built from data attributes (e.g. `<div class="grid" data-grid="0120|0000">` turned into coloured cells by a few lines of JS).
- Add `data-interactive` to any element that must receive clicks without advancing the slide.
- Live games/polls: QR on the slide pointing to a small web app. Never hard-code a temporary tunnel URL in the deck (it changes on every restart); show the QR from the app's projector page or use a stable domain.

### Backgrounds with atmosphere (pick one per deck)

Grid (A/B), radial glows (C/H), dot canvas (G), noise grain (`<svg><filter><feTurbulence baseFrequency=".8"/>` at 4 % opacity), hex/scanlines (D), full-bleed photo with gradient (Q), generative art (optional `algorithmic-art` skill), Vanta.js 3D background (optional `lightweight-3d-effects` skill, title slide only).

### Images and icons

- Inspect every image before using it; crop with `object-fit:cover`; one image treatment per deck (all rounded, or all full-bleed, or all framed).
- Icons from one family only (Lucide, Phosphor, Tabler) at one stroke width, coloured with `currentColor`.
- Logos: transparent PNG/SVG; on dark grounds use the white version or a light pill behind it.
- Keep assets in the deck folder with relative paths; for a single portable file, inline small images as base64.

---

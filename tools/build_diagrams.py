"""README diagrams in the diagram-design "blueprint" skin: docs/diagrams/*.html.

Run: python3 tools/build_diagrams.py && node tools/render-diagrams.mjs
"""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[1] / 'docs' / 'diagrams'
OUT.mkdir(parents=True, exist_ok=True)

PAPER, PAPER2, INK, MUTED, SOFT = '#f4f7fb', '#e8eef5', '#1a2744', '#3d4f72', '#4a6285'
RULE, RULE_SOLID, ACC, ACC_T = 'rgba(26,39,68,0.12)', '#b7c3d4', '#1b4f9c', 'rgba(27,79,156,0.08)'
SANS, MONO = "'Geist', system-ui, sans-serif", "'Geist Mono', ui-monospace, monospace"

def page(slug, eyebrow, h1, vb_w, svg):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{h1}</title>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{ --color-paper: {PAPER}; --color-ink: {INK}; --color-muted: {MUTED}; --color-accent: {ACC};
      --font-sans: 'Geist', system-ui, sans-serif; --font-mono: 'Geist Mono', ui-monospace, monospace; }}
    body {{ font-family: var(--font-sans); background: var(--color-paper); color: var(--color-ink); min-height: 100vh;
      display: flex; align-items: center; justify-content: center; padding: 3rem 2rem; }}
    .frame {{ max-width: {vb_w + 40}px; width: 100%; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    .eyebrow {{ font-family: var(--font-mono); font-size: 0.66rem; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: var(--color-muted); margin-bottom: 0.5rem; }}
    h1 {{ font-family: var(--font-sans); font-size: clamp(1.5rem, 2.4vw + 0.75rem, 1.75rem); font-weight: 400; letter-spacing: -0.02em; line-height: 1.15; margin-bottom: 1.5rem; }}
    svg {{ width: 100%; min-width: {vb_w}px; display: block; }}
    @media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
  </style>
</head>
<body>
  <div class="frame">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <div class="diagram-container">
{svg}
    </div>
  </div>
</body>
</html>
'''

def bg():
    return f'''      <defs>
        <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.9" fill="rgba(26,39,68,0.10)"/></pattern>
        <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
        <marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACC}"/></marker>
      </defs>
      <rect width="100%" height="100%" fill="{PAPER}"/>
      <rect width="100%" height="100%" fill="url(#dots)" opacity="0.55"/>'''

# ------------------------------------------------------------------ 1. workflow (steps)
ICONS = {
 'users': '<path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0"/><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/><path d="M21 21v-2a4 4 0 0 0 -3 -3.85"/>',
 'lock': '<path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6"/><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0"/><path d="M8 11v-4a4 4 0 1 1 8 0v4"/>',
 'desktop': '<path d="M3 5a1 1 0 0 1 1 -1h16a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-16a1 1 0 0 1 -1 -1v-10"/><path d="M7 20h10"/><path d="M9 16v4"/><path d="M15 16v4"/>',
 'log': '<path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2"/><path d="M9 9l1 0"/><path d="M9 13l6 0"/><path d="M9 17l6 0"/>',
 'terminal': '<path d="M5 7l5 5l-5 5"/><path d="M12 19l7 0"/>',
 'search': '<path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/><path d="M21 21l-6 -6"/>',
 'request': '<path d="M5 12l14 0"/><path d="M13 18l6 -6"/><path d="M13 6l6 6"/>',
}
STEPS = [
 ('brief', 'Brief', 'users', 'Eight questions at once', 'or sensible defaults'),
 ('design', 'Design brief', 'lock', 'Six lines lock the style', 'before slide one'),
 ('style', 'Style', 'desktop', 'One of 17 recipes', 'or three previews'),
 ('outline', 'Outline', 'log', 'Action titles, one idea', 'per slide, timed'),
 ('build', 'Build', 'terminal', 'Starter deck, tokens,', 'patterns, notes'),
 ('qa', 'QA', 'search', 'Screenshot every slide,', 'fix, repeat until clean'),
 ('export', 'Export', 'request', 'HTML, PDF, PPTX', 'and a speaker guide'),
]
FOCAL = 'qa'
n = len(STEPS); W = 1280; stage_w = min(224, 4 * ((W - 160) // (4 * n))); start = (W - n * stage_w) // 2
rails, nums, meds, icons, copy = [], [], [], [], []
for i, (key, title, icon, d1, d2) in enumerate(STEPS):
    x = start + i * stage_w; cx = x + stage_w // 2; f = key == FOCAL
    fill = ACC_T if f else ('rgba(26,39,68,0.05)' if i % 2 == 0 else 'rgba(26,39,68,0.09)')
    rails.append(f'<rect x="{x}" y="140" width="{stage_w}" height="48" fill="{fill}" data-role="rail" data-step="{key}" data-index="{i+1}"' + (' data-focal="true"' if f else '') + '/>')
    if f:
        rails.append(f'<line x1="{x}" y1="140" x2="{x+stage_w}" y2="140" stroke="{ACC}" stroke-width="1"/><line x1="{x}" y1="188" x2="{x+stage_w}" y2="188" stroke="{ACC}" stroke-width="1"/>')
    nums.append(f'<text x="{cx}" y="64" fill="{ACC if f else MUTED}" data-role="number" data-step="{key}">{i+1:02d}</text><line x1="{cx}" y1="84" x2="{cx}" y2="120" stroke="{ACC if f else RULE_SOLID}"/>')
    if f:
        meds.append(f'<circle cx="{cx}" cy="164" r="36" fill="{PAPER}" stroke="none"/><circle cx="{cx}" cy="164" r="36" fill="{ACC_T}" stroke="{ACC}" data-role="medallion" data-step="{key}" data-focal="true"/>')
    else:
        meds.append(f'<circle cx="{cx}" cy="164" r="36" stroke="{INK}" data-role="medallion" data-step="{key}"/>')
    icons.append(f'<g transform="translate({cx-12} 152)"' + (f' stroke="{ACC}"' if f else '') + f'>{ICONS[icon]}</g>')
    copy.append(f'<text x="{cx}" y="260" fill="{ACC if f else INK}" font-size="12" font-weight="600">{title}</text>'
                f'<text x="{cx}" y="288" fill="{MUTED}" font-size="9" font-family="{MONO}">{d1}</text>'
                f'<text x="{cx}" y="308" fill="{MUTED}" font-size="9" font-family="{MONO}">{d2}</text>')
svg1 = f'''      <svg viewBox="0 0 1280 448" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="workflow-title workflow-desc">
      <title id="workflow-title">How presentation-playbook builds a deck</title>
      <desc id="workflow-desc">Seven ordered stages from brief, design brief, style and outline through build and a focal QA stage to export.</desc>
{bg()}
      <g aria-hidden="true">
        {chr(10).join('        ' + r for r in rails).strip()}
      </g>
      <g font-family="{MONO}" font-size="8" font-weight="600" letter-spacing="0.14em" text-anchor="middle">
        {chr(10).join('        ' + r for r in nums).strip()}
      </g>
      <g aria-hidden="true" fill="{PAPER}" stroke-width="1">
        {chr(10).join('        ' + r for r in meds).strip()}
      </g>
      <g aria-hidden="true" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        {chr(10).join('        ' + r for r in icons).strip()}
      </g>
      <g font-family="{SANS}" text-anchor="middle">
        {chr(10).join('        ' + r for r in copy).strip()}
      </g>
      <line x1="40" y1="376" x2="1240" y2="376" stroke="{RULE}" stroke-width="0.8"/>
      <text x="40" y="396" fill="{MUTED}" font-size="8" font-family="{MONO}" letter-spacing="0.18em">LEGEND</text>
      <circle cx="52" cy="416" r="8" fill="{PAPER}" stroke="{INK}"/><text x="68" y="420" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Stage</text>
      <circle cx="148" cy="416" r="8" fill="{ACC_T}" stroke="{ACC}"/><text x="164" y="420" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Focal stage</text>
      <text x="284" y="420" fill="{MUTED}" font-size="8.5" font-family="{SANS}" font-style="italic">QA loops back into Build until every slide passes.</text>
      </svg>'''
(OUT / 'workflow.html').write_text(page('workflow', 'Workflow · presentation-playbook', 'How the skill builds a deck', 1280, svg1))

# ------------------------------------------------------------------ 2. architecture
def node(x, y, w, h, tag, name, sub, kind):
    fill, stroke, tagc, tagstroke = {
        'focal': (ACC_T, ACC, ACC, 'rgba(27,79,156,0.50)'),
        'backend': ('#ffffff', INK, INK, 'rgba(26,39,68,0.40)'),
        'store': ('rgba(26,39,68,0.05)', MUTED, MUTED, 'rgba(61,79,114,0.50)'),
        'input': ('rgba(61,79,114,0.10)', SOFT, SOFT, 'rgba(74,98,133,0.40)'),
    }[kind]
    tw = 8 + 6 * len(tag); cx = x + w // 2; cy = y + h // 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            f'<rect x="{x+8}" y="{y+8}" width="{tw}" height="12" rx="2" fill="transparent" stroke="{tagstroke}" stroke-width="0.8"/>'
            f'<text x="{x+8+tw/2:g}" y="{y+17}" fill="{tagc}" font-size="7" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{tag}</text>'
            f'<text x="{cx}" y="{cy+6}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{name}</text>'
            f'<text x="{cx}" y="{cy+22}" fill="{MUTED}" font-size="9" font-family="{MONO}" text-anchor="middle">{sub}</text>')

def zone(x, y, w, h, label):
    lw = 16 + 7 * len(label)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="rgba(26,39,68,0.02)" stroke="rgba(26,39,68,0.10)" stroke-width="0.8"/>'
            f'<rect x="{x + w//2 - lw//2}" y="{y+4}" width="{lw}" height="12" rx="2" fill="{PAPER}"/>'
            f'<text x="{x + w//2}" y="{y+13}" fill="{SOFT}" font-size="7" font-family="{MONO}" text-anchor="middle" letter-spacing="0.14em">{label}</text>')

def lbl(x, y, text, color=MUTED):
    w = 12 + 6 * len(text)
    return (f'<rect x="{x - w/2:g}" y="{y-9}" width="{w}" height="12" rx="2" fill="{PAPER}"/>'
            f'<text x="{x}" y="{y}" fill="{color}" font-size="8" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{text}</text>')

svg2 = f'''      <svg viewBox="0 0 1000 472" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="capabilities-title capabilities-desc">
      <title id="capabilities-title">What goes in, what the skill holds, what comes out</title>
      <desc id="capabilities-desc">Notes, brand assets or an existing deck enter the SKILL.md router, which reads the reference library and builds from the starter deck and scripts into an HTML deck, PDF and PPTX, and a speaker guide.</desc>
{bg()}
      {zone(40, 96, 200, 296, 'INPUTS')}
      {zone(320, 96, 400, 296, 'SKILL')}
      {zone(780, 96, 200, 296, 'OUTPUTS')}

      <line x1="220" y1="160" x2="340" y2="160" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <line x1="220" y1="240" x2="340" y2="240" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <line x1="220" y1="320" x2="340" y2="320" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <line x1="500" y1="160" x2="560" y2="160" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <line x1="500" y1="320" x2="560" y2="320" stroke="{ACC}" stroke-width="1.4" marker-end="url(#arrow-accent)"/>
      <line x1="700" y1="336" x2="800" y2="336" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <path d="M 700,320 H 742 Q 750,320 750,312 V 248 Q 750,240 758,240 H 800" fill="none" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#arrow)"/>
      <path d="M 700,304 H 722 Q 730,304 730,296 V 168 Q 730,160 738,160 H 800" fill="none" stroke="{ACC}" stroke-width="1.4" marker-end="url(#arrow-accent)"/>

      {lbl(528, 148, 'READS')}
      {lbl(528, 308, 'BUILDS', ACC)}

      {node(60, 128, 160, 64, 'IN', 'Topic or notes', 'md · pdf · brief', 'input')}
      {node(60, 208, 160, 64, 'IN', 'Brand assets', 'logo · colours · photos', 'input')}
      {node(60, 288, 160, 64, 'IN', 'Existing deck', '.pptx · .html', 'input')}
      {node(340, 128, 160, 224, 'CORE', 'SKILL.md', 'workflow · rules', 'focal')}
      {node(560, 128, 140, 64, 'REF', 'Reference library', '17 styles · 11 types', 'store')}
      {node(560, 288, 140, 64, 'KIT', 'Starter + scripts', 'engine · qa · export', 'backend')}
      {node(800, 128, 160, 64, 'OUT', 'HTML deck', 'animated · notes', 'focal')}
      {node(800, 208, 160, 64, 'OUT', 'PDF + PPTX', 'print · venue laptop', 'backend')}
      {node(800, 304, 160, 64, 'OUT', 'Speaker guide', 'script · likely Q&amp;A', 'backend')}

      <line x1="40" y1="412" x2="960" y2="412" stroke="{RULE}" stroke-width="0.8"/>
      <text x="40" y="428" fill="{MUTED}" font-size="8" font-family="{MONO}" letter-spacing="0.18em">LEGEND</text>
      <rect x="40" y="444" width="14" height="10" rx="2" fill="{ACC_T}" stroke="{ACC}" stroke-width="1"/><text x="60" y="452" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Focal: router and master output</text>
      <rect x="236" y="444" width="14" height="10" rx="2" fill="rgba(61,79,114,0.10)" stroke="{SOFT}" stroke-width="1"/><text x="256" y="452" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Input</text>
      <rect x="312" y="444" width="14" height="10" rx="2" fill="rgba(26,39,68,0.05)" stroke="{MUTED}" stroke-width="1"/><text x="332" y="452" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Reference (read on demand)</text>
      <rect x="480" y="444" width="14" height="10" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="1"/><text x="500" y="452" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Code and files</text>
      <line x1="600" y1="450" x2="628" y2="450" stroke="{ACC}" stroke-width="1.4" marker-end="url(#arrow-accent)"/><text x="636" y="452" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Main path</text>
      </svg>'''
(OUT / 'capabilities.html').write_text(page('capabilities', 'Architecture · presentation-playbook', 'Inputs, skill, outputs', 1000, svg2))

# ------------------------------------------------------------------ 3. style map (quadrant)
ITEMS = [  # name, x(calm->bold), y(light->dark) in 0..1
 ('Swiss Minimal', .10, .14), ('Boardroom', .22, .30), ('Editorial', .36, .20),
 ('Friendly Bright', .62, .12), ('Design-tool Playful', .76, .30), ('Brutalist', .90, .18),
 ('Royal', .06, .64), ('Midnight Academic', .18, .80), ('Keynote Minimal', .30, .94),
 ('Blueprint', .58, .66), ('Fresh Pitch', .72, .80), ('Futuristic HUD', .88, .92),
]
X0, X1, Y0, Y1 = 120, 880, 400, 80   # plot box: x left->right, y bottom(light)->top(dark)
pts = []
for name, fx, fy in ITEMS:
    x = round(X0 + 20 + fx * (X1 - X0 - 40)); y = round(Y0 - 16 - fy * (Y0 - Y1 - 32))
    f = name == 'Blueprint'
    anchor, tx = ('end', x - 10) if fx > .8 else ('start', x + 10)
    pts.append(f'<circle cx="{x}" cy="{y}" r="{6 if f else 4}" fill="{ACC if f else INK}"/>'
               f'<text x="{tx}" y="{y+4}" fill="{INK if f else MUTED}" font-size="11"' + (' font-weight="600"' if f else '') +
               f' font-family="{SANS}" text-anchor="{anchor}">{name}</text>')
svg3 = f'''      <svg viewBox="0 0 1000 496" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="stylemap-title stylemap-desc">
      <title id="stylemap-title">Style recipes by tone and ground</title>
      <desc id="stylemap-desc">Twelve of the seventeen style recipes placed from calm to bold and from light to dark grounds, with Blueprint as the flagship.</desc>
{bg()}
      <defs>
        <marker id="axis" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{INK}"/></marker>
      </defs>
      <line x1="{X0}" y1="240" x2="{X1}" y2="240" stroke="rgba(26,39,68,0.45)" stroke-width="1" marker-end="url(#axis)"/>
      <line x1="500" y1="{Y0}" x2="500" y2="{Y1}" stroke="rgba(26,39,68,0.45)" stroke-width="1" marker-end="url(#axis)"/>
      <text x="{X1+12}" y="243" fill="{INK}" font-size="9" font-family="{MONO}" letter-spacing="0.18em">BOLD</text>
      <text x="{X0-12}" y="243" fill="{INK}" font-size="9" font-family="{MONO}" letter-spacing="0.18em" text-anchor="end">CALM</text>
      <text x="500" y="{Y1-12}" fill="{INK}" font-size="9" font-family="{MONO}" letter-spacing="0.18em" text-anchor="middle">DARK</text>
      <text x="500" y="{Y0+20}" fill="{INK}" font-size="9" font-family="{MONO}" letter-spacing="0.18em" text-anchor="middle">LIGHT</text>
      {chr(10).join('      ' + p for p in pts).strip()}
      <line x1="40" y1="436" x2="960" y2="436" stroke="{RULE}" stroke-width="0.8"/>
      <text x="40" y="452" fill="{MUTED}" font-size="8" font-family="{MONO}" letter-spacing="0.18em">LEGEND</text>
      <circle cx="46" cy="472" r="6" fill="{ACC}"/><text x="58" y="475" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Flagship recipe</text>
      <circle cx="160" cy="472" r="4" fill="{INK}"/><text x="170" y="475" fill="{MUTED}" font-size="8.5" font-family="{SANS}">Recipe</text>
      <text x="240" y="475" fill="{MUTED}" font-size="8.5" font-family="{SANS}" font-style="italic">Five more (High-tech Dark, Organic, Terminal, Playground, Cinematic) are in references/styles.md.</text>
      </svg>'''
(OUT / 'style-map.html').write_text(page('style-map', 'Quadrant · presentation-playbook', 'Seventeen style recipes, mapped', 1000, svg3))
print('ok')

"""Generate examples/*/index.html from the starter deck: shared engine, per-example tokens, CSS and slides.

Run from anywhere:  python3 tools/build_examples.py [slug ...]
Then QA each deck:  node skills/presentation-playbook/scripts/qa.mjs examples/<slug>/index.html
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
STARTER = (ROOT / 'skills/presentation-playbook/assets/starter-deck.html').read_text()

def gf(*fams):
    return 'https://fonts.googleapis.com/css2?' + '&'.join('family=' + f for f in fams) + '&display=swap'

EX = {}

# ---------------------------------------------------------------- 1. Blueprint
EX['blueprint-transformer'] = dict(
title='How a transformer reads a sentence',
fonts=gf('Space+Grotesk:wght@400;500;600;700', 'IBM+Plex+Mono:wght@400;500;600'),
brief='''VOICE   technical explainer for a class, speaker-led, 6 slides
   IDEA    a language model reads by relating every token to every other token
   PICTURE engineering drawing sheet: grid, frame, ruler ticks, lines that draw themselves
   COLOUR  blueprint blue ground, white linework, amber for the one thing to look at
   TYPE    Space Grotesk + IBM Plex Mono
   LAYOUT  fixed 1920x1080 stage; statement left, drawing right''',
tokens='''--stage-bg:#054F96; --bg:#087BE5; --panel:rgba(5,79,150,.35);
  --ink:#FFFFFF; --ink-2:#CFF4FF; --ink-3:rgba(255,255,255,.78); --line:rgba(255,255,255,.55);
  --accent:#FFD166; --accent-2:#00BFFF; --ok:#B8FFD9; --bad:#FF4136;
  --f-disp:'Space Grotesk',system-ui,sans-serif; --f-text:'Space Grotesk',system-ui,sans-serif; --f-mono:'IBM Plex Mono',ui-monospace,monospace;
  --radius:4px; --ease:cubic-bezier(.16,1,.3,1);''',
bg='''.slide{
  background-color:var(--bg);
  background-image:
    linear-gradient(rgba(255,255,255,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.12) 1px,transparent 1px),
    linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:120px 120px,120px 120px,24px 24px,24px 24px;
}
.slide::after{content:"";position:absolute;inset:28px;border:1.5px solid rgba(255,255,255,.6);pointer-events:none}
.slide::before{content:"";position:absolute;left:30px;right:30px;top:30px;height:14px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.6) 0 1.5px,transparent 1.5px 24px);pointer-events:none}''',
css='''.kicker{color:var(--ink-2)}
.tok{font:500 26px var(--f-mono);fill:#fff}
.box{fill:rgba(5,79,150,.55);stroke:#fff;stroke-width:2}
.lbl{font:500 20px var(--f-mono);fill:var(--ink-2);letter-spacing:.12em}
.dim{stroke:rgba(255,255,255,.7);stroke-width:1.5;fill:none}
.bar .t i{background:var(--accent)}
.bar:not(:first-child) .t i{background:rgba(255,255,255,.75)}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:40">
  <div class="frame center">
    <div class="grid-2">
      <div style="display:flex;flex-direction:column;gap:36px">
        <div class="kicker reveal">Engineering notes · Sheet 01</div>
        <h1 class="reveal" style="--d:1;font-size:100px">How a transformer<br><span class="accent">reads a sentence.</span></h1>
        <p class="lead reveal" style="--d:2">From raw text to the next word, in five drawn steps.</p>
        <p class="mono reveal" style="--d:3;font-size:22px;color:var(--ink-3)">SCALE 1:1 · REV A · 6 SHEETS</p>
      </div>
      <svg viewBox="0 0 760 560" width="760" height="560" aria-hidden="true">
        <g class="reveal" style="--d:2">
          <rect class="box" x="20" y="380" width="130" height="70"/><text class="tok" x="85" y="424" text-anchor="middle">The</text>
          <rect class="box" x="170" y="380" width="130" height="70"/><text class="tok" x="235" y="424" text-anchor="middle">cat</text>
          <rect class="box" x="320" y="380" width="130" height="70"/><text class="tok" x="385" y="424" text-anchor="middle">sat</text>
          <rect class="box" x="470" y="380" width="130" height="70"/><text class="tok" x="535" y="424" text-anchor="middle">on</text>
          <rect x="620" y="380" width="130" height="70" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-dasharray="8 6"/><text class="tok" x="685" y="424" text-anchor="middle" style="fill:var(--accent)">?</text>
        </g>
        <path class="draw" pathLength="1" style="--d:3" d="M85 380 C 85 220, 685 220, 685 380" stroke="var(--accent)" stroke-width="3" fill="none"/>
        <path class="draw" pathLength="1" style="--d:4" d="M235 380 C 235 270, 685 270, 685 380" stroke="#fff" stroke-width="2" fill="none"/>
        <path class="draw" pathLength="1" style="--d:5" d="M385 380 C 385 310, 685 310, 685 380" stroke="#fff" stroke-width="1.5" fill="none" opacity=".7"/>
        <path class="dim" d="M20 500 H750 M20 488 V512 M750 488 V512"/>
        <text class="lbl" x="385" y="540" text-anchor="middle">CONTEXT WINDOW</text>
        <text class="lbl" x="385" y="200" text-anchor="middle" style="fill:var(--accent)">ATTENTION</text>
      </svg>
    </div>
  </div>
  <aside class="notes"><p>Today we open the box: what happens between typing a sentence and the model writing the next word.</p></aside>
</section>

<section class="slide" aria-label="Pipeline" data-sec="Sheet 02 · Pipeline" data-time="1:30">
  <div class="frame">
    <div class="kicker reveal">Sheet 02</div>
    <h2 class="reveal" style="--d:1">Five stages, one direction</h2>
    <svg viewBox="0 0 1664 300" width="1664" height="300" aria-hidden="true" style="margin-top:30px">
      <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0 0L10 5L0 10z" fill="#fff"/></marker></defs>
      <g class="reveal" style="--d:1">
        <rect class="box" x="0" y="80" width="260" height="130"/><text class="tok" x="130" y="154" text-anchor="middle">Text</text>
        <rect class="box" x="350" y="80" width="260" height="130"/><text class="tok" x="480" y="154" text-anchor="middle">Tokens</text>
        <rect class="box" x="700" y="80" width="260" height="130"/><text class="tok" x="830" y="154" text-anchor="middle">Vectors</text>
        <rect x="1050" y="80" width="260" height="130" fill="rgba(255,209,102,.16)" stroke="var(--accent)" stroke-width="3"/><text class="tok" x="1180" y="154" text-anchor="middle" style="fill:var(--accent)">Attention</text>
        <rect class="box" x="1400" y="80" width="260" height="130"/><text class="tok" x="1530" y="154" text-anchor="middle">Next token</text>
      </g>
      <path class="draw" pathLength="1" style="--d:2" d="M262 145 H346" stroke="#fff" stroke-width="2.5" marker-end="url(#ah)"/>
      <path class="draw" pathLength="1" style="--d:3" d="M612 145 H696" stroke="#fff" stroke-width="2.5" marker-end="url(#ah)"/>
      <path class="draw" pathLength="1" style="--d:4" d="M962 145 H1046" stroke="#fff" stroke-width="2.5" marker-end="url(#ah)"/>
      <path class="draw" pathLength="1" style="--d:5" d="M1312 145 H1396" stroke="#fff" stroke-width="2.5" marker-end="url(#ah)"/>
      <text class="lbl" x="130" y="50" text-anchor="middle">01 INPUT</text><text class="lbl" x="480" y="50" text-anchor="middle">02 SPLIT</text>
      <text class="lbl" x="830" y="50" text-anchor="middle">03 EMBED</text><text class="lbl" x="1180" y="50" text-anchor="middle" style="fill:var(--accent)">04 RELATE</text>
      <text class="lbl" x="1530" y="50" text-anchor="middle">05 PREDICT</text>
    </svg>
    <div class="grid-3" style="margin-top:10px">
      <p data-step="1"><b>Split.</b> Text becomes tokens: words and pieces of words.</p>
      <p data-step="2"><b>Relate.</b> Each token scores every other token for relevance.</p>
      <p data-step="3"><b>Predict.</b> Scores become probabilities for the next token.</p>
    </div>
  </div>
  <aside class="notes"><p>Click three times. Each click explains one of the three stages that matter.</p></aside>
</section>

<section class="slide" aria-label="Attention" data-sec="Sheet 03 · Attention" data-time="1:30">
  <div class="frame">
    <div class="kicker reveal">Sheet 03</div>
    <h2 class="reveal" style="--d:1">Attention decides what <span class="accent">“it”</span> refers to</h2>
    <svg viewBox="0 0 1664 420" width="1664" height="420" aria-hidden="true">
      <path class="draw" pathLength="1" style="--d:2" d="M1130 300 C 1130 60, 245 60, 245 300" stroke="var(--accent)" stroke-width="7" fill="none"/>
      <path class="draw" pathLength="1" style="--d:3" d="M1130 300 C 1130 170, 790 170, 790 300" stroke="#fff" stroke-width="2" fill="none" opacity=".75"/>
      <path class="draw" pathLength="1" style="--d:4" d="M1130 300 C 1130 220, 1460 220, 1460 300" stroke="#fff" stroke-width="2" fill="none" opacity=".75"/>
      <g class="reveal" style="--d:1">
        <text class="tok" x="80" y="350" text-anchor="middle">The</text><text class="tok" x="245" y="350" text-anchor="middle" style="fill:var(--accent);font-weight:600">cat</text>
        <text class="tok" x="400" y="350" text-anchor="middle">sat</text><text class="tok" x="530" y="350" text-anchor="middle">on</text>
        <text class="tok" x="650" y="350" text-anchor="middle">the</text><text class="tok" x="790" y="350" text-anchor="middle">mat</text>
        <text class="tok" x="970" y="350" text-anchor="middle">because</text><text class="tok" x="1130" y="350" text-anchor="middle" style="fill:var(--accent);font-weight:600">it</text>
        <text class="tok" x="1270" y="350" text-anchor="middle">was</text><text class="tok" x="1460" y="350" text-anchor="middle">tired</text>
        <path class="dim" d="M20 384 H1640"/>
      </g>
      <text class="lbl" x="690" y="110" text-anchor="middle" style="fill:var(--accent)">WEIGHT 0.81</text>
    </svg>
    <div class="take reveal" style="--d:5">Each token looks at every other token and weights what matters. The thick line is the strongest link. (Weights are illustrative.)</div>
  </div>
  <aside class="notes"><p>Point at the thick arc. "Tired" only makes sense for a cat, so attention links "it" to "cat".</p></aside>
</section>

<section class="slide" aria-label="Probabilities" data-sec="Sheet 04 · Output" data-time="1:00">
  <div class="frame">
    <div class="kicker reveal">Sheet 04</div>
    <h2 class="reveal" style="--d:1">The model ends with a ranked guess</h2>
    <p class="reveal" style="--d:1">“The cat sat on the ___”</p>
    <div class="bars reveal" style="--d:2;margin-top:20px">
      <div class="bar"><span class="mono">mat</span><div class="t"><i style="--w:62%"></i></div><b data-count="0.62">0.62</b></div>
      <div class="bar"><span class="mono">floor</span><div class="t"><i style="--w:21%"></i></div><b data-count="0.21">0.21</b></div>
      <div class="bar"><span class="mono">sofa</span><div class="t"><i style="--w:9%"></i></div><b data-count="0.09">0.09</b></div>
      <div class="bar"><span class="mono">roof</span><div class="t"><i style="--w:4%"></i></div><b data-count="0.04">0.04</b></div>
    </div>
    <div class="take reveal" style="--d:3">Softmax turns raw scores into probabilities that add up to 1. Illustrative values.</div>
  </div>
  <aside class="notes"><p>The model does not "know" the answer: it ranks candidates and samples one.</p></aside>
</section>

<section class="slide" aria-label="Limits" data-sec="Sheet 05 · Limits" data-time="1:15">
  <div class="frame">
    <div class="kicker reveal">Sheet 05</div>
    <h2 class="reveal" style="--d:1">Plausible is not the same as true</h2>
    <table class="t reveal" style="--d:2">
      <thead><tr><th>Property</th><th>What it gives you</th><th>What it does not guarantee</th></tr></thead>
      <tbody>
        <tr><td>Attention</td><td>Context across the whole input</td><td>That the right link is chosen</td></tr>
        <tr><td>Scale</td><td>Broad knowledge and fluency</td><td>Reliability on new problems</td></tr>
        <tr><td>Sampling</td><td>Varied, natural answers</td><td>The same answer twice</td></tr>
      </tbody>
    </table>
    <div class="take reveal" style="--d:3">Check outputs the way you would check a fast, confident colleague.</div>
  </div>
  <aside class="notes"><p>Bridge to verification techniques in the next talk.</p></aside>
</section>

<section class="slide" aria-label="Closing" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">Sheet 06 · Summary</div>
    <h1 class="reveal" style="--d:1">Split. Relate.<br><span class="accent">Predict. Repeat.</span></h1>
    <p class="lead reveal" style="--d:2">Questions welcome.</p>
  </div>
  <aside class="notes"><p>Recap the loop in four words, then take questions.</p></aside>
</section>''')

# ---------------------------------------------------------------- 2. Keynote minimal
EX['keynote-launch'] = dict(
title='Orbit Pen · Product launch',
fonts=gf('Inter+Tight:wght@400;500;600;700;800', 'JetBrains+Mono:wght@400;500'),
brief='''VOICE   product launch keynote, speaker-led, one thought per slide
   IDEA    paper notes that become searchable, without changing how you write
   PICTURE the product alone on black, with one gradient word per slide
   COLOUR  pure black, soft white ink, a blue-to-pink gradient used once per slide
   TYPE    Inter Tight 700-800, very large, tight tracking
   LAYOUT  centred, nothing on screen that the speaker is not saying''',
tokens='''--stage-bg:#000; --bg:#000; --panel:#111113;
  --ink:#F5F5F7; --ink-2:#A1A1A6; --ink-3:#86868B; --line:rgba(255,255,255,.14);
  --accent:#2997FF; --accent-2:#BF5AF2; --ok:#30D158; --bad:#FF453A;
  --f-disp:'Inter Tight',system-ui,sans-serif; --f-text:'Inter Tight',system-ui,sans-serif; --f-mono:'JetBrains Mono',ui-monospace,monospace;
  --radius:28px; --ease:cubic-bezier(.22,1,.36,1);''',
bg='''.slide{background:#000}''',
css='''.frame.center{align-items:center;text-align:center}
h1{font-weight:800;letter-spacing:-.045em}
h2{font-weight:700;letter-spacing:-.035em;max-width:none}
.grad{background:linear-gradient(90deg,#2997FF,#BF5AF2 55%,#FF375F);-webkit-background-clip:text;background-clip:text;color:transparent}
.reveal{transform:scale(.97);transition-duration:1s}
.slide.in .reveal{transition:opacity 1.1s var(--ease),transform 1.1s var(--ease)}
.pen{position:relative;width:1100px;height:58px;border-radius:29px;transform:rotate(-14deg);margin:70px auto 0;
  background:linear-gradient(180deg,#e8e8ed 0%,#a1a1a6 38%,#3a3a3c 62%,#1c1c1e 100%);box-shadow:0 60px 120px rgba(41,151,255,.25)}
.pen::before{content:"";position:absolute;right:-70px;top:9px;width:80px;height:40px;background:linear-gradient(180deg,#d1d1d6,#636366);clip-path:polygon(0 0,100% 45%,100% 55%,0 100%)}
.pen::after{content:"";position:absolute;left:180px;top:22px;width:110px;height:14px;border-radius:7px;background:#2997FF;box-shadow:0 0 30px #2997FF}
.spec{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;width:100%;margin-top:40px}
.spec b{display:block;font:800 150px/1 var(--f-disp);letter-spacing:-.05em;color:var(--ink)}
.spec>div>span{font-size:30px;color:var(--ink-2)}
.spec b span{font:inherit;color:inherit}
.icon{width:120px;height:120px;stroke:var(--ink);stroke-width:2.5;fill:none;margin:0 auto 24px}''',
slides='''
<section class="slide" aria-label="Introducing" data-time="0:40">
  <div class="frame center">
    <p class="reveal" style="font-size:34px;color:var(--ink-2)">Introducing</p>
    <h1 class="reveal" style="--d:1;font-size:200px">Orbit Pen.</h1>
    <p class="lead reveal" style="--d:2;max-width:none">Write on paper. <span class="grad">Find it everywhere.</span></p>
    <div class="pen reveal" style="--d:4"></div>
  </div>
  <aside class="notes"><p>Pause on the pen. Say nothing for two seconds.</p></aside>
</section>

<section class="slide" aria-label="Statement" data-time="0:30">
  <div class="frame center">
    <h2 class="reveal" style="font-size:120px;line-height:1.02">Every note you write<br><span class="grad">becomes searchable.</span></h2>
  </div>
  <aside class="notes"><p>Paper habits stay the same. The search comes for free.</p></aside>
</section>

<section class="slide" aria-label="Specs" data-time="0:50">
  <div class="frame center">
    <h2 class="reveal" style="font-size:72px">Small numbers. Big difference.</h2>
    <div class="spec">
      <div class="reveal" style="--d:1"><b><span data-count="14">14</span></b><span>days on one charge</span></div>
      <div class="reveal" style="--d:2"><b><span data-count="0.3">0.3</span><small style="font-size:60px"> mm</small></b><span>ink line, any paper</span></div>
      <div class="reveal" style="--d:3"><b class="grad"><span data-count="11">11</span><small style="font-size:60px"> g</small></b><span>lighter than a coin roll</span></div>
    </div>
  </div>
  <aside class="notes"><p>Read the three numbers slowly. They are the whole pitch.</p></aside>
</section>

<section class="slide" aria-label="How it works" data-time="0:50">
  <div class="frame center">
    <h2 class="reveal" style="font-size:72px">Write. Sync. Search.</h2>
    <div class="spec">
      <div class="reveal" style="--d:1"><svg class="icon" viewBox="0 0 48 48"><path d="M10 38l4-12L34 6l8 8-20 20z M14 26l8 8"/></svg><span>Use any notebook you already own.</span></div>
      <div class="reveal" style="--d:2"><svg class="icon" viewBox="0 0 48 48"><path d="M38 20a14 14 0 0 0-26-4 M10 28a14 14 0 0 0 26 4 M12 8v8h8 M36 40v-8h-8"/></svg><span>Pages sync quietly in the background.</span></div>
      <div class="reveal" style="--d:3"><svg class="icon" viewBox="0 0 48 48" style="stroke:var(--accent)"><circle cx="21" cy="21" r="12"/><path d="M30 30l10 10"/></svg><span>Search your handwriting in seconds.</span></div>
    </div>
  </div>
  <aside class="notes"><p>Three verbs. Do the live demo after this slide.</p></aside>
</section>

<section class="slide" aria-label="Price" data-time="0:30">
  <div class="frame center">
    <p class="reveal" style="font-size:34px;color:var(--ink-2)">Orbit Pen</p>
    <h1 class="reveal" style="--d:1;font-size:180px">From <span class="grad">$129.</span></h1>
    <p class="reveal" style="--d:2;font-size:30px">Available spring 2027.</p>
  </div>
  <aside class="notes"><p>Fictional product used to demonstrate the style.</p></aside>
</section>

<section class="slide" aria-label="Closing" data-time="0:20">
  <div class="frame center">
    <h1 class="reveal" style="font-size:160px">Orbit Pen.</h1>
    <p class="mono reveal" style="--d:1;font-size:26px;color:var(--ink-3)">orbitpen.example</p>
  </div>
  <aside class="notes"><p>Thank the audience. Leave this slide up during questions.</p></aside>
</section>''')

# ---------------------------------------------------------------- 3. Royal
EX['royal-gala'] = dict(
title='The Laurel Awards · Gala evening',
fonts=gf('Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500', 'Montserrat:wght@300;400;500'),
brief='''VOICE   ceremony screens for a black-tie awards evening, read from across a hall
   IDEA    quiet excellence, honoured with restraint
   PICTURE double gold hairline frame, laurel ornament, roman numerals
   COLOUR  near-black with warm gold, ivory ink, one oxblood note
   TYPE    Cormorant Garamond display + Montserrat light caps
   LAYOUT  centred and symmetrical, generous margins''',
tokens='''--stage-bg:#070605; --bg:#0E0B08; --panel:rgba(201,164,92,.06);
  --ink:#F3EBDD; --ink-2:#CDBFA6; --ink-3:#A89A82; --line:rgba(201,164,92,.5);
  --accent:#C9A45C; --accent-2:#7A1F2B; --ok:#9DB87A; --bad:#B4453A;
  --f-disp:'Cormorant Garamond',Georgia,serif; --f-text:'Montserrat',system-ui,sans-serif; --f-mono:'Montserrat',system-ui,sans-serif;
  --radius:0px; --ease:cubic-bezier(.25,.8,.25,1);''',
bg='''.slide{background:radial-gradient(1200px 800px at 50% 40%,#1a140d 0%,#0E0B08 60%,#080604 100%)}
.slide::after{content:"";position:absolute;inset:44px;border:1px solid rgba(201,164,92,.55);outline:1px solid rgba(201,164,92,.28);outline-offset:-14px;pointer-events:none}''',
css='''.frame{inset:120px 170px 140px}
.frame.center{align-items:center;text-align:center}
h1,h2{font-weight:600;letter-spacing:0}
.gold{background:linear-gradient(180deg,#F1DDA0 0%,#C9A45C 48%,#8C6A2C 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.kicker{font:400 22px var(--f-text);letter-spacing:.42em;color:var(--accent)}
.it{font:italic 500 46px/1.3 var(--f-disp);color:var(--ink-2)}
.rule{width:420px;height:1px;margin:0 auto}
.prog{width:1200px;margin:30px auto 0;display:grid;gap:26px}
.prog div{display:grid;grid-template-columns:90px 1fr auto;align-items:baseline;gap:24px;font:500 40px var(--f-disp);color:var(--ink)}
.prog i{font:600 34px var(--f-disp);color:var(--accent);font-style:normal}
.prog span{border-bottom:1px dotted rgba(201,164,92,.45);padding-bottom:6px}
.prog em{font:300 26px var(--f-text);letter-spacing:.2em;color:var(--ink-2);font-style:normal}
.card{border:1px solid var(--line);background:rgba(201,164,92,.04);border-radius:0;align-items:center;text-align:center;padding:48px 36px}
.card .n{font:600 40px var(--f-disp);color:var(--accent);letter-spacing:.1em}
.card h3{font:600 52px var(--f-disp);color:var(--ink)}
.ft{color:var(--accent);opacity:.8;left:170px;right:170px;bottom:70px}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">The twelfth annual</div>
    <svg class="reveal" style="--d:1" width="120" height="60" viewBox="0 0 120 60" aria-hidden="true"><g fill="none" stroke="#C9A45C" stroke-width="1.6"><path d="M60 54 C 40 46, 24 30, 20 8 M60 54 C 80 46, 96 30, 100 8"/><path d="M30 34 q-12 -2 -16 -12 q12 0 16 12z M26 24 q-12 -4 -14 -14 q12 2 14 14z M90 34 q12 -2 16 -12 q-12 0 -16 12z M94 24 q12 -4 14 -14 q-12 2 -14 14z"/></g></svg>
    <h1 class="gold reveal" style="--d:2;font-size:170px;line-height:1">The Laurel Awards</h1>
    <p class="it reveal" style="--d:3">An evening in honour of quiet excellence</p>
    <svg class="rule" viewBox="0 0 420 2" aria-hidden="true"><path class="draw" pathLength="1" style="--d:4" d="M0 1H420" stroke="#C9A45C" stroke-width="2"/></svg>
    <div class="kicker reveal" style="--d:5;letter-spacing:.3em;font-size:22px;color:var(--ink-2)">Saturday 12 June 2027 · The Grand Hall</div>
  </div>
  <aside class="notes"><p>Shown while guests take their seats.</p></aside>
</section>

<section class="slide" aria-label="Programme" data-sec="Programme" data-time="0:40">
  <div class="frame center">
    <div class="kicker reveal">The programme</div>
    <div class="prog">
      <div class="reveal" style="--d:1"><i>I</i><span>Arrival and reception</span><em>19:00</em></div>
      <div class="reveal" style="--d:2"><i>II</i><span>Opening address</span><em>19:45</em></div>
      <div class="reveal" style="--d:3"><i>III</i><span>Dinner is served</span><em>20:00</em></div>
      <div class="reveal" style="--d:4"><i>IV</i><span>Presentation of the laurels</span><em>21:15</em></div>
      <div class="reveal" style="--d:5"><i>V</i><span>Closing toast</span><em>22:30</em></div>
    </div>
  </div>
  <aside class="notes"><p>Leave on screen during dinner.</p></aside>
</section>

<section class="slide" aria-label="Words" data-time="0:30">
  <div class="frame center">
    <p class="reveal" style="font:italic 500 88px/1.2 var(--f-disp);color:var(--ink);max-width:24ch">“We honour the work done well, long before anyone was watching.”</p>
    <div class="kicker reveal" style="--d:2;color:var(--ink-2)">The Laurel Committee</div>
  </div>
  <aside class="notes"><p>Read by the host before the first award.</p></aside>
</section>

<section class="slide" aria-label="Categories" data-sec="The laurels" data-time="0:45">
  <div class="frame center">
    <div class="kicker reveal">Three laurels</div>
    <div class="grid-3" style="width:100%;margin-top:30px">
      <div class="card reveal" style="--d:1"><span class="n">I</span><h3>Craft</h3><p>For work of rare care and precision.</p></div>
      <div class="card reveal" style="--d:2"><span class="n">II</span><h3>Service</h3><p>For a life given to others, without applause.</p></div>
      <div class="card reveal" style="--d:3"><span class="n">III</span><h3>Vision</h3><p>For seeing what the rest of us had not yet seen.</p></div>
    </div>
  </div>
  <aside class="notes"><p>Introduce each laurel before its presenter walks up.</p></aside>
</section>

<section class="slide" aria-label="Legacy" data-sec="Since 2016" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">Since the first evening</div>
    <div class="gold reveal" style="--d:1;font:600 300px/1 var(--f-disp)" data-count="148">148</div>
    <p class="it reveal" style="--d:2">laureates across twelve years</p>
  </div>
  <aside class="notes"><p>Fictional figures for a demonstration deck.</p></aside>
</section>

<section class="slide" aria-label="Closing" data-time="0:20">
  <div class="frame center">
    <h1 class="gold reveal" style="font-size:180px">Thank you</h1>
    <p class="it reveal" style="--d:1">Please join us in the Long Gallery for the closing toast.</p>
  </div>
  <aside class="notes"><p>Shown until the hall empties.</p></aside>
</section>''')

# ---------------------------------------------------------------- 4. Futuristic HUD
EX['hud-mission'] = dict(
title='Debris Watch · Seed pitch',
fonts=gf('Chakra+Petch:wght@400;500;600;700', 'JetBrains+Mono:wght@400;600'),
brief='''VOICE   deep-tech seed pitch to investors, speaker-led, 6 slides
   IDEA    satellites need warnings in minutes, not days
   PICTURE mission-control HUD: radar sweep, corner brackets, live readouts
   COLOUR  space black, cyan light, magenta only for a collision risk
   TYPE    Chakra Petch + JetBrains Mono
   LAYOUT  statement left, instrument right; readouts in the corners''',
tokens='''--stage-bg:#020409; --bg:#05080F; --panel:rgba(0,229,255,.05);
  --ink:#E6FBFF; --ink-2:#9CC6D2; --ink-3:#6E98A6; --line:rgba(0,229,255,.3);
  --accent:#00E5FF; --accent-2:#FF3DCB; --ok:#7CFF6B; --bad:#FF4D4D;
  --f-disp:'Chakra Petch',system-ui,sans-serif; --f-text:'Chakra Petch',system-ui,sans-serif; --f-mono:'JetBrains Mono',ui-monospace,monospace;
  --radius:2px; --ease:cubic-bezier(.16,1,.3,1);''',
bg='''.slide{background-color:var(--bg);
  background-image:radial-gradient(rgba(0,229,255,.09) 1.2px,transparent 1.2px),linear-gradient(180deg,rgba(0,229,255,.05),transparent 30%,transparent 70%,rgba(255,61,203,.04));
  background-size:32px 32px,100% 100%}
.slide::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(180deg,rgba(255,255,255,.018) 0 2px,transparent 2px 5px);pointer-events:none}''',
css='''h1,h2{text-transform:uppercase;letter-spacing:.02em}
h1{font-weight:700}
.kicker{color:var(--accent)}
.ro{font:500 20px var(--f-mono);color:var(--ink-3);letter-spacing:.12em}
.ro b{color:var(--accent);font-weight:600}
.hud{position:relative;border:1px solid var(--line);background:var(--panel);padding:34px 38px;display:flex;flex-direction:column;gap:14px}
.hud::before,.hud::after{content:"";position:absolute;width:30px;height:30px;border:2px solid var(--accent)}
.hud::before{left:-2px;top:-2px;border-right:0;border-bottom:0}
.hud::after{right:-2px;bottom:-2px;border-left:0;border-top:0}
.hud h3{text-transform:uppercase;letter-spacing:.06em;color:var(--accent)}
.glow{text-shadow:0 0 30px rgba(0,229,255,.55)}
.sweep{transform-origin:300px 300px;animation:spin 6s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.pulse{animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{50%{opacity:.25}}
.bar .t{border-radius:0;background:rgba(0,229,255,.06)}
.bar .t i{background:linear-gradient(90deg,rgba(0,229,255,.35),var(--accent))}
table.t td:first-child{color:var(--accent)}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:40">
  <div class="frame">
    <div class="ro reveal">SYS <b>ONLINE</b> · ORBIT <b>LEO</b> · T+00:00:42</div>
    <div class="grid-2">
      <div style="display:flex;flex-direction:column;gap:34px">
        <h1 class="reveal glow" style="--d:1;font-size:150px">Debris<br><span class="accent">Watch</span></h1>
        <p class="lead reveal" style="--d:2">Live collision warnings for every satellite in low Earth orbit.</p>
        <div class="ro reveal" style="--d:3">SEED ROUND · 2027 · FICTIONAL COMPANY</div>
      </div>
      <svg viewBox="0 0 600 600" width="640" height="640" aria-hidden="true" class="reveal" style="--d:2;justify-self:center">
        <defs><linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#00E5FF" stop-opacity="0"/><stop offset="1" stop-color="#00E5FF" stop-opacity=".45"/></linearGradient></defs>
        <g fill="none" stroke="rgba(0,229,255,.35)" stroke-width="1.5"><circle cx="300" cy="300" r="280"/><circle cx="300" cy="300" r="200"/><circle cx="300" cy="300" r="120"/><circle cx="300" cy="300" r="40"/><path d="M300 10V590M10 300H590"/></g>
        <path class="sweep" d="M300 300 L580 300 A280 280 0 0 0 498 102 Z" fill="url(#sw)"/>
        <g fill="#E6FBFF"><circle cx="410" cy="190" r="5"/><circle cx="180" cy="230" r="4"/><circle cx="240" cy="420" r="5"/><circle cx="460" cy="380" r="4"/><circle cx="350" cy="120" r="3"/><circle cx="130" cy="360" r="3"/></g>
        <circle class="pulse" cx="390" cy="410" r="12" fill="none" stroke="#FF3DCB" stroke-width="3"/><circle cx="390" cy="410" r="5" fill="#FF3DCB"/>
        <text x="408" y="448" fill="#FF3DCB" font-family="JetBrains Mono" font-size="18">CONJ 94s</text>
      </svg>
    </div>
  </div>
  <aside class="notes"><p>The magenta dot is the whole company: a collision we saw coming 94 seconds faster.</p></aside>
</section>

<section class="slide" aria-label="Problem" data-sec="01 · Problem" data-time="1:00">
  <div class="frame">
    <div class="kicker reveal">01 · The problem</div>
    <div class="grid-2">
      <div class="reveal glow" style="--d:1;font:700 260px/.85 var(--f-disp);color:var(--accent)">3<small style="font-size:120px"> days</small></div>
      <div>
        <h2 class="reveal" style="--d:2;font-size:58px">to confirm a close approach with today’s public catalogues.</h2>
        <p class="reveal" style="--d:3;margin-top:24px">Operators decide to move a satellite on stale data, or do not move at all.</p>
      </div>
    </div>
    <div class="take reveal" style="--d:4;border-color:var(--accent-2)">Illustrative figure for a fictional pitch.</div>
  </div>
  <aside class="notes"><p>Make the delay feel physical: three days is 45 orbits.</p></aside>
</section>

<section class="slide" aria-label="How it works" data-sec="02 · System" data-time="1:15">
  <div class="frame center">
    <div class="kicker reveal">02 · The system</div>
    <h2 class="reveal" style="--d:1">Sense. Predict. Alert.</h2>
    <div class="grid-3" style="margin-top:20px">
      <div class="hud reveal" style="--d:2"><div class="ro">MODULE <b>A</b></div><h3>Sense</h3><p>Ground radar partners stream raw tracks every 20 seconds.</p></div>
      <div class="hud reveal" style="--d:3"><div class="ro">MODULE <b>B</b></div><h3>Predict</h3><p>Orbit models refresh the risk of every pair, continuously.</p></div>
      <div class="hud reveal" style="--d:4"><div class="ro">MODULE <b>C</b></div><h3>Alert</h3><p>Operators get a manoeuvre window by API, with confidence.</p></div>
    </div>
  </div>
  <aside class="notes"><p>Each module is replaceable; the value is the loop.</p></aside>
</section>

<section class="slide" aria-label="Traction" data-sec="03 · Traction" data-time="1:00">
  <div class="frame center">
    <div class="kicker reveal">03 · Traction</div>
    <h2 class="reveal" style="--d:1">Operators onboarded, per quarter</h2>
    <div class="bars reveal" style="--d:2;margin-top:20px">
      <div class="bar"><span class="mono">Q1</span><div class="t"><i style="--w:13%"></i></div><b data-count="4">4</b></div>
      <div class="bar"><span class="mono">Q2</span><div class="t"><i style="--w:29%"></i></div><b data-count="9">9</b></div>
      <div class="bar"><span class="mono">Q3</span><div class="t"><i style="--w:55%"></i></div><b data-count="17">17</b></div>
      <div class="bar"><span class="mono">Q4</span><div class="t"><i style="--w:100%"></i></div><b data-count="31">31</b></div>
    </div>
    <p class="ro reveal" style="--d:3">ILLUSTRATIVE DATA · FICTIONAL COMPANY</p>
  </div>
  <aside class="notes"><p>Growth comes from operators referring each other.</p></aside>
</section>

<section class="slide" aria-label="Comparison" data-sec="04 · Edge" data-time="1:00">
  <div class="frame">
    <div class="kicker reveal">04 · Why we win</div>
    <h2 class="reveal" style="--d:1">Minutes, not days</h2>
    <table class="t reveal" style="--d:2">
      <thead><tr><th>Metric</th><th>Legacy catalogue</th><th>Debris Watch</th></tr></thead>
      <tbody>
        <tr><td>Track refresh</td><td>Daily batch</td><td>Every 20 seconds</td></tr>
        <tr><td>Alert lead time</td><td>Hours</td><td>Minutes, with confidence</td></tr>
        <tr><td>Integration</td><td>Email and files</td><td>API and webhooks</td></tr>
      </tbody>
    </table>
  </div>
  <aside class="notes"><p>Do not attack competitors; show the gap.</p></aside>
</section>

<section class="slide" aria-label="Ask" data-sec="05 · Ask" data-time="0:45">
  <div class="frame center">
    <div class="kicker reveal">05 · The ask</div>
    <h1 class="reveal glow" style="--d:1;font-size:140px">Raising <span class="accent">$4M</span> seed</h1>
    <p class="lead reveal" style="--d:2">To cover every active satellite below 2,000 km by 2029.</p>
    <div class="ro reveal" style="--d:3">CONTACT · TEAM@DEBRISWATCH.EXAMPLE</div>
  </div>
  <aside class="notes"><p>State the number once, then stop talking.</p></aside>
</section>''')

# ---------------------------------------------------------------- 5. Fresh pitch
EX['fresh-pitch'] = dict(
title='Harvest Loop · Startup pitch',
fonts=gf('Syne:wght@700;800', 'Manrope:wght@400;500;700'),
brief='''VOICE   3-minute startup competition pitch, speaker-led
   IDEA    surplus produce should reach a kitchen the same day, not a bin
   PICTURE the loop: farm, hub, kitchen, drawn as one circle
   COLOUR  deep field green, fresh lime leads, tomato red for waste
   TYPE    Syne 800 display + Manrope text
   LAYOUT  big statement left, picture right''',
tokens='''--stage-bg:#06120b; --bg:#0b1f14; --panel:rgba(239,250,241,.06);
  --ink:#effaf1; --ink-2:#a9c8b2; --ink-3:#8fb39a; --line:rgba(239,250,241,.16);
  --accent:#b8f35a; --accent-2:#ffb53d; --ok:#b8f35a; --bad:#ff5a3c;
  --f-disp:'Syne',system-ui,sans-serif; --f-text:'Manrope',system-ui,sans-serif; --f-mono:'Manrope',system-ui,sans-serif;
  --radius:28px; --ease:cubic-bezier(.2,.8,.2,1);''',
bg='''.slide{background:radial-gradient(1100px 700px at 85% 10%,rgba(184,243,90,.10),transparent 60%),radial-gradient(900px 600px at 0% 100%,rgba(255,90,60,.08),transparent 60%),var(--bg)}''',
css='''h1{font-weight:800;letter-spacing:-.04em;font-size:160px}
h2{font-weight:800;letter-spacing:-.03em}
.kicker{font:700 24px var(--f-text);letter-spacing:.02em;text-transform:none;color:var(--ink-2)}
.card h3{font-size:40px}
.card .n{font:800 30px var(--f-disp);color:var(--accent)}
.tile b{display:block;white-space:nowrap;font:800 84px/1 var(--f-disp);letter-spacing:-.04em;color:var(--ink)}
.tile span{font-size:26px;color:var(--ink-2)}
.bar .t{border-radius:14px}
.bar .t i{border-radius:14px}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:20">
  <div class="frame center">
    <div class="grid-2">
      <div style="display:flex;flex-direction:column;gap:30px">
        <h1 class="reveal">Harvest<br><span class="accent">Loop</span></h1>
        <p class="lead reveal" style="--d:1">Surplus produce from farms to kitchens, the same day.</p>
        <p class="reveal" style="--d:2;font-size:24px;color:var(--ink-3)">Fictional startup · demo deck</p>
      </div>
      <svg viewBox="0 0 640 640" width="640" height="640" aria-hidden="true" style="justify-self:center">
        <circle class="draw" pathLength="1" style="--d:1" cx="320" cy="320" r="230" fill="none" stroke="var(--accent)" stroke-width="10" stroke-linecap="round" transform="rotate(-90 320 320)"/>
        <g class="reveal" style="--d:3" font-family="Syne" font-weight="800" font-size="28" text-anchor="middle">
          <circle cx="320" cy="90" r="76" fill="#0b1f14" stroke="var(--accent)" stroke-width="4"/><text x="320" y="102" fill="#effaf1">Farm</text>
          <circle cx="519" cy="435" r="76" fill="#0b1f14" stroke="var(--accent)" stroke-width="4"/><text x="519" y="447" fill="#effaf1">Hub</text>
          <circle cx="121" cy="435" r="76" fill="#0b1f14" stroke="var(--accent)" stroke-width="4"/><text x="121" y="445" fill="#effaf1" font-size="22">Kitchen</text>
        </g>
      </svg>
    </div>
  </div>
  <aside class="notes"><p>One line: we move surplus food before it becomes waste.</p></aside>
</section>

<section class="slide" aria-label="Problem" data-sec="Problem" data-time="0:30">
  <div class="frame">
    <div class="kicker reveal">The problem</div>
    <div class="grid-2">
      <div class="big reveal" style="--d:1;color:var(--bad)">1 in 3</div>
      <div>
        <h2 class="reveal" style="--d:2;font-size:58px">kilos of food produced worldwide is lost or wasted.</h2>
        <p class="reveal" style="--d:3;margin-top:24px">Source: FAO, <i>Global food losses and food waste</i>, 2011.</p>
      </div>
    </div>
    <div class="take reveal" style="--d:4">Much of it is perfectly good produce that simply has nowhere to go by tonight.</div>
  </div>
  <aside class="notes"><p>Make it local: picture one farm’s unsold crates.</p></aside>
</section>

<section class="slide" aria-label="Solution" data-sec="Solution" data-time="0:40">
  <div class="frame center">
    <div class="kicker reveal">How it works</div>
    <h2 class="reveal" style="--d:1">List by 10. Route by noon. Cook by 4.</h2>
    <div class="grid-3" style="margin-top:20px">
      <div class="card reveal" style="--d:2"><span class="n">10:00</span><h3>List</h3><p>Farms post today’s surplus in one tap.</p></div>
      <div class="card reveal" style="--d:3"><span class="n">12:00</span><h3>Route</h3><p>One van, one optimised round.</p></div>
      <div class="card reveal" style="--d:4"><span class="n">16:00</span><h3>Cook</h3><p>Kitchens plan tonight’s menu around it.</p></div>
    </div>
  </div>
  <aside class="notes"><p>The three times are the product promise.</p></aside>
</section>

<section class="slide" aria-label="Traction" data-sec="Traction" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">Pilot traction</div>
    <h2 class="reveal" style="--d:1">Kilos rescued per month</h2>
    <div class="bars reveal" style="--d:2;margin-top:20px">
      <div class="bar"><span>March</span><div class="t"><i style="--w:22%"></i></div><b data-count="420">420</b></div>
      <div class="bar"><span>April</span><div class="t"><i style="--w:47%"></i></div><b data-count="910">910</b></div>
      <div class="bar"><span>May</span><div class="t"><i style="--w:100%"></i></div><b data-count="1940">1,940</b></div>
    </div>
    <p class="reveal" style="--d:3;font-size:22px;color:var(--ink-3)">Illustrative pilot data.</p>
  </div>
  <aside class="notes"><p>Doubling every month with the same single van.</p></aside>
</section>

<section class="slide" aria-label="Model" data-sec="Business model" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">Business model</div>
    <h2 class="reveal" style="--d:1">Kitchens pay less. Farms earn more.</h2>
    <div class="grid-3" style="margin-top:30px">
      <div class="card tile reveal" style="--d:2"><b>−30%</b><span>produce cost for kitchens</span></div>
      <div class="card tile reveal" style="--d:3"><b>+€0.40</b><span>per kilo for farms</span></div>
      <div class="card tile reveal" style="--d:4"><b class="accent">12%</b><span>our fee on each delivery</span></div>
    </div>
  </div>
  <aside class="notes"><p>Everyone in the loop is better off than with the bin.</p></aside>
</section>

<section class="slide" aria-label="Ask" data-time="0:20">
  <div class="frame center">
    <h1 class="reveal" style="font-size:130px">€600k to reach<br><span class="accent">40 kitchens.</span></h1>
    <p class="lead reveal" style="--d:1">Help us close the loop.</p>
  </div>
  <aside class="notes"><p>Ask, thank, stop.</p></aside>
</section>''')

# ---------------------------------------------------------------- 6. Boardroom
EX['boardroom-review'] = dict(
title='Q3 business review · Steering committee',
fonts=gf('IBM+Plex+Sans:wght@400;500;600;700', 'IBM+Plex+Mono:wght@400;500'),
brief='''VOICE   quarterly steering committee, reading-first, decision at the end
   IDEA    on-time delivery is up; the north depot needs a decision now
   PICTURE action titles, KPI tiles, one chart per point, a sources line
   COLOUR  white, deep navy ink, teal for the one number to look at
   TYPE    IBM Plex Sans + IBM Plex Mono
   LAYOUT  title as a full sentence, evidence below, agenda tracker top-right''',
tokens='''color-scheme:light;
  --stage-bg:#DCE1E8; --bg:#FFFFFF; --panel:#F3F5F8;
  --ink:#0B2545; --ink-2:#3E4C63; --ink-3:#5F6E85; --line:#D5DBE5;
  --accent:#0E8F86; --accent-2:#0B2545; --ok:#2E7D32; --bad:#C62828;
  --f-disp:'IBM Plex Sans',system-ui,sans-serif; --f-text:'IBM Plex Sans',system-ui,sans-serif; --f-mono:'IBM Plex Mono',ui-monospace,monospace;
  --radius:6px; --ease:cubic-bezier(.2,.8,.2,1);''',
bg='''.slide{background:var(--bg)}
.slide::before{content:"";position:absolute;left:0;top:0;width:100%;height:10px;background:var(--ink)}''',
css='''h2{font-size:54px;font-weight:600;max-width:34ch}
.kicker{color:var(--accent)}
.track{position:absolute;right:128px;top:60px;display:flex;gap:10px;font:500 18px var(--f-mono);letter-spacing:.08em;color:var(--ink-3)}
.track span{padding:6px 12px;border:1px solid var(--line);border-radius:4px}
.track span.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.kpi .card{padding:30px 32px}
.kpi b{font:600 72px/1 var(--f-disp);color:var(--ink);letter-spacing:-.02em}
.kpi .d{font:500 24px var(--f-mono)}
.up{color:var(--ok)} .down{color:var(--bad)}
.src{position:absolute;left:128px;bottom:84px;font:400 19px var(--f-mono);color:var(--ink-3)}
.so{background:var(--panel);border-radius:6px;padding:36px;display:grid;gap:20px;align-self:stretch;align-content:center}
.so p{font-size:27px}
.dec{font-size:28px;border:2px solid var(--accent);border-radius:6px;padding:28px 34px;background:rgba(14,143,134,.06)}
table.t td{font-size:26px}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:20">
  <div class="frame center">
    <div class="kicker reveal">Steering committee · Q3 2027</div>
    <h1 class="reveal" style="--d:1;font-size:110px;color:var(--ink)">Q3 business review</h1>
    <p class="lead reveal" style="--d:2">Kestrel Logistics · operations and finance</p>
    <p class="mono reveal" style="--d:3;font-size:20px;color:var(--ink-3)">Fictional company and data, for demonstration</p>
  </div>
  <aside class="notes"><p>Thirty minutes; one decision requested at the end.</p></aside>
</section>

<section class="slide" aria-label="Executive summary" data-sec="Q3 review · Fictional data" data-time="1:30">
  <div class="track"><span class="on">SUMMARY</span><span>KPIS</span><span>REVENUE</span><span>RISKS</span><span>DECISION</span></div>
  <div class="frame">
    <div class="kicker reveal">Executive summary</div>
    <h2 class="reveal" style="--d:1">Service improved and costs fell; capacity in the north is the risk for Q4</h2>
    <ul class="clean reveal" style="--d:2;margin-top:10px">
      <li><b>On-time delivery reached 96.2 %</b>, the best quarter on record.</li>
      <li><b>Cost per parcel fell 4 %</b> after the routing change in July.</li>
      <li><b>The north depot runs at 94 % capacity</b> and will saturate in November.</li>
    </ul>
    <div class="dec reveal" style="--d:3"><b>Decision needed today:</b> lease a temporary site or shift volume south.</div>
  </div>
  <aside class="notes"><p>Read the title; it is the whole meeting.</p></aside>
</section>

<section class="slide" aria-label="KPIs" data-sec="Q3 review · Fictional data" data-time="1:00">
  <div class="track"><span>SUMMARY</span><span class="on">KPIS</span><span>REVENUE</span><span>RISKS</span><span>DECISION</span></div>
  <div class="frame">
    <div class="kicker reveal">Key indicators</div>
    <h2 class="reveal" style="--d:1">Three of four indicators beat target</h2>
    <div class="kpi" style="margin-top:30px">
      <div class="card reveal" style="--d:2"><p>Revenue</p><b>€<span data-count="18.4">18.4</span>M</b><span class="d up">+12 % y/y</span></div>
      <div class="card reveal" style="--d:3;border-color:var(--accent)"><p>On-time delivery</p><b style="color:var(--accent)"><span data-count="96.2">96.2</span>%</b><span class="d up">+1.4 pt</span></div>
      <div class="card reveal" style="--d:4"><p>Cost per parcel</p><b>€<span data-count="2.31">2.31</span></b><span class="d up">−4 %</span></div>
      <div class="card reveal" style="--d:5"><p>Net promoter score</p><b data-count="41">41</b><span class="d down">−3 vs target</span></div>
    </div>
  </div>
  <div class="src">Source: internal finance and operations dashboards, Q3 close (fictional)</div>
  <aside class="notes"><p>NPS is the one miss; explained by the September strike.</p></aside>
</section>

<section class="slide" aria-label="Revenue" data-sec="Q3 review · Fictional data" data-time="1:30">
  <div class="track"><span>SUMMARY</span><span>KPIS</span><span class="on">REVENUE</span><span>RISKS</span><span>DECISION</span></div>
  <div class="frame">
    <div class="kicker reveal">Revenue</div>
    <h2 class="reveal" style="--d:1">Revenue beat plan every month of the quarter</h2>
    <div class="grid-2" style="grid-template-columns:1.3fr 1fr">
      <svg viewBox="0 0 900 480" width="900" height="480" class="reveal" style="--d:2" aria-label="Monthly revenue versus plan">
        <g font-family="IBM Plex Mono" font-size="22" fill="#5F6E85">
          <path d="M80 420H880" stroke="#0B2545" stroke-width="2"/>
          <rect x="150" y="190" width="140" height="230" fill="#9FB0C8"/><text x="220" y="455" text-anchor="middle">Jul</text><text x="220" y="175" text-anchor="middle" fill="#0B2545">€5.9M</text>
          <rect x="400" y="160" width="140" height="260" fill="#9FB0C8"/><text x="470" y="455" text-anchor="middle">Aug</text><text x="470" y="145" text-anchor="middle" fill="#0B2545">€6.1M</text>
          <rect x="650" y="110" width="140" height="310" fill="#0E8F86"/><text x="720" y="455" text-anchor="middle">Sep</text><text x="720" y="95" text-anchor="middle" fill="#0E8F86">€6.4M</text>
          <path d="M80 230H820" stroke="#0B2545" stroke-width="2" stroke-dasharray="8 8"/><text x="832" y="226">plan</text><text x="832" y="252">€5.6M</text>
        </g>
      </svg>
      <div class="so reveal" style="--d:3">
        <p><b>So what.</b> September is the strongest month since launch.</p>
        <p>Growth came from two new retail accounts, not from price.</p>
        <p>Q4 plan already includes the peak season uplift.</p>
      </div>
    </div>
  </div>
  <div class="src">Source: finance ledger, monthly close (fictional)</div>
  <aside class="notes"><p>Point at September, then the dashed plan line.</p></aside>
</section>

<section class="slide" aria-label="Risks" data-sec="Q3 review · Fictional data" data-time="1:30">
  <div class="track"><span>SUMMARY</span><span>KPIS</span><span>REVENUE</span><span class="on">RISKS</span><span>DECISION</span></div>
  <div class="frame">
    <div class="kicker reveal">Risks</div>
    <h2 class="reveal" style="--d:1">North depot capacity is the only red risk</h2>
    <table class="t reveal" style="--d:2">
      <thead><tr><th>Risk</th><th>Impact</th><th>Mitigation</th><th>Owner</th></tr></thead>
      <tbody>
        <tr><td><span class="bad">●</span> North depot at 94 %</td><td>Late parcels from November</td><td>Decision on next slide</td><td>COO</td></tr>
        <tr><td><span style="color:#B7791F">●</span> Fuel price</td><td>+2 % cost per parcel</td><td>Hedged until March</td><td>CFO</td></tr>
        <tr><td><span class="ok">●</span> Driver hiring</td><td>Peak season staffing</td><td>On plan, 38 of 40 hired</td><td>HR</td></tr>
      </tbody>
    </table>
  </div>
  <aside class="notes"><p>Only the first row needs discussion.</p></aside>
</section>

<section class="slide" aria-label="Decision" data-sec="Q3 review · Fictional data" data-time="2:00">
  <div class="track"><span>SUMMARY</span><span>KPIS</span><span>REVENUE</span><span>RISKS</span><span class="on">DECISION</span></div>
  <div class="frame">
    <div class="kicker reveal">Decision requested</div>
    <h2 class="reveal" style="--d:1">We recommend a temporary site in the north for Q4</h2>
    <div class="grid-2" style="align-items:stretch">
      <div class="card reveal" style="--d:2"><h3>A · Temporary site</h3><p>€310k for 5 months. Keeps on-time above 95 %. Ready in 3 weeks.</p></div>
      <div class="card reveal" style="--d:3"><h3>B · Shift volume south</h3><p>No new cost. Adds one day to 18 % of northern parcels.</p></div>
    </div>
    <div class="dec reveal" style="--d:4"><b>Recommendation: A.</b> The cost is below one month of late-delivery penalties.</div>
  </div>
  <aside class="notes"><p>Ask for the decision explicitly, then stop.</p></aside>
</section>''')

# ---------------------------------------------------------------- 7. Playful
EX['playful-workshop'] = dict(
title='Design sprint kickoff',
fonts=gf('Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800', 'DM+Sans:wght@400;500;700', 'DM+Mono:wght@400;500'),
brief='''VOICE   kickoff for a 5-day design sprint, team room, speaker-led
   IDEA    one week, one question, one tested prototype
   PICTURE a live design canvas: sticky notes, named cursors, selection handles
   COLOUR  white canvas, tomato lead, violet, sky and sun as sticky colours
   TYPE    Bricolage Grotesque + DM Sans
   LAYOUT  playful but aligned to a grid; stickies tilt, text never does''',
tokens='''color-scheme:light;
  --stage-bg:#E9E9EC; --bg:#FFFFFF; --panel:#F5F5F7;
  --ink:#111111; --ink-2:#45454B; --ink-3:#6B6B73; --line:#E2E2E6;
  --accent:#FF5A36; --accent-2:#8B5CF6; --ok:#16A34A; --bad:#EF4444;
  --f-disp:'Bricolage Grotesque',system-ui,sans-serif; --f-text:'DM Sans',system-ui,sans-serif; --f-mono:'DM Mono',ui-monospace,monospace;
  --radius:24px; --ease:cubic-bezier(.34,1.56,.64,1);''',
bg='''.slide{background:var(--bg) radial-gradient(#d4d4da 1.3px,transparent 1.3px) 0 0/28px 28px}''',
css='''h1{font-weight:800;letter-spacing:-.04em}
h2{font-weight:800;letter-spacing:-.03em}
.kicker{font:500 22px var(--f-mono);letter-spacing:.04em;text-transform:none;color:var(--accent-2)}
.sticky{position:absolute;width:300px;padding:28px;font:500 28px/1.3 var(--f-text);color:#111;box-shadow:0 14px 30px rgba(0,0,0,.08);border-radius:6px}
.y{background:#FDE68A}.p{background:#DDD6FE}.b{background:#BAE6FD}.g{background:#BBF7D0}.o{background:#FED7AA}
.cur{position:absolute;display:flex;align-items:flex-start;gap:4px}
.cur span{font:700 20px var(--f-text);color:#fff;padding:6px 12px;border-radius:999px;margin-top:22px}
.sel{position:relative;display:inline-block;white-space:nowrap;outline:3px solid #0D99FF;outline-offset:8px}
.sel::before,.sel::after{content:"";position:absolute;width:16px;height:16px;background:#fff;border:3px solid #0D99FF}
.sel::before{left:-19px;top:-19px}.sel::after{right:-19px;bottom:-19px}
.day{border-radius:22px;background:#fff;border:2px solid var(--line);padding:30px;display:flex;flex-direction:column;gap:12px}
.day i{display:block;height:12px;border-radius:6px;margin-bottom:10px}
.day b{font:800 46px var(--f-disp)}
.day .mono{font-size:22px;color:var(--ink-3)}
.grid-5{display:grid;grid-template-columns:repeat(5,1fr);gap:24px}
.reveal{transform:translateY(24px) scale(.96)}''',
slides='''
<section class="slide" aria-label="Title" data-time="0:30">
  <div class="frame center">
    <div class="kicker reveal">Team Atlas · Week 32</div>
    <h1 class="reveal" style="--d:1;font-size:150px">Design sprint<br><span class="accent">kickoff</span></h1>
    <p class="lead reveal" style="--d:2">Five days from a big question to a tested prototype.</p>
  </div>
  <div class="sticky y reveal" style="--d:3;right:240px;top:170px;transform:rotate(3deg)">Monday: map the problem</div>
  <div class="sticky p reveal" style="--d:4;right:420px;top:420px;transform:rotate(-2deg)">Friday: five real users</div>
  <div class="sticky b reveal" style="--d:5;right:150px;top:600px;transform:rotate(2deg)">No laptops in the room</div>
  <div class="cur reveal" style="--d:6;right:620px;top:300px"><svg width="26" height="30" viewBox="0 0 26 30" aria-hidden="true"><path d="M2 2l20 12-9 2-4 10z" fill="#8B5CF6" stroke="#fff" stroke-width="2"/></svg><span style="background:#8B5CF6">Ana</span></div>
  <div class="cur reveal" style="--d:7;right:110px;top:470px"><svg width="26" height="30" viewBox="0 0 26 30" aria-hidden="true"><path d="M2 2l20 12-9 2-4 10z" fill="#FF5A36" stroke="#fff" stroke-width="2"/></svg><span style="background:#FF5A36">Sam</span></div>
  <aside class="notes"><p>Welcome the team; point out who is on which day.</p></aside>
</section>

<section class="slide" aria-label="The week" data-sec="Sprint kickoff" data-time="1:00">
  <div class="frame center">
    <div class="kicker reveal">The week</div>
    <h2 class="reveal" style="--d:1">One step a day, no skipping</h2>
    <div class="grid-5" style="margin-top:30px">
      <div class="day reveal" style="--d:2"><i style="background:#FF5A36"></i><span class="mono">Mon</span><b>Map</b><p>Agree the target and the question.</p></div>
      <div class="day reveal" style="--d:3"><i style="background:#FACC15"></i><span class="mono">Tue</span><b>Sketch</b><p>Everyone sketches, alone.</p></div>
      <div class="day reveal" style="--d:4"><i style="background:#8B5CF6"></i><span class="mono">Wed</span><b>Decide</b><p>Vote, then the decider picks.</p></div>
      <div class="day reveal" style="--d:5"><i style="background:#38BDF8"></i><span class="mono">Thu</span><b>Build</b><p>A realistic facade, in a day.</p></div>
      <div class="day reveal" style="--d:6"><i style="background:#22C55E"></i><span class="mono">Fri</span><b>Test</b><p>Five users, one room, notes.</p></div>
    </div>
  </div>
  <aside class="notes"><p>Stress that Friday is fixed: users are already booked.</p></aside>
</section>

<section class="slide" aria-label="The question" data-sec="Sprint kickoff" data-time="0:45">
  <div class="frame center">
    <div class="kicker reveal">Our sprint question</div>
    <h2 class="reveal" style="--d:1;font-size:90px;max-width:none;line-height:1.3">How might we help new users<br><span class="sel">finish setup in under five minutes</span>?</h2>
  </div>
  <aside class="notes"><p>The selected phrase is what Friday’s test measures.</p></aside>
</section>

<section class="slide" aria-label="Ground rules" data-sec="Sprint kickoff" data-time="0:45">
  <div class="frame">
    <div class="kicker reveal">Ground rules</div>
    <h2 class="reveal" style="--d:1">Four rules for the room</h2>
  </div>
  <div class="sticky y reveal" style="--d:2;left:128px;top:420px;width:360px;transform:rotate(-2deg)"><b>Phones away.</b><br>Breaks every 90 minutes.</div>
  <div class="sticky o reveal" style="--d:3;left:548px;top:470px;width:360px;transform:rotate(1.5deg)"><b>Ideas over opinions.</b><br>Show it, don’t argue it.</div>
  <div class="sticky g reveal" style="--d:4;left:968px;top:410px;width:360px;transform:rotate(-1deg)"><b>Timebox everything.</b><br>The timer always wins.</div>
  <div class="sticky b reveal" style="--d:5;left:1388px;top:480px;width:360px;transform:rotate(2deg)"><b>Tired? Say so.</b><br>Energy is a resource.</div>
  <aside class="notes"><p>Ask the room to add a fifth rule if they want one.</p></aside>
</section>

<section class="slide" aria-label="Roles" data-sec="Sprint kickoff" data-time="0:45">
  <div class="frame center">
    <div class="kicker reveal">Roles</div>
    <h2 class="reveal" style="--d:1">Who does what</h2>
    <div class="grid-3" style="margin-top:30px">
      <div class="card reveal" style="--d:2;background:#fff;border:2px solid var(--line)"><span class="n" style="color:var(--accent)">Decider</span><h3>Makes the call</h3><p>Breaks ties on Wednesday, no committee.</p></div>
      <div class="card reveal" style="--d:3;background:#fff;border:2px solid var(--line)"><span class="n" style="color:var(--accent-2)">Facilitator</span><h3>Runs the clock</h3><p>Keeps each step on time and on topic.</p></div>
      <div class="card reveal" style="--d:4;background:#fff;border:2px solid var(--line)"><span class="n" style="color:#0284C7">Makers</span><h3>Build and test</h3><p>Design, write and prototype together.</p></div>
    </div>
  </div>
  <aside class="notes"><p>Confirm names for each role out loud.</p></aside>
</section>

<section class="slide" aria-label="Closing" data-time="0:15">
  <div class="frame center">
    <h1 class="reveal" style="font-size:180px">Let’s <span class="accent">map it.</span></h1>
    <p class="lead reveal" style="--d:1">Room 4B · first session at 09:30</p>
  </div>
  <aside class="notes"><p>Start the timer as you say it.</p></aside>
</section>''')


def build(slug, ex):
    s = STARTER
    s = s.replace('<title>Deck title</title>', f"<title>{ex['title']}</title>")
    s = re.sub(r'<!-- FONTS:[^\n]*\n<link href="https://fonts.googleapis.com/css2[^"]+"',
               f'<link href="{ex["fonts"]}"', s)
    a = s.index('/* DESIGN BRIEF'); b = s.index('*/', a) + 2
    s = s[:a] + '/* DESIGN BRIEF\n   ' + ex['brief'] + ' */' + s[b:]
    a = s.index('/* ===== 1. TOKENS'); b = s.index('/* ===== 2.')
    s = s[:a] + '/* ===== 1. TOKENS ===== */\n:root{\n  color-scheme:dark;\n  ' + ex['tokens'] + '\n}\n' + ex['bg'] + '\n\n' + s[b:]
    s = s.replace('/* ===== 5. PRESENTER CHROME', '/* ===== EXAMPLE-SPECIFIC ===== */\n' + ex['css'] + '\n\n/* ===== 5. PRESENTER CHROME')
    a = s.index('<div class="deck-viewport"><div class="deck-stage">') + len('<div class="deck-viewport"><div class="deck-stage">')
    b = s.index('</div></div>\n<div id="notes"')
    s = s[:a] + '\n' + ex['slides'].strip('\n') + '\n\n' + s[b:]
    out = ROOT / 'examples' / slug / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s)
    print('built', out.relative_to(ROOT), s.count('<section class="slide"'), 'slides')

only = sys.argv[1:]
for slug, ex in EX.items():
    if not only or slug in only:
        build(slug, ex)

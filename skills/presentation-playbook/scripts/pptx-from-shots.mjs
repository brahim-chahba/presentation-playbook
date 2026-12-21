#!/usr/bin/env node
// pptx-from-shots.mjs: pixel-perfect PPTX (one full-bleed screenshot per slide) + speaker notes from <aside class="notes">.
// Usage: node qa.mjs deck.html qa-shots && node pptx-from-shots.mjs deck.html qa-shots [out.pptx]
// The slide text is not editable. For an editable PPTX use a native build (see references/export.md).
import pptxgen from 'pptxgenjs';
import fs from 'node:fs';
import path from 'node:path';

const [html, shots, out = 'deck.pptx'] = process.argv.slice(2);
if (!html || !shots) { console.error('usage: node pptx-from-shots.mjs <deck.html> <shotsDir> [out.pptx]'); process.exit(2); }
const src = fs.readFileSync(html, 'utf8');
const decode = t => t.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;/g, "'").replace(/&quot;/g, '"');
const notes = [...src.matchAll(/<section class="slide[\s\S]*?<\/section>/g)].map(([s]) => {
  const m = s.match(/<aside class="notes">([\s\S]*?)<\/aside>/);
  return m ? decode(m[1].replace(/<\/(p|li|h\d)>/g, '\n').replace(/<[^>]+>/g, '')).replace(/[ \t]+/g, ' ').replace(/\n\s+/g, '\n').trim() : '';
});
const files = fs.readdirSync(shots).filter(f => /^slide-\d+\.png$/.test(f)).sort();
if (files.length !== notes.length) console.warn(`warning: ${files.length} screenshots, ${notes.length} slides`);
const p = new pptxgen();
p.layout = 'LAYOUT_WIDE'; // 13.333 x 7.5 in = 16:9
files.forEach((f, i) => {
  const s = p.addSlide();
  s.addImage({ path: path.join(shots, f), x: 0, y: 0, w: 13.333, h: 7.5 });
  if (notes[i]) s.addNotes(notes[i]);
});
await p.writeFile({ fileName: out });
console.log(`wrote ${out}: ${files.length} slides`);

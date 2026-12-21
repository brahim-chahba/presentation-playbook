#!/usr/bin/env node
// tex2svg.mjs: replace <tex>...</tex> (inline) and <tex block>...</tex> (display) with MathJax SVG.
// Optional dependency: npm i mathjax-full@3
// Usage: node tex2svg.mjs deck.src.html deck.html
import fs from 'node:fs';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let mj;
try {
  mj = {
    ...require('mathjax-full/js/mathjax.js'), ...require('mathjax-full/js/input/tex.js'), ...require('mathjax-full/js/output/svg.js'),
    ...require('mathjax-full/js/adaptors/liteAdaptor.js'), ...require('mathjax-full/js/handlers/html.js'), ...require('mathjax-full/js/input/tex/AllPackages.js'),
  };
} catch {
  console.error('mathjax-full is not installed. Run: npm i mathjax-full@3'); process.exit(2);
}
const [src, out] = process.argv.slice(2);
if (!src || !out) { console.error('usage: node tex2svg.mjs <in.html> <out.html>'); process.exit(2); }

const adaptor = mj.liteAdaptor();
mj.RegisterHTMLHandler(adaptor);
const doc = mj.mathjax.document('', { InputJax: new mj.TeX({ packages: mj.AllPackages }), OutputJax: new mj.SVG({ fontCache: 'none' }) });
const decode = t => t.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

let n = 0;
const html = fs.readFileSync(src, 'utf8').replace(/<tex( block)?>([\s\S]*?)<\/tex>/g, (_, block, tex) => {
  n++;
  const node = doc.convert(decode(tex.trim()), { display: !!block });
  const svg = adaptor.innerHTML(node);
  return block ? `<div class="math-block" style="text-align:center">${svg}</div>` : `<span class="math">${svg}</span>`;
});
fs.writeFileSync(out, html);
console.log(`rendered ${n} formula(s) -> ${out}`);

#!/usr/bin/env node
// qa.mjs: screenshot every slide (after its last click step), flag layout problems, write a contact sheet.
// Usage: node qa.mjs <deck.html> [outDir]        exit code 1 when any slide has issues or the page throws
// Checks: element outside the 1920x1080 stage, clipped text, text under 18px, JS errors.
// Mark intentional bleed (decoration that leaves the stage) with the attribute data-bleed.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { launch } from './browser.mjs';

const file = path.resolve(process.argv[2] || 'index.html');
const out = path.resolve(process.argv[3] || 'qa-shots');
if (!fs.existsSync(file)) { console.error(`not found: ${file}`); process.exit(2); }
fs.mkdirSync(out, { recursive: true });

const browser = await launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
const errors = [];
page.on('pageerror', e => errors.push(String(e)));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
await page.goto(pathToFileURL(file).href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);

const n = await page.$$eval('.slide', s => s.length);
const shots = [];
let problems = 0;
for (let i = 0; i < n; i++) {
  await page.evaluate(i => {
    if (window.deck?.go) window.deck.go(i, 'end');
    else document.querySelectorAll('.slide').forEach((s, k) => s.classList.toggle('active', k === i));
  }, i);
  await page.waitForTimeout(1800); // entrance animations + count-ups
  const name = `slide-${String(i + 1).padStart(2, '0')}.png`;
  await page.screenshot({ path: path.join(out, name) });
  shots.push(name);
  const issues = await page.evaluate(() => {
    const s = document.querySelector('.slide.active');
    const R = s.getBoundingClientRect(), bad = [];
    const tag = el => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
    s.querySelectorAll('*').forEach(el => {
      if (el.closest('aside.notes,[data-bleed]')) return;
      const r = el.getBoundingClientRect();
      if (!r.width || !r.height) return;
      if (r.right > R.right + 1 || r.bottom > R.bottom + 1 || r.left < R.left - 1 || r.top < R.top - 1) bad.push('outside stage: ' + tag(el));
      if (el.closest('svg')) return;
      const cs = getComputedStyle(el);
      if (cs.overflow !== 'visible' && (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2)) bad.push('clipped content: ' + tag(el));
      if (el.children.length === 0 && el.textContent.trim() && parseFloat(cs.fontSize) < 18) bad.push(`tiny text (${cs.fontSize}): ` + tag(el));
    });
    return [...new Set(bad)].slice(0, 10);
  });
  if (issues.length) { problems++; console.log(`✗ ${name}\n   ` + issues.join('\n   ')); }
  else console.log(`✓ ${name}`);
}

// contact sheet: all slides on one image, for a quick visual review
const cols = Math.min(4, n), w = 480, h = 270, gap = 8;
const sheetHtml = path.join(out, 'contact-sheet.html');
fs.writeFileSync(sheetHtml, `<!DOCTYPE html><body style="margin:0;background:#1b1b1f;display:grid;grid-template-columns:repeat(${cols},${w}px);gap:${gap}px;padding:${gap}px">` +
  shots.map(f => `<img src="${f}" width="${w}" height="${h}">`).join('') + '</body>');
const sp = await browser.newPage({ viewport: { width: cols * (w + gap) + gap, height: 100 } });
await sp.goto(pathToFileURL(sheetHtml).href, { waitUntil: 'load' });
await sp.screenshot({ path: path.join(out, 'contact-sheet.png'), fullPage: true });
fs.rmSync(sheetHtml);

if (errors.length) console.log('\nJS errors:\n  ' + errors.join('\n  '));
console.log(`\n${n} slides, ${problems} with issues. Screenshots + contact-sheet.png in ${out}`);
await browser.close();
process.exit(problems || errors.length ? 1 : 0);

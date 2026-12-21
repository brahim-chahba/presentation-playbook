// Render docs/diagrams/*.html to docs/images/*.png at 2x (SVG element only), trimming the empty top band.
// Run from the repo root after `cd skills/presentation-playbook/scripts && npm install`.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launch } from '../skills/presentation-playbook/scripts/browser.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dir = path.join(root, 'docs', 'diagrams');
const b = await launch();
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
  const p = await b.newPage({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 2 });
  await p.goto(pathToFileURL(path.join(dir, f)).href, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const svg = await p.$('svg');
  const box = await svg.boundingBox();
  // first drawn content (zone, axis label or step number) minus a small margin
  const top = await p.evaluate(() => {
    const s = document.querySelector('svg'), r0 = s.getBoundingClientRect();
    const ys = [...s.querySelectorAll('text,line,circle,rect[rx]')].map(e => e.getBoundingClientRect().top - r0.top).filter(y => y > 1);
    return Math.max(0, Math.min(...ys) - 24);
  });
  const out = path.join(root, 'docs', 'images', f.replace('.html', '.png'));
  await p.screenshot({ path: out, clip: { x: box.x, y: box.y + top, width: box.width, height: box.height - top } });
  console.log('wrote', path.relative(root, out));
}
await b.close();

#!/usr/bin/env node
// export-pdf.mjs: vector PDF, one 1920x1080 page per slide, all click steps visible, text selectable.
// Relies on the starter deck's @media print rules. Usage: node export-pdf.mjs <deck.html> [out.pdf]
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { launch } from './browser.mjs';

const file = path.resolve(process.argv[2] || 'index.html');
const out = path.resolve(process.argv[3] || file.replace(/\.html?$/i, '') + '.pdf');
const browser = await launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto(pathToFileURL(file).href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.emulateMedia({ media: 'print' });
await page.pdf({ path: out, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
const n = await page.$$eval('.slide', s => s.length);
console.log(`wrote ${out} (${n} slides)`);
await browser.close();

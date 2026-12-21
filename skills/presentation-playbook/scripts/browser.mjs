// browser.mjs: find a Chromium for playwright-core on Linux, macOS or Windows.
// Order: $CHROME, Playwright's own download (`npx playwright install chromium`), installed Chrome/Edge, common Linux paths.
import { chromium } from 'playwright-core';
import fs from 'node:fs';

const LINUX = ['/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome', '/snap/bin/chromium'];

export async function launch() {
  const tries = [];
  if (process.env.CHROME) tries.push({ executablePath: process.env.CHROME });
  tries.push({}, { channel: 'chrome' }, { channel: 'msedge' });
  for (const p of LINUX) if (fs.existsSync(p)) tries.push({ executablePath: p });
  const errors = [];
  for (const opts of tries) {
    try { return await chromium.launch(opts); } catch (e) { errors.push(String(e.message).split('\n')[0]); }
  }
  throw new Error('No Chromium found. Run `npx playwright install chromium` or set CHROME=/path/to/chrome.\n' + errors.join('\n'));
}

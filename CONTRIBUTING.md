# Contributing

Thanks for helping make better decks. Issues and pull requests are welcome.

## Ground rules

- **QA must pass.** Every deck you add or change passes `qa.mjs` with 0 issues, and you have looked at its contact sheet.
- **No private data.** Examples use fictional companies, people and figures, `.example` domains, and label illustrative data on the slide.
- **No brand impersonation.** "Apple-style" or "Figma-like" means a visual register (type scale, spacing, palette logic), never logos, trademarks or proprietary fonts.
- **Keep `SKILL.md` short.** Detail goes in `references/`, loaded only when needed.

## Setup

```bash
cd skills/presentation-playbook/scripts && npm install      # Node 18+
# a Chromium: system Chrome/Edge, or `npx playwright install chromium`, or set CHROME=/path/to/chrome
```

## Add a style recipe

1. Add a section to `skills/presentation-playbook/references/styles.md`: fonts, `:root` tokens, signature device, motion, fits, and a row in the lookup table.
2. Build an example deck for it (below) and attach the contact sheet to your PR.

## Add an example deck

1. Add an entry to `EX` in `tools/build_examples.py` (title, fonts, brief, tokens, background, CSS, slides).
2. Build and check:
   ```bash
   python3 tools/build_examples.py <slug>
   node skills/presentation-playbook/scripts/qa.mjs examples/<slug>/index.html qa-shots/<slug>
   ```
3. Add a cover to `docs/images/examples/<slug>.jpg` (960×540) and a row to `examples/README.md`, `examples/index.html` and the README gallery.

## Change the diagrams

Edit `tools/build_diagrams.py`, then `python3 tools/build_diagrams.py && node tools/render-diagrams.mjs`.

## Commits and releases

Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`). Update `CHANGELOG.md` and bump the version in `.claude-plugin/plugin.json` and `marketplace.json` for releases.

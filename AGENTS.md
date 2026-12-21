# Agent instructions

## Using the skill
To build a presentation with any coding agent, read `skills/presentation-playbook/SKILL.md` and follow it. It links to the references, the starter deck and the scripts it needs.

## Working on this repository
- The skill lives in `skills/presentation-playbook/` (Agent Skills format: `SKILL.md` + `references/` + `assets/` + `scripts/`).
- Examples are generated: edit `tools/build_examples.py`, never `examples/*/index.html` by hand.
- Diagrams are generated: edit `tools/build_diagrams.py`, then render with `tools/render-diagrams.mjs`.
- Before committing a deck change, run `node skills/presentation-playbook/scripts/qa.mjs <deck> <outDir>` and look at the contact sheet.
- Never commit private data, real customer names or real personal information; examples are fictional.

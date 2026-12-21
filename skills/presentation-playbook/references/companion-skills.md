# Companion skills (optional)

presentation-playbook works on its own. These skills add depth when installed. Commands are for Claude Code; the `skills` CLI (`npx skills add <repo> --agent <agent>`) installs the same folders for Codex, Cursor, Gemini CLI and others. Check each project's README if a command changes.

| Skill | Adds | Install |
|---|---|---|
| **frontend-slides** | 12 safe presets, 34 bold templates, 3-preview style discovery, PPTX→HTML conversion, Vercel deploy | `/plugin marketplace add https://github.com/zarazhangrui/frontend-slides` then `/plugin install frontend-slides@frontend-slides` |
| **frontend-design** | Taste guidance: distinctive type, palette and layout | `/plugin install frontend-design@claude-plugins-official` |
| **pptx, docx, pdf, xlsx** | Native Office files in and out, templates, reading a client's .pptx | `/plugin marketplace add anthropics/skills` then `/plugin install document-skills@anthropic-agent-skills` |
| **theme-factory, canvas-design, algorithmic-art** | 10 extra themes; posters and covers; generative backgrounds | `/plugin install example-skills@anthropic-agent-skills` (same marketplace) |
| **ui-ux-pro-max** | Searchable styles, palettes, font pairs, chart types | `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` then `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` |
| **design-taste-frontend** | Anti-slop rules for scroll-story and vision pages | `npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend` |
| **gsap-*** | Timelines, SplitText, DrawSVG, ScrollTrigger | `/plugin marketplace add greensock/gsap-skills` |
| **diagram-design** | Architecture, flow, timeline, quadrant and 50 more diagram types | see its repository |
| **remotion-best-practices** | Turn a deck into an MP4 | `npx skills add remotion-dev/skills` |

## Without any skill system

Skills are plain Markdown. Tell any model with file access: *"Read `skills/presentation-playbook/SKILL.md` and follow it."* Without file access, paste `SKILL.md`, the reference you need and `assets/starter-deck.html` into the conversation.

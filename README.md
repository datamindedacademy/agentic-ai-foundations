# Agentic AI foundations

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)

AI Academy module: see through the hype, what agentic systems are and how they work.

The slides live in `slides/` and use [Slidev](https://sli.dev) with the local Dataminded theme in `slides/theme/`.

## Files

- `slides/meta.md`: the one-liner and learning goals
- `slides/outline.md`: the working doc, one `##` per slide with narrative and sources
- `slides/slides.md`: the Slidev deck generated from the outline
- `slides/public/`: images and avatars used by the deck
- `.claude/skills/academy-slides/`: Claude Code skill for the outline-to-slides workflow

## Working on the slides

```bash
cd slides
npm install
npm run dev     # hot reload, press "p" for presenter mode
npm run pdf     # export ai-foundations.pdf
npm run pptx    # export to PowerPoint
```

The outline is the source of truth: change `slides/outline.md` first, then ask Claude Code to update the slides from the outline. Never edit `slides/slides.md` on its own.

## License

[MIT](LICENSE).

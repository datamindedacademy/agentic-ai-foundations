# Agentic AI foundations

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-ai-foundations)

AI Academy module: see through the hype, what agentic systems are and how they work.

Two parts:

1. **Foundations** (slides): what agentic systems are and how they work.
2. **Build your own harness** (slides + labs, in [`harness-lab/`](harness-lab/)): put a proxy between an agent and the model, read every call, then build a minimal coding agent (J5) step by step.

The slides live in `slides/` and use [Slidev](https://sli.dev) with the local Dataminded theme in `slides/theme/`. The foundations deck is in `slides/`; the harness part (slides and labs) is self-contained in `harness-lab/`.

## Files

- `slides/meta.md`: the one-liner and learning goals
- `slides/outline.md`: the working doc, one `##` per slide with narrative and sources
- `slides/slides.md`: index of the deck, one `src:` entry per slide
- `slides/pages/`: one file per slide (`NN-slug.md`), generated from the outline
- `harness-lab/`: the "build your own harness" part: its own deck (`harness-lab/slides/`, same theme), agent, proxy and labs
- `slides/public/`: images and avatars used by the deck
- `.claude/skills/`: Claude Code skills: `academy-slides` (outline-to-slides workflow), `parallel-slides` (build a deck with parallel agents) and `feynman-review` (story review)

## Working on the slides

```bash
cd slides
npm install
npm run dev     # hot reload, press "p" for presenter mode
npm run pdf     # export ai-foundations.pdf
npm run pptx    # export to PowerPoint
```

The outline is the source of truth: change `slides/outline.md` first, then ask Claude Code to update the slides from the outline. Never edit `slides/slides.md` or `slides/pages/` on their own.

## Build your own harness (lab)

Everything for the hands-on part lives in [`harness-lab/`](harness-lab/): its own slides, the J5 agent, the proxy, five core labs (`1-setup-check` to `5-tool-descriptions`) and extras in `harness-lab/extras/`. Start with [harness-lab/README.md](harness-lab/README.md).

## License

[MIT](LICENSE).

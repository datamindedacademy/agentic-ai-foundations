---
name: academy-slides
description: Generate or update a Slidev deck for an AI Academy module from its outline.md, using the local Dataminded theme in theme/. Use when asked to generate, regenerate, update or review slides for a module (for example slides.md), to add or change a slide, or to process TODOs in an outline.
---

# AI Academy slides with Slidev

This repo holds one module, all in the `slides/` directory: `slides/outline.md` (source of truth), `slides/meta.md` and the generated `slides/slides.md`. Paths below are relative to `slides/` unless they start with `.claude/`.

## The process (always, in this order)

**The outline is the source of truth. `slides.md` is a build artifact of it.**

1. **Change the outline first.** Every content change, new slide, removed slide, split, reorder or TODO resolution is written into `outline.md` before anything else. That includes changes the user asks for directly on a slide ("make the title shorter", "add a screenshot"): put them in the outline, then convert.
2. **Convert the outline into `slides.md`.** One `## N.` in the outline is exactly one slide in the deck, in the same order, with `outline: N` in its frontmatter. Never add, drop, merge or split slides in the deck on your own: if a slide needs splitting, split it in the outline first and renumber.
3. **Check sync:** `python3 -I .claude/skills/academy-slides/scripts/check_sync.py slides` must print `In sync`.
4. **Render and review** (see Review loop below).

Pure styling fixes that change no content (image size, spacing, font size) can go straight into `slides.md` or the theme. If in doubt, it is content.

When the user adds TODOs to the outline, resolve them in the outline (update Title, Narrative, Visual, Linked content), remove the TODO once it is done, and leave open the ones that need the user's decision.

**AI disclaimer.** Every outline starts with the line `> This outline and the deck generated from it were created with the help of AI (Claude).` under its title, and every cover slide has `disclaimer: This deck was created with the help of AI (Claude).` (listed in the cover slide's **Visual** in the outline).

Before writing slide text, load the `dataminded-writing-slides` skill (it pulls in `dataminded-writing`). Its rules apply to every Title and to all on-slide text: action titles, one message per slide, max 3 columns, no em dashes, no "not X but Y" frames, no "you".

## Outline format

Each slide is a `## N. Working name` block with these fields:

| Field | Meaning | Goes to |
|---|---|---|
| **Section** | Chapter of the slide | `tag:` in frontmatter |
| **Type** | `Cover`, `Agenda`, `Section divider`, `End`; omitted for content slides | `layout:` (`cover`, `default`, `section`, `end`) |
| **Title** | The action title shown on the slide | The `# ` heading, verbatim |
| **Narrative** | What the presenter says | Speaker notes `<!-- -->`, near verbatim |
| **Visual** | What appears on the slide: layout, cards, chat turns, images, tables, code | The slide body. Only what is listed here goes on the slide |
| **Linked content** | Decks, slides, articles, talks, docs | The 1-3 strongest go into `source:`; the rest may go into the notes |
| **TODO** | Open questions | Speaker notes, prefixed `TODO:` |

Markers in the outline: `[added]` (added by Claude, user still has to accept) and `[verify]` (not confirmed from a trusted source). Keep `[verify]` items visible in the notes as `VERIFY:`. Strip both markers from on-slide text.

If a content slide has no **Title** or **Visual** yet, write one into the outline (marked `[added]`) before converting.

## Theme reference (`theme/`)

Decks use `theme: ./theme` in the first frontmatter block. Assets go in `public/` and are referenced as `/img/...` or `/avatars/...`.

**Layouts**

| Layout | Use for | Frontmatter |
|---|---|---|
| `cover` | Title slide on the brand gradient | `date` (top-right text), `disclaimer` (small text bottom-right) |
| `section` | Chapter divider, gradient, centred | `image` (optional illustration on a white card below the title) |
| `default` | All content slides | `tag`, `source` (HTML string, **always single-quoted**, double any `'` inside) |
| `statement` | One sentence, centred on white | none |
| `intro-right` | Title on the right with a short intro, waves on the left | none |
| `end` | Closing slide | none |

Every slide also gets `outline: N`.

**Components**

- `<Card title="..." icon="i-ph-database-bold">` or `<Card number="1" title="...">`: lavender card with a purple badge. Body is a slot; leave a blank line after the opening tag when the body contains markdown. Add `class="!h-auto"` when the card should not stretch to the row height.
- `<Chat>` with `<ChatMsg from="user" avatar="/avatars/Name.svg" name="Name">` and `<ChatMsg from="bot" name="Data assistant">`: chat with a person avatar on the right and a robot badge for the assistant on the left. Add `v-click` to each `ChatMsg` to reveal turns one click at a time. Max 4 turns per slide. Two `<Chat>` blocks in a 2-column grid show two conversations side by side; give the second bot `badge="#cacdf9"` (badge background) so it reads as a different bot.
- `<Stat value="30%" label="...">body</Stat>`: one large number.
- Wrap a markdown list in `<div class="dm-check">` for a checklist with check badges.
- Wrap a markdown table in `<div class="dm-compare">` for a comparison table with the first column as purple row labels.
- Grids: UnoCSS classes, e.g. `<div class="grid grid-cols-3 gap-5 mt-4">`.
- Callout box: `<div class="mt-6 p-4 rounded-xl" style="background: var(--dm-gray)">`, or `var(--dm-navy)` with white text for emphasis.
- Helpers: `dm-muted`, `dm-accent`, `dm-bar`. Colors as CSS vars: `--dm-navy`, `--dm-purple`, `--dm-deep-purple`, `--dm-gray`, `--dm-card`.
- Icons: Phosphor via UnoCSS, e.g. `i-ph-chart-bar-bold`. Write the full class literally in `slides.md`. Browse names at https://icones.js.org/collection/ph.

**Assets**

- Avatars: `curl -s "https://api.dicebear.com/9.x/notionists/svg?seed=<Name>&backgroundColor=e5e6ff" -o public/avatars/<Name>.svg`.
- Brand logos: `https://cdn.jsdelivr.net/npm/simple-icons@13.21.0/icons/<slug>.svg`, then add the brand `fill` to the `<svg>` tag.
- Product screenshots: take them from the vendor's blog or docs page (`og:image` or inline images). Sites with bot protection need Playwright (`playwright-chromium` is installed): load the page, then fetch the image through `page.request`. Note the source page in **Linked content**.
- Images from Google Slides decks: `gws slides presentations pages get` on the slide, then download `pageElements[].image.contentUrl`.
- Resize anything wider than 1600px with PIL before committing.

**Fitting content**: the canvas is 980px wide at 16:9. A two-line title plus three cards of ~45 words each fits. If content runs into the source line, shorten text before shrinking fonts.

## Commands (run from `slides/`)

```bash
npm run dev     # dev server with hot reload and presenter mode
npm run pdf     # export ai-foundations.pdf
npm run pptx    # export to PowerPoint (slides become images)
```


## Review loop (always do this after converting)

1. Sync check: `python3 -I .claude/skills/academy-slides/scripts/check_sync.py slides`.
2. Export PNGs to the scratchpad: `npx --prefix slides slidev export slides/slides.md --format png --output <scratch>/png --timeout 60000 > <scratch>/export.log 2>&1`. Add `--with-clicks` for slides with `v-click` and `--range 4-8` to limit to changed slides. Never print the export log; check it with `grep -c "Vue warn" <scratch>/export.log` (expect 0).
3. Build contact sheets of 8 slides: `python3 -I .claude/skills/academy-slides/scripts/contact_sheet.py <scratch>/png 1 8 <scratch>/sheet_1.png` (numbered `N.png` files; for `--with-clicks` output, build the sheet from the `NNN-MM.png` names), and read them.
4. Check for overflow into the source line, overlapping text, empty areas and broken images or icons. Then read only the titles in order: they tell the story on their own.

## Known pitfalls

- A `source:` value with `: ` in it breaks the YAML when unquoted.
- Global CSS overrides SVG `stroke`/`fill` attributes; use inline `style` in theme SVG components.
- The logo in `theme/components/DmLogo.vue` is an approximation. Replace it with the official SVG when available.

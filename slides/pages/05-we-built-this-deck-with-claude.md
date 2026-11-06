---
tag: Dataminded examples
outline: 5
source: 'Dataminded AI Academy repository: <code>outline.md</code>, <code>.claude/skills/academy-slides</code>. Logos: <a href="https://sli.dev">Slidev</a>, <a href="https://simpleicons.org">Simple Icons</a>'
---


# We built this deck with Claude Code, Slidev and a skill

<div class="grid mt-2" style="grid-template-columns: 0.9fr 1.3rem 1.6fr 1.3rem 0.95fr; gap: 0.3rem">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-list-bullets-bold ico"></span> 1. We write an outline</div>
One section per slide: title, narrative, visual and sources. The outline is the source of truth.
</div>
<div v-click="2" class="arrow"><span class="i-ph-caret-right-bold"></span></div>
<div v-click="2" class="pn">
<div class="hd"><span class="i-ph-robot-bold ico"></span> 2. Claude Code builds the slides</div>
The skill <b>academy-slides</b> is the workflow: one outline section becomes one Slidev slide, in the Dataminded theme. MCP servers bring the sources.
</div>
<div v-click="3" class="arrow"><span class="i-ph-caret-right-bold"></span></div>
<div v-click="3" class="pn">
<div class="hd"><span class="i-ph-arrows-clockwise-bold ico"></span> 3. We review in a loop</div>
A script checks slides against the outline, screenshots show broken layouts, we give feedback in chat.
</div>
</div>

<div v-click="4" class="tools"><span class="tl">Tools used</span><span class="lg"><img src="/img/logos/markdown.svg" alt="Markdown logo">Markdown</span><span class="lg"><img src="/img/logos/claude.svg" alt="Claude Code logo">Claude Code</span><span class="lg"><img src="/img/logos/slidev.svg" alt="Slidev logo">Slidev</span><span class="lg"><img src="/img/logos/mcp.svg" alt="MCP logo">MCP</span><span class="lg"><img src="/img/logos/googleslides.svg" alt="Google Slides logo">Google Slides</span><span class="lg"><img src="/img/logos/python.svg" alt="Python logo">Python</span><span class="lg"><img src="/img/logos/playwright.svg" alt="Playwright logo">Playwright</span></div>

<div v-click="5">
<div class="cap5">The result: a selection of the slides, rendered by Slidev</div>
<img src="/img/deck-mosaic.png" class="w-full rounded-lg shadow-lg" alt="Mosaic of 36 slides of this deck">
</div>

<style>
.pn { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.64rem; line-height: 1.4; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.3rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1.05rem; }
.tools { display: flex; align-items: center; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.7rem; }
.tools .tl { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.05em; margin-right: 0.3rem; }
.lg { display: inline-flex; align-items: center; gap: 0.25rem; padding: 0.1rem 0.5rem 0.1rem 0.3rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 999px; font-size: 0.55rem; font-weight: 700; color: var(--dm-navy); }
.lg img { width: 0.9rem; height: 0.9rem; }
.arrow { display: flex; align-items: center; justify-content: center; color: var(--dm-purple); font-size: 1.2rem; }
.cap5 { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 0.6rem 0 0.3rem; text-transform: uppercase; letter-spacing: 0.05em; }
</style>

<!--
We built this deck with Claude Code, Slidev and a skill that holds the workflow. The result is the deck you are looking at: the slides at the bottom are a selection of its own pages, rendered by Slidev.
Step 1, the outline. For every slide we write a section in outline.md: the title, what we say, what is on the slide, the sources and open questions. A short meta file holds the course goals. The outline is the source of truth. The rule is plain: change the outline first, never edit the slides on their own.
Step 2, Claude Code builds the slides. The project skill academy-slides is the workflow written down: one outline section becomes one Slidev slide, which layouts and components the Dataminded theme offers, and the order of the steps. The writing skills add the rules for action titles, one message per slide and the tone of voice. MCP servers bring the sources: the Knowledge Hub for talks, blogs and courses, and Google Slides for earlier decks. Slidev turns the Markdown into slides with Vue components.
Step 3, the review loop. A Python script checks that every outline section appears as one slide, in the same order and with the same title. Playwright takes screenshots of the rendered slides, so we see text that runs into the source line or a layout that breaks. We review slide by slide and give feedback in chat, for example make the title one line, put the cards under each other or swap two columns.
What this shows: the agent does the repeatable work, a script checks it, and a person reviews it. Nothing here replaces the review. Facts such as the harness landscape on the later slides still carry a verify marker until we have checked them. The deck carries a disclaimer that AI helped to create it.
The mosaic shows 36 of the slides.
-->

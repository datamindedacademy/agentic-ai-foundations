---
theme: ./theme
title: Agentic AI foundations
info: AI Academy module on agentic AI foundations. Generated from Foundations/outline.md, do not edit without updating the outline first.
layout: cover
date: AI Academy
disclaimer: This deck was created with the help of AI (Claude).
outline: 1
---

# Agentic AI foundations

See through the hype: what agentic systems are and how they work

---
tag: Introduction
outline: 2
---

# Four agreements make this session work for everyone

<div class="grid grid-cols-2 gap-5 mt-6">
<Card v-click title="Ask anytime" icon="i-ph-chat-circle-text-bold">

A question in the room usually helps three other people.

</Card>
<Card v-click title="Share your experience" icon="i-ph-users-three-bold">

Most of us already use these tools. That is where the best discussions come from.

</Card>
<Card v-click title="Stay present" icon="i-ph-laptop-bold">

Use the time for the exercises and the discussion.

</Card>
<Card v-click title="What is shared here stays here" icon="i-ph-lock-key-bold">

Examples from client work stay inside this room.

</Card>
</div>

<!--
Before we start, four agreements. Ask questions at any moment, because a question in the room usually helps three other people. Share your own experience: most of you already use these tools, and that is where the best discussions come from. Stay present, so we can use the time for the exercises. Keep the examples from client work in this room.
VERIFY: These four agreements are a first guess by Claude. Check them and replace them with the ones you want to use.
-->

---
tag: Dataminded examples
outline: 3
source: 'imec Atlas case study, Dataminded (internal deck): requirements, architecture and feedback slides'
---

# Most of Atlas is engineering and user feedback

<div v-click="1" class="req">
<div class="pill"><span class="i-ph-magnifying-glass-bold ico"></span><div><b>Users</b> easily find relevant information</div></div>
<div class="pill"><span class="i-ph-lock-key-bold ico"></span><div><b>imec</b> keeps information as closed as necessary, as open as possible</div></div>
</div>

<div v-click="2" class="diag">
<svg viewBox="0 0 940 150" class="w-full">
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" style="fill: none; stroke: #080635; stroke-width: 1.6"/></marker>
</defs>
<circle cx="26" cy="46" r="15" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
<path d="M4,92 C4,56 48,56 48,92" style="fill: none; stroke: #080635; stroke-width: 2"/>
<text x="26" y="118" text-anchor="middle" class="t sm">Researcher</text>
<path d="M60,52 L84,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="88" y="32" width="92" height="40" rx="9" class="eng"/><text x="134" y="56" text-anchor="middle" class="t">Teams chat</text>
<path d="M184,52 L208,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="212" y="32" width="92" height="40" rx="9" class="eng"/><text x="258" y="49" text-anchor="middle" class="t">Gateway</text><text x="258" y="63" text-anchor="middle" class="t sm">+ firewall</text>
<path d="M308,52 L332,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="336" y="22" width="120" height="60" rx="12" style="fill: #543EDC; stroke: #543EDC; stroke-width: 2"/><text x="396" y="49" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Agent</text><text x="396" y="66" text-anchor="middle" style="font-size: 10px; fill: #fff; font-family: DM Sans, sans-serif">LLM, skills, instructions</text>
<path d="M460,52 L484,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-start="url(#ah)" marker-end="url(#ah)"/>
<rect x="488" y="32" width="104" height="40" rx="9" class="eng"/><text x="540" y="56" text-anchor="middle" class="t">Retrieval tools</text>
<path d="M540,76 L540,96" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-start="url(#ah)" marker-end="url(#ah)"/>
<rect x="488" y="100" width="104" height="40" rx="9" class="eng"/><text x="540" y="117" text-anchor="middle" class="t">Document</text><text x="540" y="131" text-anchor="middle" class="t sm">access check</text>
<path d="M596,52 L620,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="624" y="32" width="104" height="40" rx="9" class="eng"/><text x="676" y="56" text-anchor="middle" class="t">Search indexes</text>
<path d="M776,52 L732,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="780" y="32" width="156" height="40" rx="9" class="eng"/><text x="858" y="49" text-anchor="middle" class="t">Ingested data</text><text x="858" y="63" text-anchor="middle" class="t sm">slides, publications, HR</text>
<rect x="640" y="104" width="12" height="12" rx="3" style="fill: #543EDC"/><text x="658" y="114" class="t sm">The agent</text>
<rect x="740" y="104" width="12" height="12" rx="3" style="fill: #fff; stroke: #080635; stroke-width: 1.6"/><text x="758" y="114" class="t sm">Engineering around it</text>
</svg>
</div>

<div class="grid mt-7" style="grid-template-columns: 1fr 1.9fr; gap: 1rem">
<div v-click="3" class="big">
<div class="num">80%</div>
<div class="lbl">of the work is engineering: scalable, secure, connected to data, observable</div>
</div>
<div v-click="3" class="loop">
<div class="step"><div class="when">January session</div><div class="quote">“This is worse than it was in the PoC”</div></div>
<span class="i-ph-arrow-right-bold arr"></span>
<div class="step"><div class="when"><span class="i-ph-arrows-clockwise-bold"></span> Improve</div><div class="quote">Add HR data, better retrieval and agent</div></div>
<span class="i-ph-arrow-right-bold arr"></span>
<div class="step"><div class="when">March session</div><div class="quote">“I’m pleasantly surprised”</div></div>
</div>
</div>

<style>
.req { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 0.8rem; }
.pill { display: flex; align-items: center; gap: 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.5rem 0.9rem; font-size: 0.72rem; line-height: 1.3; color: var(--dm-navy); }
.pill .ico { flex: none; width: 2rem; height: 2rem; padding: 0.4rem; box-sizing: border-box; border-radius: 999px; background: var(--dm-purple); color: #fff; }
.diag { margin-top: 1.3rem; }
.diag .t { font-size: 11px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif; }
.diag .t.sm { font-size: 9.5px; font-weight: 400; fill: #4b4b6b; }
.diag .eng { fill: #fff; stroke: #080635; stroke-width: 1.8; }
.big { background: var(--dm-navy); color: #fff; border-radius: 12px; padding: 0.6rem 0.9rem; display: flex; align-items: center; gap: 0.8rem; }
.big .num { font-size: 2.4rem; font-weight: 800; line-height: 1; color: #fff; }
.big .lbl { font-size: 0.62rem; line-height: 1.35; }
.loop { display: flex; align-items: stretch; gap: 0.4rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.5rem 0.7rem; }
.loop .step { flex: 1; font-size: 0.62rem; line-height: 1.3; color: var(--dm-navy); }
.loop .when { font-weight: 700; color: var(--dm-purple); margin-bottom: 0.15rem; }
.loop .quote { color: var(--dm-navy); }
.loop .arr { align-self: center; color: var(--dm-purple); font-size: 1.1rem; }
</style>

<!--
Atlas is an AI assistant we built for imec, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. imec wants information to stay as closed as necessary and as open as possible.
The solution looks simple on paper. A researcher asks a question in Microsoft Teams. The request passes a gateway with a firewall and reaches the agent. The agent calls retrieval tools, which first check whether the user may see a document and then search indexes that are filled from PTW slides, publications and HR data.
The agent is the purple box, one box in the picture. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering.
The second half of the work is users. Two test sessions shaped the product. In January the first session ended with "This is worse than it was in the PoC". We added HR data and improved retrieval and the agent. In March a user said "I'm pleasantly surprised". A plan for testing and a structured way to collect feedback matter as much as the model.
VERIFY: that we may show the client name imec and the architecture in a training. The diagram is simplified from the full architecture slide.
-->

---
tag: Dataminded examples
outline: 4
source: 'Dataminded Slack and Knowledge Hub (internal): External Content page'
---

# An agent turns Slack shares into curated knowledge

<div class="grid mt-2 items-start" style="grid-template-columns: 1.2fr 9rem 1fr; gap: 1rem">
<div v-click="1">
<img src="/img/slack-shares.png" class="w-full rounded-lg shadow-lg" alt="Slack: Kris Peeters shares a talk by Kent Beck, Jelle De Vleminck replies in the thread with notes">
<div class="cap4"><b>1. Slack</b> Colleagues share talks and articles and discuss them in threads.</div>
</div>
<div v-click="2" class="mid pn3">
<div class="bot"><span class="i-ph-robot-bold"></span></div>
<b>Agent</b>
<ul><li>Reads shared links</li><li>Summarises the content</li><li>Adds a type and tags</li><li>Publishes a card</li></ul>
<span class="i-ph-arrow-right-bold arr"></span>
</div>
<div v-click="3">
<img src="/img/knowledge-hub-external.png" class="rounded-lg shadow-lg" style="max-height: 21.5rem; margin: 0 auto; display: block" alt="Knowledge Hub, External Content page: cards with title, short summary, tags, replies and reactions">
<div class="cap4"><b>2. Knowledge Hub</b> One card per share: summary, tags and the discussion count.</div>
</div>
</div>

<style>
.cap4 { font-size: 0.64rem; line-height: 1.35; color: var(--dm-muted); margin-top: 0.4rem; }
.cap4 b { color: var(--dm-navy); margin-right: 0.3rem; }
.mid { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 0.35rem; margin-top: 0;
}
.pn3 { padding: 0.9rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.7rem; color: var(--dm-navy); }
.mid .bot { width: 2.6rem; height: 2.6rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; }
.mid ul { list-style: none; padding: 0; font-size: 0.6rem; line-height: 1.35; color: var(--dm-muted); display: flex; flex-direction: column; gap: 0.2rem; }
.mid .arr { color: var(--dm-purple); font-size: 1.4rem; margin-top: 0.2rem; }
</style>

<!--
At Dataminded colleagues share talks, articles and tools in Slack all day. The post by Kris Peeters on a talk by Kent Beck is a typical case: a link, a short comment, a thread with seven replies, and Jelle De Vleminck adding his notes from the talk. In a busy channel such a post scrolls out of sight within days.
The agent turns this stream into a curated library. It reads the channel for shared links, opens each link and reads the content, writes a short summary, gives the post a type, such as Tool or Learning, adds tags for themes and technologies, and publishes a card on the External Content page of our Knowledge Hub. Each card shows the source and the date, the title, the summary, how many replies and reactions the post got and who shared it, so the discussion stays attached. The page has search and filters.
This is a good job for an agent. The work is reading and judging: what is this, who is it for, which two sentences matter. It repeats for every post, and a mistake is cheap to fix, because a card can be edited or removed. The same profile appeared on the business process slides.
The building blocks are the ones in this module: tools to read Slack and fetch pages, instructions on what a good summary and a good set of tags look like, and a person who can correct a card.
VERIFY: how the agent runs (schedule, tools, who reviews) and which types and tags it assigns. The screenshots show internal content and colleagues by name.
-->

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

---
tag: Agenda
outline: 6
---

# Today we go from chess computers to agents at work

<div class="grid grid-cols-1 gap-y-4 mt-6">
<Card number="1" title="A short history of AI">From hand-written rules to machine learning to large language models.</Card>
<Card number="2" title="AI systems dissected">The LLM as a token generator, and what turns it into an agent.</Card>
<Card number="3" title="Agentic capabilities">Software delivery, talk to your data and business processes.</Card>
</div>

---
layout: section
outline: 7
---

# A short history of AI

From chess computers to ChatGPT

---
tag: History
outline: 8
source: '<a href="https://en.wikipedia.org/wiki/History_of_artificial_intelligence">History of AI</a>, <a href="https://en.wikipedia.org/wiki/AI_winter">AI winter</a> (Wikipedia). Images: ELIZA conversation (public domain), Deep Blue (James the photographer, CC BY 2.0)'
---

# Rule-based AI saw two hype cycles and two winters

<svg viewBox="0 0 900 175" class="w-full h-38 mt-1">
  <path d="M 20 125 C 90 125, 130 40, 200 35 C 260 30, 290 120, 340 125 C 390 128, 430 40, 500 35 C 560 30, 600 120, 660 125 C 720 128, 800 60, 880 40" style="fill: none; stroke: #543EDC; stroke-width: 3"/>
  <rect x="290" y="136" width="100" height="36" rx="8" style="fill: #E5E6FF"/>
  <rect x="610" y="136" width="100" height="36" rx="8" style="fill: #E5E6FF"/>
  <g style="fill: #543EDC">
    <circle cx="70" cy="113" r="5"/><circle cx="130" cy="62" r="5"/><circle cx="200" cy="35" r="5"/>
    <circle cx="340" cy="125" r="5"/><circle cx="500" cy="35" r="5"/><circle cx="660" cy="125" r="5"/><circle cx="830" cy="49" r="5"/>
  </g>
  <g style="fill: #080635; font-size: 12px; font-weight: 700" text-anchor="middle">
    <text x="62" y="140">1950</text><text x="112" y="36" text-anchor="end">1956</text><text x="200" y="12">1966</text>
    <text x="340" y="151">1974-80</text><text x="500" y="12">1980s</text><text x="660" y="151">1987-93</text><text x="830" y="77">1997</text>
  </g>
  <g style="fill: #4b4b6b; font-size: 11px" text-anchor="middle">
    <text x="62" y="154">Turing test</text><text x="112" y="50" text-anchor="end">Dartmouth</text><text x="200" y="25">ELIZA</text>
    <text x="340" y="165">AI winter</text><text x="500" y="25">Expert systems</text><text x="660" y="165">AI winter</text><text x="830" y="91">Deep Blue</text>
  </g>
</svg>

<div class="grid grid-cols-2 gap-10 mt-1">
<div class="flex items-center gap-4">
<img src="/img/eliza.png" class="h-30 rounded border" style="border-color: var(--dm-card-border)" alt="An ELIZA conversation in a terminal">
<div class="text-xs"><strong>ELIZA (1966)</strong><br><span class="dm-muted">The first chatbot matched patterns and turned sentences into questions. People believed it understood them.</span></div>
</div>
<div class="flex items-center gap-4">
<img src="/img/deep-blue.jpg" class="h-30 rounded" alt="The Deep Blue computer">
<div class="text-xs"><strong>Deep Blue (1997)</strong><br><span class="dm-muted">Beat Kasparov by searching 200 million positions per second with rules from chess experts. It could only play chess.</span></div>
</div>
</div>

<!--
1950: Alan Turing asks "Can machines think?" and proposes the imitation game, later called the Turing test.
1956: the Dartmouth workshop coins the term "artificial intelligence". For decades AI means symbolic AI: humans encode knowledge as rules and search.
1966: Joseph Weizenbaum builds ELIZA at MIT, the first chatbot. It mimics a therapist by matching patterns and turning sentences into questions. People attributed real understanding to it, even though it understood nothing: the "ELIZA effect". Compare with ChatGPT later today.
1974-1980: the first AI winter. Promises were not met, the Lighthill report (UK, 1973) was damning and DARPA cut funding.
1980s: expert systems capture specialist knowledge in thousands of if-then rules. XCON saved its company millions per year and kicked off industry adoption.
Late 1980s-1990s: the second AI winter. Expert systems proved expensive to maintain, hard to update and brittle on unusual input. The market for specialised LISP machines collapsed in 1987.
1997: IBM's Deep Blue beats world chess champion Garry Kasparov. It didn't learn the game: it searched hundreds of millions of positions per second with rules tuned by chess experts. Impressive, but it could only play chess.
Takeaway: the world has too many cases to write a rule for each one. And AI has seen hype and winters before: booms and busts are part of its history.
TODO: Proposals for this slide, pick one or combine (option A is on the slide now):
A. Hype cycles and winters (current). AI has had booms and busts before.
B. ELIZA vs ChatGPT: live ELIZA demo (https://web.njit.edu/~ronkowit/eliza.html), then ask why ChatGPT feels so different. Introduces the "ELIZA effect".
C. Deep Blue (1997) vs AlphaGo (2016): search and expert rules vs learning from games. Bridge to the machine learning slide. Clip: AlphaGo, the movie (https://www.youtube.com/watch?v=WXuK6gekU1Y).
D. Turing's question as an opener: "I propose to consider the question, 'Can machines think?'" (1950), and poll the room.
-->

---
tag: History
outline: 9
source: '<a href="https://www.kaggle.com/c/titanic">Kaggle: Titanic</a>. Diagrams after Aurélien Géron, Hands-On Machine Learning, figures 1-1 and 1-2'
---

# Deterministic logic vs machine learning

<img src="/img/kaggle-titanic.jpg" class="absolute h-8 rounded shadow" style="top: -3.1rem; right: 8rem" alt="Kaggle Titanic competition banner">

<div class="grid grid-cols-2 gap-8 mt-1">
<Card v-click title="Exact logic: a human writes the rules">

```python
if (sex == "female" or age < 12) and pclass in (1, 2):
    survives = True
```

Every exception needs a new rule.

<img src="/img/ml-traditional-approach.png" class="w-full h-44 object-contain mt-2 rounded-lg bg-white" alt="Traditional approach: study the problem, write rules, evaluate, launch, with analyze errors looping back">
</Card>
<Card v-click title="Machine learning: the algorithm learns from examples">

<table class="dm-mini-table !my-1">
<tr><th>Class</th><th>Sex</th><th>Age</th><th>Fare</th><th>Survived</th></tr>
<tr><td>3</td><td>male</td><td>22</td><td>7.25</td><td>no</td></tr>
<tr><td>1</td><td>female</td><td>38</td><td>71.28</td><td>yes</td></tr>
<tr><td>3</td><td>female</td><td>26</td><td>7.93</td><td>yes</td></tr>
</table>

<img src="/img/ml-machine-learning-approach.png" class="w-full h-44 object-contain mt-2 rounded-lg bg-white" alt="Machine learning approach: data feeds train ML algorithm, evaluate solution, launch, with analyze errors looping back">
</Card>
</div>

<style>
.dm-mini-table { font-size: 0.68rem; }
.dm-mini-table th, .dm-mini-table td { padding: 0.15rem 0.5rem; }
</style>

<!--
Example: predict who survived the Titanic. The classic Kaggle dataset has 891 passengers with class, sex, age, fare and whether they survived. 38% survived.
Exact logic: a developer studies the problem and writes the rules. "Women and children first, and the higher classes got to the lifeboats first." Evaluate, analyse the errors, write more rules. The program becomes a long list of rules that is hard to maintain, and it only answers yes or no.
The data shows why rules are hard: 74% of women survived and 19% of men; 63% in first class, 47% in second, 24% in third. Many third-class women died, some first-class men survived. Every exception needs a new rule.
Machine learning flips this: give the algorithm the data and the answers (who survived), and it learns the rules itself. The result is a model that gives a probability: a 17-year-old woman in first class gets a high chance of survival, a 20-year-old man in third class a low one.
When the data changes, retrain the model instead of rewriting the rules.
The trade-off: a model is probabilistic. It is right most of the time, never all of the time, and it is harder to explain why it made a decision.
The schematics are redrawn after Géron, Hands-On Machine Learning, figures 1-1 and 1-2.
-->

---
tag: History
outline: 10
source: 'Schema after <a href="https://www.slideshare.net/slideshow/machine-learning-introduction-to-convolutional-neural-networks/80181738">Machine learning: introduction to convolutional neural networks</a>. Images: cat (Alvesgaspar, CC BY-SA 3.0), dog (CC BY-SA 3.0), Wikimedia Commons'
---

# New possibilities

<div class="grid grid-cols-3 gap-5 mt-2 items-center">
<div v-click="1" class="grid grid-cols-2 gap-2">
<div><img src="/img/cat.jpg" class="w-full h-26 object-cover rounded-lg" alt="A cat"><div class="text-xs font-bold text-center mt-1">cat</div></div>
<div><img src="/img/dog.jpg" class="w-full h-26 object-cover rounded-lg" alt="A dog"><div class="text-xs font-bold text-center mt-1">dog</div></div>
</div>
<div v-click="2">
<div class="text-xs font-bold mb-1">What the computer sees</div>
<div class="grid grid-cols-6 text-[0.6rem] font-mono h-22 rounded overflow-hidden"><div class="flex items-center justify-center" style="background: rgb(37,37,37); color: #fff">37</div><div class="flex items-center justify-center" style="background: rgb(58,58,58); color: #fff">58</div><div class="flex items-center justify-center" style="background: rgb(60,60,60); color: #fff">60</div><div class="flex items-center justify-center" style="background: rgb(62,62,62); color: #fff">62</div><div class="flex items-center justify-center" style="background: rgb(84,84,84); color: #fff">84</div><div class="flex items-center justify-center" style="background: rgb(144,144,144); color: #080635">144</div><div class="flex items-center justify-center" style="background: rgb(41,41,41); color: #fff">41</div><div class="flex items-center justify-center" style="background: rgb(102,102,102); color: #fff">102</div><div class="flex items-center justify-center" style="background: rgb(95,95,95); color: #fff">95</div><div class="flex items-center justify-center" style="background: rgb(110,110,110); color: #080635">110</div><div class="flex items-center justify-center" style="background: rgb(94,94,94); color: #fff">94</div><div class="flex items-center justify-center" style="background: rgb(88,88,88); color: #fff">88</div><div class="flex items-center justify-center" style="background: rgb(28,28,28); color: #fff">28</div><div class="flex items-center justify-center" style="background: rgb(75,75,75); color: #fff">75</div><div class="flex items-center justify-center" style="background: rgb(110,110,110); color: #080635">110</div><div class="flex items-center justify-center" style="background: rgb(52,52,52); color: #fff">52</div><div class="flex items-center justify-center" style="background: rgb(117,117,117); color: #080635">117</div><div class="flex items-center justify-center" style="background: rgb(43,43,43); color: #fff">43</div><div class="flex items-center justify-center" style="background: rgb(6,6,6); color: #fff">6</div><div class="flex items-center justify-center" style="background: rgb(63,63,63); color: #fff">63</div><div class="flex items-center justify-center" style="background: rgb(79,79,79); color: #fff">79</div><div class="flex items-center justify-center" style="background: rgb(134,134,134); color: #080635">134</div><div class="flex items-center justify-center" style="background: rgb(89,89,89); color: #fff">89</div><div class="flex items-center justify-center" style="background: rgb(103,103,103); color: #fff">103</div><div class="flex items-center justify-center" style="background: rgb(18,18,18); color: #fff">18</div><div class="flex items-center justify-center" style="background: rgb(63,63,63); color: #fff">63</div><div class="flex items-center justify-center" style="background: rgb(127,127,127); color: #080635">127</div><div class="flex items-center justify-center" style="background: rgb(144,144,144); color: #080635">144</div><div class="flex items-center justify-center" style="background: rgb(93,93,93); color: #fff">93</div><div class="flex items-center justify-center" style="background: rgb(125,125,125); color: #080635">125</div></div>
<div class="text-[0.65rem] dm-muted mt-1">674 × 900 pixels × 3 colours = 1.8 million numbers</div>
</div>
<div v-click="3" class="p-3 rounded-xl text-xs" style="background: var(--dm-card); border: 1px solid var(--dm-card-border)">
<code class="line-through text-[0.65rem]">if pixel[180, 300] &lt; 50 and pixel[186, 306] &gt; 90: animal = "cat"</code>
<div class="dm-muted mt-2">Move the cat ten pixels or change the light, and the rule breaks.</div>
</div>
</div>

<img v-click="4" src="/img/cnn-cat-dog.png" class="w-full h-42 object-contain mt-4" alt="Pixels go through convolution, pooling and a neural network, which outputs cat or dog">
<div v-click="4" class="text-xs dm-muted text-center">Machine learning: the network learns which pixel patterns mean cat or dog from thousands of labelled photos</div>

<!--
Some problems can't be solved with exact logic at all. Try telling a cat from a dog in a photo.
To a computer a photo is a grid of numbers. This cat photo is 674 × 900 pixels, each with a red, green and blue value between 0 and 255: about 1.8 million numbers. The grid on the slide shows a few grey values from the cat's face.
A rule would have to say something like "if pixel (180, 300) is darker than 50 and pixel (186, 306) is brighter than 90, it's a cat". Move the cat ten pixels, change the light, the angle or the breed, and every pixel changes. Nobody can write these rules.
Machine learning learns them instead. A convolutional neural network (CNN) looks at small patches of pixels. The first layers learn to detect edges, the next layers combine them into shapes such as ears, eyes and whiskers. Pooling shrinks the picture while keeping what matters. A final neural network turns those features into a probability per class: for example 92% cat, 8% dog.
It learns all of this from thousands of labelled photos. Nobody tells it what an ear looks like. The same approach works for speech, handwriting and translation.
-->

---
tag: History
outline: 11
---

# The AI boom

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-5 gap-6 mt-1 items-center">
<div class="col-span-3 flex flex-col gap-2">
<Card title="Compute" class="!h-auto">Gaming made GPUs cheap. GPU compute per dollar doubled every ~2.5 years (2006-2021). AlexNet (2012) trained on two gaming GPUs.</Card>
<Card title="Data" class="!h-auto">Digitisation: ~2 ZB of data created in 2010, ~64 ZB in 2020. On Mechanical Turk, 49,000 people labelled ImageNet's 14 million images.</Card>
<Card title="Algorithms and tooling" class="!h-auto">Better initial weights (Glorot 2010, Sutskever 2013) made deep networks trainable. Open-source TensorFlow (2015) and PyTorch (2016) let everyone build on top.</Card>
</div>
<div class="col-span-2">
<svg viewBox="0 0 400 270" class="w-full h-74">
  <g style="stroke: #080635; stroke-width: 2"><line x1="40" y1="230" x2="390" y2="230"/><line x1="40" y1="230" x2="40" y2="10"/></g>
  <path d="M 40 225 C 120 160, 160 150, 380 148" style="fill: none; stroke: #b9bad6; stroke-width: 3"/>
  <path d="M 40 225 C 130 150, 180 125, 380 120" style="fill: none; stroke: #cacdf9; stroke-width: 3"/>
  <path d="M 40 225 C 150 140, 220 95, 380 85" style="fill: none; stroke: #8a7ae8; stroke-width: 3"/>
  <path d="M 40 225 C 170 130, 260 60, 380 35" style="fill: none; stroke: #543EDC; stroke-width: 4"/>
  <g style="font-size: 12px; font-weight: 700">
    <line x1="55" y1="21" x2="75" y2="21" style="stroke: #543EDC; stroke-width: 4"/><text x="82" y="25" style="fill: #543EDC">Large neural network</text>
    <line x1="55" y1="41" x2="75" y2="41" style="stroke: #8a7ae8; stroke-width: 3"/><text x="82" y="45" style="fill: #6f5ee0">Medium neural network</text>
    <line x1="55" y1="61" x2="75" y2="61" style="stroke: #cacdf9; stroke-width: 3"/><text x="82" y="65" style="fill: #8a7ae8">Small neural network</text>
    <line x1="55" y1="81" x2="75" y2="81" style="stroke: #b9bad6; stroke-width: 3"/><text x="82" y="85" style="fill: #8b8ca8">Traditional ML</text>
  </g>
  <g style="fill: #080635; font-size: 13px; font-weight: 700">
    <text x="215" y="255" text-anchor="middle">Amount of data</text>
    <text x="22" y="120" text-anchor="middle" transform="rotate(-90 22 120)">Performance</text>
  </g>
</svg>
</div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Most ideas behind neural networks are decades old. They only became practical when three things came together.
Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
TODO: VERIFY the IDC figures: some IDC editions give 1.2 ZB for 2010 and 59 ZB for 2020.
-->

---
tag: History
outline: 12
source: '<a href="https://en.wikipedia.org/wiki/Attention_Is_All_You_Need">Attention Is All You Need</a> (Wikipedia). <a href="https://arxiv.org/abs/1706.03762">Vaswani et al. (2017)</a>. RNN schema after <a href="https://www.researchgate.net/figure/Architecture-of-the-RNN-based-text-classification-models_fig1_359067185">ResearchGate</a>'
---

# The problem with text

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-2 gap-8 mt-2">
<Card v-click title="Recurrent network: one word at a time">
<img src="/img/rnn.png" class="w-full h-44 object-contain rounded-lg bg-white my-2" alt="Each word feeds an RNN cell, the cells pass memory to the right, the last cell feeds the output">

Each step reads one word and passes a memory to the next. Slow, and early words fade.
</Card>
<Card v-click title="Transformer (2017): all words at once">
<img src="/img/attention.png" class="w-full h-44 object-contain rounded-lg bg-white my-2" alt="All words feed one attention block where every word connects to every other word">

Attention links every word to every other word directly. All words train in parallel on GPUs.
</Card>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Text is a sequence: the meaning of a word depends on the words around it, sometimes far away. Example: "The keys that the man who visited us last week left on the kitchen table ARE gone." To pick "are" over "is", the model must remember "keys".
A recurrent neural network (RNN) reads text the way we read a sentence aloud: one word at a time. At each step it takes the next word and a memory of everything so far (the hidden state), updates that memory and passes it on. After the last word, the memory is turned into an output: a class (is this review positive?), a translation or the next word.
Two problems: slow, because each step waits for the previous one, so training can't run in parallel on GPUs. And forgetful, because the whole sentence has to fit into one memory that gets overwritten step by step, so early words fade.
2014: Bahdanau and colleagues add attention to RNNs: when generating each word, the model looks back at all input words and weighs how relevant each one is. Better, but still word by word.
2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely: self-attention lets every word look at every other word directly, so "are" connects straight to "keys". Positional encodings keep track of word order.
Because all words are processed at the same time, training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations.
Full architecture diagram: https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png (Yuening Jia, CC BY-SA 3.0)
-->

---
tag: History
outline: 13
---

# The new kid on the block

<div class="grid grid-cols-5 gap-8 mt-3 items-start">
<div class="col-span-2">
<div v-click="1" class="launch">
<div class="flex items-center gap-3 mb-2"><img src="/img/logos/openai.svg" class="h-9" alt="OpenAI logo"><span class="text-xl font-bold" style="color: var(--dm-navy)">ChatGPT</span><span class="date">30 Nov 2022</span></div>
The same kind of model as before, fine-tuned to follow instructions, in a simple chat window. Free for everyone.
</div>
<div v-click="2" class="users">
<div class="ttl">Time to 100 million users</div>
<div class="r"><span class="nm"><img src="/img/logos/openai.svg" alt="OpenAI logo">ChatGPT</span><div class="bar"><div class="fill" style="width: 6.7%"></div></div><span class="mo">2 months</span></div>
<div class="r"><span class="nm"><img src="/img/logos/tiktok.svg" alt="TikTok logo">TikTok</span><div class="bar"><div class="fill" style="width: 30%"></div></div><span class="mo">9 months</span></div>
<div class="r"><span class="nm"><img src="/img/logos/instagram.svg" alt="Instagram logo">Instagram</span><div class="bar"><div class="fill" style="width: 100%"></div></div><span class="mo">30 months</span></div>
</div>
</div>
<img v-click="3" src="/img/ai-labs-vs-software.jpg" class="col-span-3 w-full rounded-xl shadow-lg" alt="OpenAI, Anthropic and Gemini robots wave from behind a wall while panicking software companies crowd together on the other side">
</div>

<style>
.launch { padding: 0.9rem 1.1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-left: 4px solid var(--dm-purple); border-radius: 12px; font-size: 0.82rem; line-height: 1.45; }
.launch .date { margin-left: auto; padding: 0.1rem 0.6rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.62rem; font-weight: 700; white-space: nowrap; }
.users { margin-top: 1rem; padding: 0.9rem 1.1rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 12px; box-shadow: 0 4px 14px rgba(8, 6, 53, 0.06); }
.users .ttl { font-weight: 700; color: var(--dm-navy); font-size: 0.85rem; margin-bottom: 0.7rem; }
.users .r { display: grid; grid-template-columns: 6.6rem 1fr 4.2rem; align-items: center; gap: 0.6rem; margin-bottom: 0.6rem; font-size: 0.75rem; }
.users .r:last-child { margin-bottom: 0; }
.users .nm { display: flex; align-items: center; gap: 0.4rem; font-weight: 700; color: var(--dm-navy); }
.users .nm img { width: 1.2rem; height: 1.2rem; }
.users .bar { height: 1.1rem; background: #f5f4fe; border-radius: 6px; overflow: hidden; }
.users .fill { height: 100%; border-radius: 6px; background: var(--dm-purple); min-width: 0.5rem; }
.users .mo { white-space: nowrap; color: var(--dm-muted); }
</style>

<!--
On 30 November 2022 OpenAI released ChatGPT: the same kind of model, fine-tuned to follow instructions and wrapped in a simple chat interface. Anyone could try it for free.
It reached an estimated 100 million users in two months. For comparison, TikTok took about nine months and Instagram about two and a half years.
TODO: Placeholder slide. Complete the content and turn the title into an action title.
VERIFY: user numbers and comparison (Reuters / UBS, February 2023).
The breakthrough was as much the interface as the model: a chat window made AI accessible to everyone.
-->

---
tag: History
outline: 14
---

# AI gets embraced

<div class="grid grid-cols-3 gap-3 mt-1">
<div class="integ"><div class="integ-img"><img src="/img/integ-claude-welcome.png" alt="Welcome screen of the Claude app: Good evening, with a message box asking how Claude can help"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Chat app</div><div class="font-bold">Claude</div></div></div>
<div class="integ"><div class="integ-img"><img src="/img/integ-m365-copilot.png" alt="Microsoft 365 Copilot app: welcome, how can I help, with a message box and suggested prompts"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Assistant in a work tool</div><div class="font-bold">Microsoft 365 Copilot</div></div></div>
<div class="integ"><div class="integ-img"><img src="/img/integ-copilot-review.png" alt="GitHub Copilot code review: a review comment on a pull request that finds a typo and offers a suggested change"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Agent in a work tool</div><div class="font-bold">GitHub Copilot code review</div></div></div>
<div class="integ"><div class="integ-img"><img src="/img/integ-copilot-pr.png" alt="The Copilot button in the pull request description box offering to generate a summary"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Feature in a product</div><div class="font-bold">GitHub pull requests</div></div></div>
<div class="integ"><div class="integ-img"><img src="/img/integ-rufus.png" alt="Amazon Rufus explaining the difference between trail and road running shoes in the Amazon app"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Chatbot for customers</div><div class="font-bold">Amazon Rufus</div></div></div>
<div class="integ"><div class="integ-img"><img src="/img/integ-sap-joule.png" alt="SAP Joule for Consultants: welcome screen with a message box and suggested prompts"></div><div><div class="text-xs dm-muted font-bold uppercase tracking-wide">Enterprise application</div><div class="font-bold">SAP Joule</div></div></div>
</div>

<style>
.integ { display: flex; flex-direction: column; gap: 0.45rem; padding: 0.5rem 0.6rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.85rem; }
.integ-img { width: 100%; height: 7.2rem; display: flex; align-items: center; justify-content: center; background: #fff; border-radius: 6px; overflow: hidden; border: 1px solid var(--dm-card-border); }
.integ-img img { max-width: 100%; max-height: 100%; object-fit: contain; }
</style>

<!--
ChatGPT made AI visible as a chat window, but most AI now reaches people in other forms. Six real examples, from very visible to invisible.
Chat app: Claude, ChatGPT or Gemini as a separate app. Powerful and general, but the user has to bring the question and copy in the context.
Assistant in a work tool: the AI sits where the work happens and already sees the context. Microsoft 365 Copilot does this in Word, Excel, Outlook and Teams, and Gemini does it in Gmail and Google Docs.
Agent in a work tool: GitHub Copilot code review reads a pull request, finds problems such as a typo that breaks type checking and proposes a fix the developer can apply with one click. It acts on its own and the developer decides.
Feature in a product: the AI disappears behind a button. GitHub writes the summary of a pull request, Notion summarises a page, a CRM drafts a reply. The user does not see a model or a chat at all.
Chatbot for customers: the company puts an assistant in front of its own customers. Amazon Rufus answers product questions from the catalogue, the reviews and the web. This is also where it goes wrong most visibly: a wrong answer here is a wrong answer to a customer.
Enterprise application: business software vendors build an assistant into their products. SAP Joule is the assistant across the SAP portfolio, and Salesforce has Agentforce.
Behind all six sits the same thing: an API call to an LLM. The rest of the session opens that box.
VERIFY: the Claude welcome screen is a Wikimedia screenshot from November 2024 (Claude 3.5 Sonnet) and shows a user name, replace it with a current one. Usage rights of the other screenshots before sharing the deck outside Dataminded: the Amazon press image, the SAP Joule image (from an SAP TechEd workshop repository), the GitHub Docs images (CC BY 4.0) and the Microsoft 365 Copilot image (Microsoft Learn). Check that SAP Joule and Salesforce Agentforce are described correctly.
-->

---
tag: History
outline: 15
source: '<a href="https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/">METR: Measuring AI Ability to Complete Long Tasks</a> (2025)'
---

# AI task length doubles about every seven months

<div class="flex justify-center mt-1">
<img src="/img/metr-long-tasks.jpg" class="h-88" alt="METR chart: time horizon of software engineering tasks LLMs complete 50% of the time, rising from seconds for GPT-2 to almost five hours for Claude Opus 4.5">
</div>

<!--
METR measures how long a software task can be, in human working time, before a model fails at it half of the time: the 50% time horizon.
GPT-2 (2019) and GPT-3 (2020) managed tasks of seconds. GPT-4 (2023) a few minutes. By late 2025 the best models handle tasks that take a human several hours, such as fixing bugs in a small Python library or exploiting a buffer overflow.
Over six years the horizon doubled about every seven months, and the pace sped up in 2024-2025. The chart shows Claude Opus 4.5 at almost five hours, with a wide error bar.
This is the shift from chatting to acting: a model that can keep going for hours can work as an agent. The next chapter shows how that works.
VERIFY: the Claude Opus 4.5 figure, and check whether METR has published a newer chart.
-->

---
tag: History
outline: 16
source: 'Photo: <a href="https://www.aceonline.org/resource/resmgr/ace360/2022/inversions-03.jpg">ACE, American Coaster Enthusiasts</a>'
---

<div class="flex justify-center mt-2">
<img src="/img/rollercoaster.jpg" class="h-[26.5rem] rounded shadow" alt="A rollercoaster train upside down in a corkscrew loop">
</div>

<!--
Since November 2022 the field has not stood still for a single month: new models, new tools, record investments, bold promises and painful setbacks follow each other at high speed.
Ups: every few months a new model beats the previous one, and the tasks AI can take on keep getting longer (previous slide).
Downs: AI-first bets that backfired, pilots without measurable return, hallucinations in the news and talk of a bubble.
Everyone is on the ride, whether they chose it or not. The goal of this session: understand how the ride works, so the loops are less of a surprise.
VERIFY: the photo licence before sharing the deck outside Dataminded.
-->

---
tag: History
outline: 17
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---

# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-8">

| Term | Definition |
|---|---|
| **AI** | Computers doing tasks that normally need human intelligence. |
| **Machine learning** | AI that learns the rules from examples instead of having them programmed. |
| **LLM** | A machine learning model trained on huge amounts of text to predict the next word. |

</div>

<style>
.vocab-table td:first-child { width: 12rem; white-space: nowrap; }
</style>

<!--
Three words that are used interchangeably in the news, but mean different things. Each one sits inside the previous one.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as ELIZA and Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. Deep learning, the neural networks behind the cat and dog example, is part of machine learning.
Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
From here on, the session is about LLMs and the systems built around them.
VERIFY: the Flaticon licence requires attribution to the author.
-->

---
layout: section
outline: 18
---

# AI systems dissected

From token generator to agent

---
layout: section
outline: 19
---

# Large language models

Part 1: the model itself

---
tag: The LLM
outline: 20
---

# LLM architecture

<div class="mt-2">
<svg viewBox="0 0 900 350" class="w-full" style="max-height: 21rem">
<defs><marker id="arr16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--dm-muted)"/></marker></defs>
<g v-click="1">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="55" y="18" text-anchor="middle">Tokens</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="55" y="36" text-anchor="middle">“The cat sat on a”</text>
<rect x="10" y="63" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="79" text-anchor="middle">The</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="92" text-anchor="middle">976</text>
<rect x="10" y="111" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="127" text-anchor="middle">␣cat</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="140" text-anchor="middle">9059</text>
<rect x="10" y="159" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="175" text-anchor="middle">␣sat</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="188" text-anchor="middle">10139</text>
<rect x="10" y="207" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="223" text-anchor="middle">␣on</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="236" text-anchor="middle">402</text>
<rect x="10" y="255" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="271" text-anchor="middle">␣a</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="284" text-anchor="middle">261</text>
</g>
<g v-click="2">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="190" y="18" text-anchor="middle">Embeddings</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="190" y="36" text-anchor="middle">a vector per token</text>
<line x1="104" y1="80" x2="124" y2="80" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.5"/>
<rect x="145" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="160" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="175" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="190" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="84">…</text>
<line x1="256" y1="80" x2="346" y2="80" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="128" x2="124" y2="128" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.5"/>
<rect x="145" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="160" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="190" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="205" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="220" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="132">…</text>
<line x1="256" y1="128" x2="346" y2="128" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="176" x2="124" y2="176" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="145" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="160" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="180">…</text>
<line x1="256" y1="176" x2="346" y2="176" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="224" x2="124" y2="224" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="145" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="160" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="205" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="220" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="228">…</text>
<line x1="256" y1="224" x2="346" y2="224" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="272" x2="124" y2="272" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="145" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="160" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="276">…</text>
<line x1="256" y1="272" x2="346" y2="272" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
</g>
<g v-click="3">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="475" y="18" text-anchor="middle">Neural network</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="475" y="36" text-anchor="middle">billions of parameters</text>
<line x1="360" y1="80" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<circle cx="360" cy="80" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="128" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="176" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="224" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="272" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="70" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="112" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="154" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="196" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="238" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="280" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="70" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="112" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="154" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="196" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="238" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="280" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="72" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="114" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="156" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="198" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="240" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="282" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="72" r="9" fill="var(--dm-purple)"/>
</g>
<g v-click="4">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="770" y="18" text-anchor="middle">Next token</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="770" y="36" text-anchor="middle">probability per token</text>
<line x1="632" y1="72" x2="652" y2="72" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 700; font-family: monospace; fill: var(--dm-navy)" x="705" y="77" text-anchor="end">mat</text>
<rect x="712" y="62" width="148" height="20" rx="4" fill="var(--dm-purple)"/>
<text style="font-size: 12px; font-weight: 700; fill: var(--dm-navy)" x="866" y="77">41%</text>
<line x1="632" y1="114" x2="652" y2="114" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="119" text-anchor="end">floor</text>
<rect x="712" y="104" width="65" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="783" y="119">18%</text>
<line x1="632" y1="156" x2="652" y2="156" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="161" text-anchor="end">chair</text>
<rect x="712" y="146" width="43" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="761" y="161">12%</text>
<line x1="632" y1="198" x2="652" y2="198" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="203" text-anchor="end">bed</text>
<rect x="712" y="188" width="32" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="750" y="203">9%</text>
<line x1="632" y1="240" x2="652" y2="240" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="245" text-anchor="end">sofa</text>
<rect x="712" y="230" width="25" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="743" y="245">7%</text>
<line x1="632" y1="282" x2="652" y2="282" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="287" text-anchor="end">other</text>
<rect x="712" y="272" width="47" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="765" y="287">13%</text>
</g>
<g v-click="5">
<path d="M 770 300 L 770 334 L 55 334 L 55 296" fill="none" stroke="var(--dm-purple)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arr16)"/>
<rect x="300" y="324" width="330" height="20" fill="#fff"/>
<text style="font-size: 12.5px; font-weight: 700; fill: var(--dm-purple)" x="465" y="339" text-anchor="middle">add “mat” to the text and predict the next token</text>
</g>
</svg>
</div>

<!--
A neural network only works with numbers, so the text goes through a few steps before the model can predict anything.
Tokens: the text is split into tokens, pieces of words. "The cat sat on a" becomes five tokens, each with a fixed ID from the model's vocabulary of about 200,000 tokens. Common words are one token, rare words are split into several pieces. In English a token is about three quarters of a word. The ␣ marks the space that belongs to the token.
Embeddings: each token ID is looked up in a table and replaced by a vector, a list of thousands of numbers. Tokens with a similar meaning get similar vectors: "cat" sits close to "dog" and far from "spreadsheet". These vectors are learned during training.
Neural network: the transformer mixes the vectors with attention, so each token carries its context ("bank" next to "river" or next to "account"). The network itself is nothing more than billions of numbers, the parameters. Together they fit in one file.
Output: for every token in the vocabulary, the model gives a probability that it comes next. "mat" is the most likely, but "floor", "chair" and "bed" also get a share.
The model picks one token, usually one of the most likely ones (the temperature decides how adventurous it is), adds it to the text and starts again. A whole answer is generated token by token.
The token IDs are real (OpenAI's o200k tokenizer). The vector values and the probabilities are illustrative.
-->

---
tag: The LLM
outline: 21
---

# Training LLMs

<div v-click="1" class="flex flex-col items-center">
<img src="/img/llm-pretraining.png" class="h-44" alt="Chunk of the internet, ~10TB of text, then 6,000 GPUs for 12 days, ~$2M, then a ~140GB parameters.zip file">
<div class="text-xs dm-muted mt-1">Numbers for Llama 2 70B</div>
</div>

<div v-click="2" class="grid grid-cols-3 gap-5 mt-3">
<Card icon="i-ph-snowflake-bold" title="Frozen">Knowledge stops at the training cut-off.</Card>
<Card icon="i-ph-buildings-bold" title="Generic">No access to the company's own data.</Card>
<Card icon="i-ph-text-aa-bold" title="Text only">Produces text, takes no action.</Card>
</div>

<!--
Pre-training compresses a chunk of the internet into the parameters. For Llama 2 70B: about 10TB of text, 6,000 GPUs for 12 days, about $2M and 1e24 FLOPS, resulting in a parameters file of about 140GB.
After pre-training, the model is fine-tuned with human feedback (RLHF) to become a helpful assistant.
The result is powerful but far from perfect:
- Frozen: the model only knows what was in the training data, up to a cut-off date.
- Generic: it doesn't have the company's own data.
- Text only: it produces text, it doesn't DO anything.
The rest of the session shows how agents work around these limits: RAG and tools for fresh and own data, tools for actions.
-->

---
tag: The LLM
outline: 22
---

# Calling an LLM

<div class="grid grid-cols-2 gap-6 mt-1 api-call">
<div>

<div v-click="1">

```json
// POST https://api.openai.com/v1/chat/completions
{
  "model": "gpt-4.1-mini",
  "messages": [
    { "role": "user",
      "content": "Write a one-line slogan for a bakery." }
  ],
  "temperature": 0.9,
  "reasoning_effort": "low",   // reasoning models only
  "max_completion_tokens": 30,
  "stop": ["\n"],
  "n": 3,
  "stream": false
}
```

</div>

<div v-click="2">

```json
// Response (first of three answers)
{ "choices": [{ "message": { "content": "Fresh from our oven to your table." },
                "finish_reason": "stop" }, ...],
  "usage": { "prompt_tokens": 15, "completion_tokens": 27 } }
```

</div>

</div>
<div v-click="3" class="dm-compare dm-compare-sm">

| Parameter | What it does |
|---|---|
| **model** | Which model generates |
| **messages** | The input text, the prompt |
| **temperature** | Randomness in picking the next token: 0 for facts, higher for creative text |
| **reasoning_effort** | How long a reasoning model thinks before it answers: none to max |
| **max_completion_tokens** | Maximum number of tokens to generate |
| **stop** | Text that ends the generation |
| **n** | Several answers for the same input |
| **stream** | Send tokens as soon as they are generated |

</div>
</div>

<style>
.api-call .slidev-code { font-size: 0.6rem !important; line-height: 1.3 !important; }
.api-call .dm-compare td:first-child { width: 9.5rem; }
</style>

<!--
Behind every AI application sits an HTTP call to a model API. The format OpenAI introduced with its Chat Completions API has become the de facto standard: Mistral, DeepSeek, Google Gemini, Ollama, vLLM and most cloud platforms accept the same request. Switching models often means changing only the URL and the model name.
VERIFY: list of OpenAI-compatible providers.
The model is still the same token generator: it takes the input text and predicts the next token, again and again. The parameters steer how it picks those tokens and when it stops.
Walk through the request:
- model: which model generates. Bigger models are smarter, smaller ones faster and cheaper.
- messages: the input text, the prompt.
- temperature: how much randomness goes into picking the next token. 0 almost always picks the most likely token, which suits facts and extraction. Higher values give more varied, creative text.
- reasoning_effort: reasoning models first generate hidden thinking tokens before the answer. This parameter sets how much: none, minimal, low, medium, high, xhigh or max. More effort gives better answers on hard problems, but is slower and more expensive, because the thinking tokens are billed as output. The response reports them as reasoning_tokens in the usage. Not every model supports every value, and models that do not reason reject the parameter. Anthropic and Google offer the same control under other names (extended thinking, thinking budget).
- max_completion_tokens: the maximum number of tokens to generate, a cap on cost and latency. For reasoning models the cap includes the thinking tokens.
- stop: text that ends the generation as soon as it appears, for example a newline.
- n: generate several answers for the same input, for example three slogans to choose from.
- stream: send the tokens as soon as they are generated, so the user sees the answer appear.
The response holds the generated text, a finish_reason (stop when the model ended by itself, length when it hit max_completion_tokens) and the usage: how many tokens went in and came out. That usage is the bill (slide 29).
VERIFY: reasoning models do not accept every parameter: temperature is often fixed. The reasoning_effort values come from the OpenAI Python SDK (types/shared/reasoning_effort.py), October 2026. Check the Anthropic and Google names.
-->

---
tag: The LLM
outline: 23
source: 'Miller (1956), Cowan (2001). Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval (<a href="https://arxiv.org/abs/2510.05381">arXiv:2510.05381</a>). <a href="https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_628#slide=id.g3db9eacba3a_0_628">PXL deck, slide 40</a>'
---

# An LLM's attention degrades as its context grows

<div class="grid grid-cols-2 gap-8 mt-2 items-center">
<img v-click="1" src="/img/attention-human.png" class="w-full max-h-76 object-contain" alt="Human working memory: performance drops after 3 to 4 items">
<img v-click="2" src="/img/attention-llm.png" class="w-full max-h-76 object-contain" alt="LLM context degradation: performance drops as context length grows">
</div>

<!--
LLMs can't focus on everything at once. They have limited attention, like humans have limited working memory.
Humans: performance stays high up to about 3-4 items in working memory, then drops fast (Miller, 1956; Cowan, 2001).
LLMs: performance drops by 13.9% to 85% as the context grows, even when the right information is retrieved perfectly. The optimal range sits well below the maximum context window.
Consequence: more context is not always better. This is why choosing what goes into the context, context engineering, matters.
VERIFY: Du et al. paper year. The chart says 2024, the arXiv number points to October 2025.
-->

---
tag: The LLM
outline: 24
---

# Reasoning

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div v-click="1" class="rsn mt-1">
<div class="q">“A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?”</div>
<div class="row"><span class="lbl">Direct answer</span><span class="arrow">→</span><span class="ans bad"><span class="i-ph-x-circle-bold"></span> $0.10</span></div>
<div class="row"><span class="lbl">Reasoning model</span><span class="arrow">→</span><span class="think">ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓</span><span class="arrow">→</span><span class="ans good"><span class="i-ph-check-circle-bold"></span> $0.05</span></div>
<div class="text-xs dm-muted" style="margin-left: 9.4rem">hidden thinking tokens, billed as output</div>
</div>

<div v-click="2" class="grid grid-cols-3 gap-4 mt-3">
<Card icon="i-ph-graduation-cap-bold" title="How it learned">Reinforcement learning on maths and code with checkable answers rewards the thinking that leads to the right answer.</Card>
<Card icon="i-ph-check-bold" title="Use for">Maths and logic, code and debugging, planning, long documents, agents choosing the next step.</Card>
<Card icon="i-ph-prohibit-bold" title="Skip for">Lookups, classification, extraction, translation, fast high-volume tasks.</Card>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.rsn { font-size: 0.78rem; }
.rsn .q { font-weight: 700; margin-bottom: 0.5rem; }
.rsn .row { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.4rem; }
.rsn .lbl { width: 8rem; font-weight: 700; flex-shrink: 0; }
.rsn .arrow { color: var(--dm-muted); }
.rsn .think { font-family: monospace; font-size: 0.66rem; color: var(--dm-muted); background: var(--dm-card); border: 1px dashed var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.6rem; }
.rsn .ans { display: inline-flex; align-items: center; gap: 0.3rem; font-weight: 700; padding: 0.2rem 0.6rem; border-radius: 8px; white-space: nowrap; }
.rsn .bad { background: #fde8e8; color: #b42318; }
.rsn .good { background: #e3f6ea; color: #157f3c; }
</style>

<!--
A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer is 10 cents, and it is wrong: then the bat would cost $1.10 and the total $1.20. The right answer is 5 cents. Many people, and a model that answers straight away, give the fast wrong answer.
Under the hood a reasoning model is still the same token generator. The difference: before the answer, it generates a long chain of thought. It writes out the steps, tries an approach, checks it, notices a mistake and corrects itself. Only then does it write the answer. These thinking tokens are usually hidden from the user or shown as a summary.
How it learned this: after pre-training, the model is trained with reinforcement learning on problems with a checkable answer, such as maths and code. Every time the final answer is right, the way of thinking that led to it is rewarded. The model learns by itself to break problems down, to check and to backtrack. OpenAI showed this with o1 (September 2024); DeepSeek published the method openly with R1 (January 2025).
More thinking gives better answers on hard problems: performance grows with the amount of compute spent at answer time, not only during training. That is what reasoning_effort controls (slide 22).
The price: thinking tokens are billed as output tokens and take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
Use it for: maths and logic, code and debugging, planning, analysing long or conflicting documents, and agents that have to decide the next step. Skip it for: lookups, classification, extraction, translation, small talk and anything that has to be fast and cheap at high volume. On simple tasks more thinking does not help, and models can even overthink.
-->

---
tag: The LLM
outline: 25
source: 'Indicative list prices October 2026, n/a: no reliable price found. Prices: <a href="https://benchlm.ai/anthropic/api-pricing">BenchLM</a>, <a href="https://thebriefscript.com/ai-api-price-index/">AI API price index</a>, to verify. Logos: <a href="https://github.com/lobehub/lobe-icons">Lobe Icons</a>'
---

# Commercial models

<table class="models mt-1">
<thead><tr><th>Company</th><th>Tier</th><th>Best for</th><th>Model</th><th>Context window</th><th>Input<br><span class="font-normal">$ per 1M tokens</span></th><th>Output<br><span class="font-normal">$ per 1M tokens</span></th></tr></thead>
<tbody>
<tr><td rowspan="3" class="co"><div class="flex items-center gap-2"><img src="/img/logos/openai.svg" class="h-5 w-5" alt="OpenAI logo"><span class="font-bold whitespace-nowrap">OpenAI</span></div></td><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">GPT-6 Astra</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">GPT-6.1 Sol</td><td>~1M</td><td>$2</td><td>$10</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">GPT-6 Luna</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td rowspan="4" class="co"><div class="flex items-center gap-2"><img src="/img/logos/anthropic.svg" class="h-5 w-5" alt="Anthropic logo"><span class="font-bold whitespace-nowrap">Anthropic</span></div></td><td><span class="tier t1">Flagship</span></td><td class="bf">Hardest problems</td><td class="font-bold whitespace-nowrap">Claude Fable 5.1</td><td>1M</td><td>$10</td><td>$50</td></tr>
<tr><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">Claude Opus 5.5</td><td>1M</td><td>$4</td><td>$20</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">Claude Sonnet 5.5</td><td>1M</td><td>$2</td><td>$10</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">Claude Haiku 5.5</td><td>1M</td><td>$0.10</td><td>$0.50</td></tr>
<tr><td rowspan="3" class="co"><div class="flex items-center gap-2"><img src="/img/logos/gemini.svg" class="h-5 w-5" alt="Google logo"><span class="font-bold whitespace-nowrap">Google</span></div></td><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">Gemini 4 Argon</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">Gemini 3.8 Flash</td><td>~1M</td><td>$0.75</td><td>$3.75</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">Gemini 3.1 Flash-Lite</td><td>~1M</td><td>$0.25</td><td>$1.50</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.66rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.17rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models td.co { border-bottom: 2px solid var(--dm-card-border); background: var(--dm-card); }
.models tr.last td { border-bottom: 2px solid var(--dm-card-border); }
.models .tier { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.models .t1 { background: var(--dm-navy); color: #fff; }
.models .t2 { background: var(--dm-purple); color: #fff; }
.models .t3 { background: var(--dm-lavender); color: var(--dm-navy); }
.models .t4 { background: var(--dm-card); color: var(--dm-navy); border: 1px solid var(--dm-card-border); }
.models td.bf { color: var(--dm-muted); font-size: 0.6rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
.models .chip { display: inline-flex; align-items: center; gap: 0.25rem; margin: 0.08rem 0.5rem 0.08rem 0; white-space: nowrap; }
.models .chip img { height: 0.95rem; width: 0.95rem; }
</style>

<!--
Commercial (closed) models are only available as a service, through an API (slide 28 shows where). The labs do not disclose their size.
Every lab sells its models in tiers. Anthropic, for example: Fable is the flagship, Opus the frontier reasoning model, Sonnet the balanced workhorse, Haiku the fast and cheap one. OpenAI and Google follow the same pattern. The column Best for shows what each tier is good at.
Price is per million tokens, and output costs about five times more than input. Between Claude Haiku and Claude Opus the price differs by a factor of 40: the same task can cost 4 cents or 1.60 dollars.
The context window is the maximum number of tokens per call. About a million tokens is now standard for the frontier, enough for several books or a large codebase.
The frontier tier reasons best on hard problems but is slower and much more expensive. The fast tier is cheap, good for simple, high-volume tasks such as classification, extraction or routing. The balanced tier is the default for most work, including coding and agents.
A common pattern: an agent uses a large model to plan and small models for the many simple steps. Picking the smallest tier that does the job well is the biggest cost lever (slide 29).
Prices change often and usually go down for the same capability. A test on the own use case is the only reliable comparison.
VERIFY: every tier name, context window and price against the official model and pricing pages before each session. The prices and context windows come from third-party aggregators, and the context window per tier is mostly assumed from the family. Fill in the n/a prices (GPT-6 Astra, GPT-6 Luna, Gemini 4 Argon). The Haiku 5.5 price holds for prompts up to 100K tokens.
-->

---
tag: The LLM
outline: 26
---

# Open models

<table class="models mt-2">
<thead><tr><th>Model</th><th>Parameters</th><th>Memory needed<br><span class='font-normal'>4-bit, estimate</span></th><th>Runs on</th><th>Context window</th><th>Licence</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/deepseek.svg" class="h-5 w-5" alt="DeepSeek (China) logo"><span class="font-bold whitespace-nowrap">DeepSeek V4-Pro</span><span class="dm-muted text-xs whitespace-nowrap">DeepSeek (China)</span></div></td><td><span class="whitespace-nowrap">1.6T (49B active)</span></td><td><b class="whitespace-nowrap">~900 GB</b></td><td><span class="whitespace-nowrap">GPU cluster</span></td><td>1M</td><td><span class="lic"><span class="whitespace-nowrap">MIT</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/mistral.svg" class="h-5 w-5" alt="Mistral (France) logo"><span class="font-bold whitespace-nowrap">Mistral Large 3</span><span class="dm-muted text-xs whitespace-nowrap">Mistral (France)</span></div></td><td><span class="whitespace-nowrap">675B (41B active)</span></td><td><b class="whitespace-nowrap">~380 GB</b></td><td><span class="whitespace-nowrap">Multi-GPU server</span></td><td>256K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 235B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">235B (22B active)</span></td><td><b class="whitespace-nowrap">~130 GB</b></td><td><span class="whitespace-nowrap">Two large GPUs</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/openai.svg" class="h-5 w-5" alt="OpenAI logo"><span class="font-bold whitespace-nowrap">gpt-oss-120b</span><span class="dm-muted text-xs whitespace-nowrap">OpenAI</span></div></td><td><span class="whitespace-nowrap">117B (5B active)</span></td><td><b class="whitespace-nowrap">~65 GB</b></td><td><span class="whitespace-nowrap">One large GPU</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/meta.svg" class="h-5 w-5" alt="Meta logo"><span class="font-bold whitespace-nowrap">Llama 4 Scout</span><span class="dm-muted text-xs whitespace-nowrap">Meta</span></div></td><td><span class="whitespace-nowrap">109B (17B active)</span></td><td><b class="whitespace-nowrap">~60 GB</b></td><td><span class="whitespace-nowrap">One large GPU</span></td><td>10M</td><td><span class="lic"><span class="whitespace-nowrap">Llama licence, with limits</span><span class="pill ow">Open weights</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 30B-A3B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">30B (3B active)</span></td><td><b class="whitespace-nowrap">~17 GB</b></td><td><span class="whitespace-nowrap">Laptop with 32 GB</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/gemma.svg" class="h-5 w-5" alt="Google logo"><span class="font-bold whitespace-nowrap">Gemma 3</span><span class="dm-muted text-xs whitespace-nowrap">Google</span></div></td><td><span class="whitespace-nowrap">1B to 27B</span></td><td><b class="whitespace-nowrap">1 to 16 GB</b></td><td><span class="whitespace-nowrap">Laptop</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Gemma terms</span><span class="pill ow">Open weights</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/microsoft.svg" class="h-5 w-5" alt="Microsoft logo"><span class="font-bold whitespace-nowrap">Phi-4</span><span class="dm-muted text-xs whitespace-nowrap">Microsoft</span></div></td><td><span class="whitespace-nowrap">14B</span></td><td><b class="whitespace-nowrap">~9 GB</b></td><td><span class="whitespace-nowrap">Laptop</span></td><td>16K</td><td><span class="lic"><span class="whitespace-nowrap">MIT</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 0.6B to 14B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">0.6B to 14B</span></td><td><b class="whitespace-nowrap">0.4 to 8 GB</b></td><td><span class="whitespace-nowrap">Laptop or phone</span></td><td>32K to 128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
</tbody>
</table>


<style>
.models { width: 100%; font-size: 0.68rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.3rem 0.55rem; }
.models td { padding: 0.26rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models .pill { display: inline-block; padding: 0.05rem 0.55rem; border-radius: 999px; font-size: 0.6rem; font-weight: 700; white-space: nowrap; }
.models .pill.os { background: var(--dm-purple); color: #fff; }
.models .pill.ow { background: var(--dm-navy); color: #fff; }
.models .lic { display: inline-flex; align-items: center; gap: 0.5rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
</style>

<!--
Open-weight models publish the trained parameters. Anyone can download them and run them on own infrastructure: on premise, in an EU data centre or on a laptop. No data leaves the company, and nobody can change or retire the model.
Open weights is not the same as open source. Most open-weight models do not publish their training data or training code, and some licences add limits: Llama, for example, restricts very large companies and certain uses. MIT and Apache 2.0 allow almost everything.
The Licence column says which kind of release it is. Open source means the weights come under an open-source licence such as MIT or Apache 2.0. Open weights means the weights are public, but under the vendor's own terms with limits. Even the open-source ones do not publish their training data, so strictly they are open weights too. Fully open models such as OLMo and Apertus also publish data and code, which makes them auditable, but we left them out here because they are smaller and less capable.
Memory decides where a model runs. Every parameter has to be loaded, so the estimate is simple: compressed to 4 bits (quantised), a model needs about 0.55 GB per billion parameters, plus extra memory for the context. At full precision (16 bits) that becomes 2 GB per billion parameters.
Many large open models are a mixture of experts: only a small part of the parameters (the active parameters) works on each token. That makes them fast, but all parameters still have to fit in memory. The Runs on column translates the memory into hardware: DeepSeek V4-Pro needs a cluster of GPUs, gpt-oss-120b fits on one large GPU, and Gemma, Phi and the small Qwen3 models run on a laptop with Ollama or LM Studio.
Alibaba's Qwen family is one of the most used open-weight families, with sizes from under 1B to over 200B parameters. That is why it has three rows: the 235B flagship, the 30B-A3B mixture of experts that has only 3B active parameters, and the small dense models. Chinese and US labs lead in open weights; Mistral is the European option.
Open-weight models are usually a few months behind the frontier, but close enough for many tasks.
VERIFY: every model name, parameter count, context window and licence against the model cards on Hugging Face, in particular the Qwen version (newer Qwen releases exist), and the context windows of the small Qwen3 models. The memory column is an estimate (0.55 GB per billion parameters at 4-bit), not a measured figure.
-->

---
tag: The LLM
outline: 27
---

# Specialised models

<table class="models mt-2">
<thead><tr><th>Type</th><th>Input → output</th><th>Examples</th><th>Used for</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-image-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Image generation</span></div></td><td><span class="whitespace-nowrap">Text → image</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">GPT Image</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Nano Banana</span></td><td>Marketing visuals, mock-ups</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-video-camera-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Video generation</span></div></td><td><span class="whitespace-nowrap">Text or image → video</span></td><td><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Veo</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Sora</span></td><td>Short clips, product demos</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-microphone-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Speech to text</span></div></td><td><span class="whitespace-nowrap">Audio → text</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Whisper</span><span class="chip"><img src="/img/logos/elevenlabs.svg" alt="ElevenLabs logo">Scribe</span></td><td>Meeting notes, subtitles</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-speaker-high-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Text to speech</span></div></td><td><span class="whitespace-nowrap">Text → audio</span></td><td><span class="chip"><img src="/img/logos/elevenlabs.svg" alt="ElevenLabs logo">ElevenLabs</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI TTS</span></td><td>Voice-overs, read-aloud</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-waveform-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Realtime voice</span></div></td><td><span class="whitespace-nowrap">Audio ↔ audio</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Realtime</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Gemini Live</span></td><td>Voice assistants, call centres</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-dots-nine-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Embeddings</span></div></td><td><span class="whitespace-nowrap">Text → vector</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">text-embedding-3</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Gemini Embedding</span></td><td>Search by meaning, RAG</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lightning-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">System 1 decisions</span></div></td><td><span class="whitespace-nowrap">Text → decision</span></td><td><span class="chip">Jev (TypeSafe AI)</span></td><td>Routing, moderation, triage</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.7rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.3rem 0.6rem; }
.models td { padding: 0.3rem 0.6rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models .pill { display: inline-block; padding: 0.05rem 0.55rem; border-radius: 999px; font-size: 0.62rem; font-weight: 700; white-space: nowrap; }
.models .pill.open { background: var(--dm-navy); color: #fff; }
.models .pill.full { background: var(--dm-purple); color: #fff; }
.models .chip { display: inline-flex; align-items: center; gap: 0.3rem; margin: 0.1rem 0.9rem 0.1rem 0; white-space: nowrap; }
.models .chip img { height: 1.05rem; width: 1.05rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
</style>

<!--
Not every model generates text. Specialised models work with images, video and sound, and they are used the same way: an API call with an input and a few parameters.
Image generation: describe an image in text and the model creates it. Diffusion models start from noise and remove it step by step until the image matches the description. FLUX from the German lab Black Forest Labs has open weights.
Video generation: the same idea over time. Veo and Sora create short clips with sound from a text prompt or a start image.
Speech to text and text to speech: transcribing meetings and calls, or reading text aloud in a natural voice. Whisper is open weight and runs locally.
Realtime voice models listen and talk at the same time, without first converting to text, so a conversation feels natural.
Embedding models turn text into a vector that captures its meaning, the same vectors as on slide 20. They do not generate anything, but they power search by meaning and RAG (later in this session).
System 1 decision models: the newest category. Jev from TypeSafe AI (launched 15 September 2026, founded by former OpenAI researchers) never writes text. It returns a typed decision: a choice, a score or a probability. The name comes from Kahneman's System 1, fast and intuitive thinking, as opposed to the slow System 2 thinking of reasoning models (slide 24). It is meant for the many quick calls around an LLM: routing a request, moderating content, triaging a ticket. TypeSafe claims it is up to 193 times faster and 445 times cheaper than frontier LLMs, but those figures come from the vendor's own tests.
The frontier LLMs increasingly do several of these in one model (multimodal): Gemini reads video, GPT generates images. Specialised models are still often better or cheaper for one task.
VERIFY: the model names, they change every few months. Jev's speed and cost claims are the vendor's own figures.
-->

---
tag: The LLM
outline: 28
---

# Model inference

<table class="models mt-1">
<thead><tr><th>Route</th><th>Examples</th><th>Models</th><th>Why choose it</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-buildings-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Directly from vendor</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google Gemini logo">Google Gemini</span></td><td>The vendor's own models</td><td>Newest models and features first, simplest setup</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-cloud-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Cloud platforms</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/bedrock.svg" alt="AWS Bedrock logo">AWS Bedrock</span><span class="chip"><img src="/img/logos/azureai.svg" alt="Azure AI Foundry logo">Azure AI Foundry</span><span class="chip"><img src="/img/logos/vertexai.svg" alt="Google Vertex AI logo">Google Vertex AI</span></td><td>Several vendors, plus open-weight models</td><td>Existing cloud contract, billing and access control, EU regions, private networking</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-database-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Data platforms</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake Cortex logo">Snowflake Cortex</span></td><td>Several vendors, next to the data</td><td>Governance of the data platform, data does not move</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-shuffle-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Routers</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/openrouter.svg" alt="OpenRouter logo">OpenRouter</span><span class="chip">LiteLLM (self-hosted proxy)</span></td><td>Hundreds of models, one API</td><td>Switch, compare and fall back between models with one key</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lightning-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Open-weight hosting</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/groq.svg" alt="Groq logo">Groq</span><span class="chip"><img src="/img/logos/together.svg" alt="Together AI logo">Together AI</span><span class="chip"><img src="/img/logos/scaleway.svg" alt="Scaleway (EU) logo">Scaleway (EU)</span></td><td>Open-weight models</td><td>Pay per token without own GPUs, often very fast</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-hard-drives-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Self-hosted</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/vllm.svg" alt="vLLM logo">vLLM</span><span class="chip"><img src="/img/logos/ollama.svg" alt="Ollama logo">Ollama</span></td><td>Open-weight models</td><td>Full control, no data leaves the company</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.66rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.12rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models td.co { border-bottom: 2px solid var(--dm-card-border); background: var(--dm-card); }
.models tr.last td { border-bottom: 2px solid var(--dm-card-border); }
.models .tier { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.models .t1 { background: var(--dm-navy); color: #fff; }
.models .t2 { background: var(--dm-purple); color: #fff; }
.models .t3 { background: var(--dm-lavender); color: var(--dm-navy); }
.models .t4 { background: var(--dm-card); color: var(--dm-navy); border: 1px solid var(--dm-card-border); }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
.models .chip { display: inline-flex; align-items: center; gap: 0.25rem; margin: 0.08rem 0.5rem 0.08rem 0; white-space: nowrap; }
.models .chip img { height: 0.95rem; width: 0.95rem; }
</style>

<!--
A model can be reached in several ways. Directly from vendor is the simplest and gets new models and features first.
Most companies already have a cloud contract. AWS Bedrock, Azure AI Foundry and Google Vertex AI resell models from several vendors: Claude is available on all three, GPT on Azure, Gemini on Google. The advantage is the existing billing, access control (IAM), private networking and the choice of an EU region. New models and features sometimes arrive there a little later, and prices can differ slightly.
Data platforms such as Databricks and Snowflake also host models next to the data, under the governance that is already in place.
Routers put hundreds of models behind one API key. OpenRouter is a hosted service; LiteLLM is an open-source proxy a company runs itself to centralise keys, budgets and logging. Useful to compare models and fall back when a provider is down.
Open-weight models do not need own GPUs: inference providers such as Groq and Together AI host them and charge per token. Scaleway does the same on European infrastructure, and so do Fireworks, Hugging Face and OVHcloud.
Or run them yourself: vLLM on own GPU servers, Ollama on a laptop. Full control, but also full responsibility for scaling and updates.
Because most of these routes accept the same OpenAI-style request (slide 22), switching between them often means changing only the URL, the key and the model name.
VERIFY: which vendors each cloud platform offers, and the EU inference providers.
-->

---
tag: The LLM
outline: 29
source: '<a href="https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing">Axios</a>, <a href="https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470">The Register / SemiAnalysis</a>, <a href="https://benchlm.ai/github-copilot/pricing">BenchLM</a>, to verify'
---

# LLM costs

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<table class="models mt-1">
<thead><tr><th>Pricing model</th><th>How it works</th><th>Examples</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-coins-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Pay per token</span></div></td><td>Input, output, reasoning and cached tokens, billed per million</td><td>Anthropic, OpenAI and Gemini APIs, cloud platforms</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-user-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Subscription per user</span></div></td><td>Fixed monthly price, with usage limits that reset every few hours</td><td>Claude Pro and ChatGPT Plus ($20 per month), Claude Max ($100 or $200 for 5 or 20 times more usage)</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-ticket-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Seat plus credits</span></div></td><td>Monthly seat with a pool of credits, extra usage billed at API rates</td><td>GitHub Copilot ($10 Pro, $19 Business per user), Cursor ($20 Pro with a $20 credit pool)</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-check-circle-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Per outcome</span></div></td><td>Pay only when the AI completes the task</td><td>Intercom Fin and Zendesk: per conversation the AI resolves</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lock-key-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Reserved capacity</span></div></td><td>Fixed hourly or monthly fee for guaranteed throughput</td><td>AWS Bedrock provisioned throughput, Azure provisioned throughput units</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-hard-drives-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Own hardware</span></div></td><td>GPU servers bought or rented per hour</td><td>Open-weight models with vLLM or Ollama</td></tr>
</tbody>
</table>

<div class="subsidy mt-3"><div class="i-ph-warning-bold text-xl shrink-0"></div><div><b>The real cost is higher.</b> OpenAI expects to burn about $14 billion in 2026. Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. Prices can rise once the labs have to make a profit.</div></div>

<style>
.models { width: 100%; font-size: 0.64rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.2rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models td.co { border-bottom: 2px solid var(--dm-card-border); background: var(--dm-card); }
.models tr.last td { border-bottom: 2px solid var(--dm-card-border); }
.models .tier { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.models .t1 { background: var(--dm-navy); color: #fff; }
.models .t2 { background: var(--dm-purple); color: #fff; }
.models .t3 { background: var(--dm-lavender); color: var(--dm-navy); }
.models .t4 { background: var(--dm-card); color: var(--dm-navy); border: 1px solid var(--dm-card-border); }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
.models .chip { display: inline-flex; align-items: center; gap: 0.25rem; margin: 0.08rem 0.5rem 0.08rem 0; white-space: nowrap; }
.models .chip img { height: 0.95rem; width: 0.95rem; }
.subsidy { display: flex; gap: 0.7rem; align-items: center; padding: 0.55rem 0.9rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; }
</style>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
There is no single price for AI. How a company pays depends on how it uses it.
Pay per token: the API. Every call is billed on what goes in and out (the usage field, slide 22). Input tokens are everything sent, including the full history on every call. Output tokens cost about five times more. Reasoning models also bill their hidden thinking tokens as output. Cached input, a repeated start of the prompt, costs about a tenth. Batch requests that can wait 24 hours get about half off.
Subscription per user: the chat apps. Claude Pro and ChatGPT Plus cost about $20 a month. Claude Max costs $100 or $200 for five or twenty times the Pro usage. The limits reset in a rolling five-hour window, with an extra weekly cap. Team and enterprise plans are priced per seat.
Seat plus credits: most coding tools. GitHub Copilot costs $10 a month (Pro) or $19 per user (Business). Since June 2026 every seat includes monthly AI credits, consumed at the models' API rates, and extra usage is billed per credit. Before that, Copilot counted premium requests at $0.04 each above the allowance. Cursor's $20 Pro plan includes a $20 credit pool; picking expensive models drains it faster.
Per outcome: some customer-service platforms charge only when the AI resolves a conversation (Intercom Fin, Zendesk). Still rare: only about 5% of AI products price this way.
Reserved capacity: for large, steady volumes, cloud platforms rent dedicated model capacity for a fixed fee (Bedrock provisioned throughput, Azure PTUs). Only worth it at a high, constant load, roughly above half of the reserved capacity.
Own hardware: open-weight models on own or rented GPUs. No per-token price, but the cost of the GPUs, power and people.
The real cost is higher than the price. The labs are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios). Subscriptions are subsidised most: according to SemiAnalysis, Claude subscriptions take up 42% of Anthropic's inference compute but bring in only 10% of its revenue, and a fully used ChatGPT Pro subscription can cost OpenAI far more in compute than its price.
At the same time, the price for the same capability keeps falling, by 5 to 10 times a year, and some API inference is already profitable. The risk is less in the API price than in flat-rate subscriptions: build a business case that still works if prices go up.
VERIFY: all prices and plan details against the official pricing pages (claude.com/pricing, github.com/features/copilot/plans, cursor.com/pricing, openai.com/chatgpt/pricing). The sources are mostly secondary. Check the ChatGPT Plus price, the Copilot AI credit allowances, and the SemiAnalysis figures in the original report. Anthropic's profitability is unclear: Axios reports both a positive margin for 2025 and losses.
-->

---
tag: The LLM
outline: 30
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---

# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-6">

| Term | Definition |
|---|---|
| **Token** | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens. |
| **Context window** | The maximum number of tokens a model can handle in one call: instructions, input and answer together. |
| **Frontier model** | One of the most capable models of the moment, such as GPT, Claude or Gemini. Closed, only available through an API. |
| **Open weights model** | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure. |
| **SLM** | Small language model: small enough to run on a laptop, phone or edge device. |

</div>

<style>
.vocab-table td:first-child { width: 13rem; white-space: nowrap; }
</style>

<!--
A recap of the terms from the last slides, before moving from the model to the systems built around it.
Token: the unit the model reads and writes. In English a token is about three quarters of a word; Dutch and code take more tokens per word. Context windows, usage and prices are all counted in tokens.
Context window: the maximum number of tokens a model can handle in one call, the instructions, the input and the generated answer together. Today that ranges from about 16K for small models to a million tokens or more for frontier models.
Frontier model: one of the most capable models of the moment, from labs like OpenAI, Anthropic and Google. The weights stay closed, so the model is only available through the provider's API or a cloud platform.
Open weights model: the trained parameters are published, so the model can be downloaded and run on own infrastructure, for example to keep data inside the EU. Examples: Llama, Mistral, DeepSeek, gpt-oss.
SLM (small language model): a model small enough to run on a laptop, phone or edge device. Examples: Gemma, Phi.
-->

---
layout: section
outline: 31
---

# Agents

Part 2: from model to agent

---
tag: From LLM to agent
outline: 32
---

# From LLM to chatbot

<div class="cb mt-3">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>What is a data product?</div></div></div><div class="dir request">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini", "messages": [</div><div class="ln ">  { "role": "system", "content": "You are a helpful assistant." },</div><div class="ln new">  { "role": "user", "content": "What is a data product?" } ] }</div></div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>A dataset with a clear owner, documentation and quality guarantees.</div></div></div><div class="dir response">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "content": "A dataset with a clear owner, documentation and quality guarantees.",</div><div class="ln ">  "usage": { "prompt_tokens": 18, "completion_tokens": 20 } }</div></div></div>
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>Give an example for a webshop.</div></div></div><div class="dir request">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini", "messages": [</div><div class="ln old">  { "role": "system", "content": "You are a helpful assistant." },</div><div class="ln old">  { "role": "user", "content": "What is a data product?" },</div><div class="ln old">  { "role": "assistant", "content": "A dataset with a clear owner, documentation and quality guarantees." },</div><div class="ln new">  { "role": "user", "content": "Give an example for a webshop." } ] }</div></div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>An orders data product: all webshop orders in one table, refreshed daily and owned by the sales team.</div></div></div><div class="dir response">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "content": "An orders data product: all webshop orders in one table, refreshed daily and owned by the sales team.",</div><div class="ln ">  "usage": { "prompt_tokens": 47, "completion_tokens": 23 } }</div></div></div>
</div>

<style>
.cb { display: flex; flex-direction: column; gap: 0.7rem; }
.cb .row { display: grid; grid-template-columns: 14rem 1.6rem 1fr; gap: 0.7rem; align-items: center; }
.cb .dir { text-align: center; color: var(--dm-muted); font-weight: 700; }
.cb .bub { display: flex; gap: 0.4rem; align-items: flex-start; font-size: 0.58rem; line-height: 1.3; padding: 0.3rem 0.5rem; border-radius: 10px; }
.cb .bub img { width: 1.2rem; height: 1.2rem; border-radius: 999px; flex-shrink: 0; }
.cb .bub .who { font-size: 0.48rem; color: var(--dm-muted); }
.cb .bub.user { background: var(--dm-purple); color: #fff; }
.cb .bub.user .who { color: #e5e6ff; }
.cb .bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); }
.cb .code { font-family: monospace; font-size: 0.5rem; line-height: 1.45; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.3rem 0.55rem; white-space: pre-wrap; }
.cb .ln.c { color: var(--dm-muted); }
.cb .ln.old { color: #9a9ab0; }
.cb .ln.new { background: #e5e6ff; color: var(--dm-navy); font-weight: 700; border-radius: 3px; }
</style>

<!--
The model has no memory. Every API call stands on its own (slide 22). A chatbot creates the illusion of a conversation by keeping the history itself and sending all of it with every new question.
Turn 1: Sofie asks what a data product is. The application sends one request with two messages: the system prompt with the instructions and her question. The response is one assistant message. The model can answer this from what it learned in pre-training.
Turn 2: she asks "Give an example for a webshop." On its own that question means nothing: an example of what? So the application sends the system prompt, her first question, the first answer and the new question. Only the last message is new; the rest is resent.
Watch the prompt tokens: 18 in the first call, 47 in the second. Every turn the list gets longer, so long conversations get slower and more expensive (input tokens, slide 29), and when the list no longer fits in the context window the chatbot starts to forget the start of the conversation.
This works because the question only needs general knowledge. As soon as Sofie asks about her own company's data, such as last quarter's revenue, the model cannot know the answer. That needs tools (slide 34).
The token counts and the answers are illustrative.
-->

---
tag: From LLM to agent
outline: 33
---

# Components of a chatbot

<div class="grid mt-1" style="grid-template-columns: 1fr 19rem; gap: 1.2rem; align-items: center">
<div class="schema">
<img v-click="1" src="/img/schema-entrypoint.png" class="el" style="height: 4.6rem; margin-top: 4.2rem" alt="Entrypoint: a person pointing at a search">
<div v-click="1" class="arr-wrap" style="margin-top: 5rem"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<div class="grp agent">
<div class="flex items-start gap-1">
<div class="grp harness">
<div class="flex flex-col items-center">
<img v-click="2" src="/img/schema-orchestration.png" class="el" style="height: 5.8rem" alt="Orchestration: a figure with a top hat">
<div v-click="2" class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.5rem; height: 2.6rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">load</span></div>
<img v-click="2" src="/img/schema-memory.png" class="el" style="height: 5rem" alt="Memory: a database with a lock">
</div>
</div>
<div v-click="3" class="arr-wrap" style="margin-top: 3.4rem"><div class="arr"><div class="lbl">full context</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<img v-click="3" src="/img/schema-llm.png" class="el" style="height: 4.6rem; margin-top: 2.6rem" alt="LLM: a cloud with a key">
</div>
</div>
</div>
<div class="flex flex-col gap-3">
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-stack-bold"></span> The context grows every turn</div>
<div class="flex items-end gap-2">
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div></div><div class="slbl">turn 1</div></div>
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div></div><div class="slbl">turn 2</div></div>
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div></div><div class="slbl">turn 3</div></div>
</div>
<div class="text-xs dm-muted mt-2">After every turn the orchestration stores the full list in memory, one record per session.</div>
</div>
<div v-click="5" class="ctx-part">
<div class="hd"><span class="i-ph-arrow-counter-clockwise-bold"></span> Resume a session</div>
<div class="text-xs">Load the stored context from memory, add the new question and send it all to the LLM again.</div>
</div>
</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.grp { position: relative; padding: 1.2rem 0.6rem 0.5rem; }
.grp > .frame { position: absolute; inset: 0; border: 1.5px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.agent { padding: 1.3rem 0.7rem 0.6rem; }
.grp.harness { padding: 1.3rem 0.7rem 0.5rem; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp.harness .grp-lbl { white-space: normal; line-height: 1.25; }
.grp-lbl { position: absolute; top: 0.25rem; left: 0.6rem; font-size: 0.55rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.schema .lbl { font-size: 0.52rem; color: var(--dm-muted); }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.45rem; }
.stk { display: flex; flex-direction: column; align-items: center; gap: 0.2rem; }
.stk .chips { display: flex; flex-direction: column; gap: 2px; }
.stk .chip { width: 4.4rem; font-size: 0.46rem; text-align: center; padding: 1px 0; border-radius: 4px; }
.chip.s { background: var(--dm-navy); color: #fff; }
.chip.u { background: var(--dm-purple); color: #fff; }
.chip.a { background: #e5e6ff; color: var(--dm-navy); }
.stk .slbl { font-size: 0.55rem; color: var(--dm-muted); }
</style>

<!--
Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (slide 22). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
Because of that, a session can be resumed later. When a user reopens an old chat in ChatGPT or Claude, the application loads the stored messages, adds the new question and sends everything to the model again. The model itself never remembered anything.
When the context grows too long for the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session.
This one cannot act yet; tools come on the next two slides.
The next slides add the other building blocks of the schema: tools and internal knowledge.
-->

---
tag: From LLM to agent
outline: 34
---

# Accessing the outside world

<div class="cb mt-1">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>What was net revenue per region last quarter, compared to target?</div></div></div><div class="dir">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini",</div><div class="ln new">  "tools": [{ "type": "function", "function": { "name": "run_sql", "description": "Run a SQL query on the sales data", "parameters": {…} } }],</div><div class="ln ">  "messages": [</div><div class="ln ">    { "role": "system", "content": "You answer questions about sales data." },</div><div class="ln new">    { "role": "user", "content": "What was net revenue per region last quarter, compared to target?" } ] }</div></div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-gear-six-bold ico"></span><div><div class="who">LLM, not shown to Sofie</div>Asks to run the tool run_sql with a query.</div></div></div><div class="dir">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "tool_calls": [{ "id": "call_1", "function": { "name": "run_sql",</div><div class="ln new">    "arguments": { "query": "SELECT region, SUM(revenue), MAX(target) FROM sales WHERE quarter = '2026-Q3' GROUP BY region" } } }] }</div><div class="ln ">"finish_reason": "tool_calls"</div></div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-database-bold ico"></span><div><div class="who">Harness, not shown to Sofie</div>Runs the query and sends back the result.<table class="mini"><tr><td>Benelux</td><td>4.2</td><td>4.1</td></tr><tr><td>France</td><td>2.4</td><td>2.7</td></tr></table></div></div></div><div class="dir">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini",</div><div class="ln old">  "tools": [ run_sql ],</div><div class="ln ">  "messages": [</div><div class="ln old">    { "role": "system", "content": "You answer questions about sales data." },</div><div class="ln old">    { "role": "user", "content": "What was net revenue per region last quarter, compared to target?" },</div><div class="ln old">    { "role": "assistant", "tool_calls": [ call_1: run_sql(query) ] },</div><div class="ln new">    { "role": "tool", "tool_call_id": "call_1", "content": "region,revenue,target\nBenelux,4.2,4.1\nFrance,2.4,2.7" } ] }</div></div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%).</div></div></div><div class="dir">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "content": "Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%)." }</div><div class="ln ">"finish_reason": "stop"</div></div></div>
</div>

<style>
.cb { display: flex; flex-direction: column; gap: 0.5rem; }
.cb .row { display: grid; grid-template-columns: 14rem 1.6rem 1fr; gap: 0.7rem; align-items: center; }
.cb .dir { text-align: center; color: var(--dm-muted); font-weight: 700; }
.cb .bub { display: flex; gap: 0.4rem; align-items: flex-start; font-size: 0.56rem; line-height: 1.3; padding: 0.3rem 0.5rem; border-radius: 10px; }
.cb .bub img { width: 1.2rem; height: 1.2rem; border-radius: 999px; flex-shrink: 0; }
.cb .bub .who { font-size: 0.47rem; color: var(--dm-muted); }
.cb .bub.user { background: var(--dm-purple); color: #fff; }
.cb .bub.user .who { color: #e5e6ff; }
.cb .bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); }
.cb .bub.step { background: #fff; border: 1px dashed var(--dm-card-border); }
.cb .bub .ico { font-size: 1.1rem; color: var(--dm-purple); flex-shrink: 0; }
.cb .mini { margin-top: 0.2rem; font-size: 0.48rem; border-collapse: collapse; }
.cb .mini td { padding: 0 0.4rem 0 0; border: none; background: none; }
.cb .code { font-family: monospace; font-size: 0.48rem; line-height: 1.42; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.28rem 0.55rem; white-space: pre-wrap; }
.cb .ln.c { color: var(--dm-muted); }
.cb .ln.old { color: #9a9ab0; }
.cb .ln.new { background: #e5e6ff; color: var(--dm-navy); font-weight: 700; border-radius: 3px; }
</style>

<!--
Back to Sofie's question from the talk to your data module: net revenue per region last quarter. A bare LLM cannot know this (slide 32). With a tool it can.
Step 1: the harness sends her question as before, plus a list of tools the model may use. Here one tool: run_sql, with a name, a description and a JSON schema of its parameters. The model only sees this description, never the database itself.
Step 2: the model does not answer. It returns a tool call: run the tool run_sql with this SQL query. The finish_reason tool_calls tells the harness that it has work to do. In the real API the arguments arrive as a JSON string.
Step 3: the harness, not the model, runs the query on the sales database and sends a new request: the full history, the tool call and a new message with role tool that holds the result.
Step 4: now the model has the numbers in its context and writes the answer for Sofie. Steps 2 and 3 stay invisible to her.
This is the key idea of tools: the model only decides which tool to call with which input. The harness executes it, and decides what is allowed: a read-only user, only certain tables, approval before anything is changed.
The numbers and the query are illustrative.
-->

---
tag: From LLM to agent
outline: 35
---

# Harness and agent

<div class="grid mt-1" style="grid-template-columns: 1fr 18rem; gap: 1.2rem; align-items: center">
<div class="schema">
<img src="/img/schema-entrypoint.png" class="el" style="height: 3.8rem; margin-top: 9.5rem" alt="Entrypoint: a person pointing at a search">
<div class="arr-wrap" style="margin-top: 10rem"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<div class="grp agent">
<div v-click="2" class="frame"><div class="grp-lbl">Agent</div></div>
<div class="flex items-start gap-1">
<div class="grp harness">
<div v-click="1" class="frame"><div class="grp-lbl">Harness</div></div>
<div class="flex flex-col items-center">
<img src="/img/schema-tools.png" class="el" style="height: 3.8rem" alt="Tools: a gear">
<div class="varr"><span class="lbl">result</span><svg viewBox="0 0 30 60" style="width: 1.4rem; height: 2rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">call</span></div>
<img src="/img/schema-orchestration.png" class="el" style="height: 4.8rem" alt="Orchestration: a figure with a top hat">
<div class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.4rem; height: 2rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">load</span></div>
<img src="/img/schema-memory.png" class="el" style="height: 4rem" alt="Memory: a database with a lock">
</div>
</div>
<div class="arr-wrap" style="margin-top: 8.6rem"><div class="arr"><div class="lbl">context + tools</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer or tool call</div></div></div>
<img src="/img/schema-llm.png" class="el" style="height: 3.8rem; margin-top: 8.1rem" alt="LLM: a cloud with a key">
</div>
</div>
</div>
<div class="flex flex-col gap-3">
<div v-click="3" class="ctx-part">
<div class="hd"><span class="i-ph-eye-bold"></span> Eyes: read the world</div>
<div class="text-xs">Query a database, search the web, read files and documents.</div>
</div>
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-hand-bold"></span> Hands: change the world</div>
<div class="text-xs">Send an email, update a CRM record, create a ticket, run code.</div>
</div>
<div v-click="5" class="ctx-part navy">Tools make the agent agentic: it no longer only talks, it looks things up and acts.</div>
</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.grp { position: relative; padding: 1.6rem 0.7rem 0.6rem; }
.grp > .frame { position: absolute; inset: 0; border: 3px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.harness { padding: 1.7rem 0.8rem 0.6rem; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp-lbl { position: absolute; top: 0.25rem; left: 0.6rem; font-size: 0.8rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.schema .lbl { font-size: 0.5rem; color: var(--dm-muted); }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; }
.ctx-part.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
</style>

<!--
The same schema as slide 33, with one new building block on top: tools.
The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent. On the slide the Harness box appears on the first click, the Agent box on the second.
Tools give the agent eyes and hands. Eyes to read the world: query a database, search the web, read files. Hands to change it: send an email, update a record, create a ticket, run code.
That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
-->

---
tag: From LLM to agent
outline: 36
---

# Agentic flow

<div class="mt-1">
<svg viewBox="0 0 960 490" class="w-full" style="max-height: 22rem">
<defs><marker id="ah34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker></defs>
<g v-click="10"><path d="M198,82 Q198,74 206,74 L332.0,74 Q340.0,74 340.0,68 Q340.0,74 348.0,74 L474,74 Q482,74 482,82" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="340.0" y="60" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Harness</text></g>
<g v-click="11"><path d="M198,44 Q198,36 206,36 L497.0,36 Q505.0,36 505.0,30 Q505.0,36 513.0,36 L804,36 Q812,36 812,44" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="505.0" y="22" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text></g>
<line x1="70" y1="116" x2="70" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="18" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="70" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">User</text>
<line x1="250" y1="116" x2="250" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="198" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="250" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Server</text>
<line x1="430" y1="116" x2="430" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="378" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="430" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Tool</text>
<line x1="760" y1="116" x2="760" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="708" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="760" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">LLM</text>
<g v-click="1"><path d="M70,148 L250,148" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="160.0" y="132" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Question</text><text x="160.0" y="144" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">“How many orders did we have yesterday?”</text></g>
<g v-click="2"><path d="M250,208 L760,208" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="192" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tools</text><text x="595" y="204" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">messages + tool list (run_sql)</text></g>
<g v-click="3"><path d="M760,254 L250,254" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="238" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: tool call</text><text x="595" y="250" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">run_sql(“SELECT count(*) FROM orders …”)</text></g>
<g v-click="4"><path d="M250,296 L430,296" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="340" y="280" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Run the tool</text><text x="340" y="292" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute the query</text></g>
<g v-click="5"><path d="M430,336 L250,336" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="340" y="320" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Result</text><text x="340" y="332" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284</text></g>
<g v-click="6"><path d="M250,370 L760,370" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="364" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tool result</text></g>
<g v-click="7"><path d="M760,412 L250,412" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="396" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: text</text><text x="595" y="408" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">“We had 1,284 orders yesterday.”</text></g>
<g v-click="8"><path d="M250,458 L70,458" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="160.0" y="452" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Answer to the user</text></g>
<g v-click="9"><path d="M830,196 Q838,196 838,204 L838,301.0 Q838,309.0 846,309.0 Q838,309.0 838,317.0 L838,414 Q838,422 830,422" style="fill: none; stroke: #543EDC; stroke-width: 2"/><text x="854" y="307.0" text-anchor="start" style="font-size: 13px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif"><tspan x="854" dy="0">Agent</tspan><tspan x="854" dy="15">loop</tspan></text></g>
</svg>
</div>

<!--
Everything from the previous slides comes together in one sequence of requests and responses, shown with an example.
The user asks: "How many orders did we have yesterday?" The server sends the LLM a request with the context and the list of tools (slide 35).
The LLM responds with a tool call, run_sql, instead of an answer. The server runs the query, gets 1284 and adds the result to the context.
The harness sends a second request with the whole context, including the result. This time the LLM responds in text and the harness passes the answer to the user. The loop repeats until the LLM answers in text; coding agents easily run dozens of passes in one turn.
Every pass is a full LLM call with the whole context, so cost and time grow with every tool call. That is why harnesses limit the number of steps, summarise long contexts and ask for approval before risky tools. Around this loop sits the session: context is loaded from and stored in memory (slide 33).
-->

---
tag: From LLM to agent
outline: 37
---

# Tool types

<div class="grid grid-cols-3 gap-4 mt-2">
<div class="pn" v-click="1">
<div class="hd"><span class="i-ph-toolbox-bold ico"></span> Built-in tools</div>
<div class="text-xs mb-2">Ready-made by the model provider or the harness. The model is trained to use them well.</div>
<div class="tl"><b>bash</b> <span class="dm-muted">run shell commands</span></div><div class="tl"><b>text editor</b> <span class="dm-muted">read and edit files</span></div><div class="tl"><b>web search</b> <span class="dm-muted">search with cited sources</span></div><div class="tl"><b>web fetch</b> <span class="dm-muted">read a web page or PDF</span></div><div class="tl"><b>code execution</b> <span class="dm-muted">run Python in a sandbox</span></div><div class="tl"><b>tool search</b> <span class="dm-muted">find the right tool among thousands</span></div><div class="tl"><b>memory</b> <span class="dm-muted">save notes across sessions</span></div><div class="tl"><b>computer use</b> <span class="dm-muted">click and type on a screen</span></div>
</div>
<div class="pn" v-click="2">
<div class="hd"><span class="i-ph-code-bold ico"></span> Custom tools</div>
<div class="text-xs mb-2">Own code, described with a name, a description and an input schema.</div>
<div class="code">@tool<br>def run_sql(query: str) -&gt; str:<br>&nbsp;&nbsp;&nbsp;&nbsp;"""Run a read-only SQL query on the<br>&nbsp;&nbsp;&nbsp;&nbsp;sales data and return the rows."""<br>&nbsp;&nbsp;&nbsp;&nbsp;return warehouse.execute(query)</div>
<div class="text-xs mt-2">The framework turns the function name, the docstring and the type hints into the tool description the model sees.</div>
</div>
<div class="pn" v-click="3">
<div class="hd"><img src="/img/logos/mcp.svg" class="w-4 h-4" alt="MCP logo"> Tools from MCP servers</div>
<div class="text-xs mb-2">Built and maintained by the company behind the target system. Connect once; the vendor keeps the tools up to date.</div>
<div><span class="chip"><img src="/img/logos/github.svg" alt="GitHub logo">GitHub</span><span class="chip"><img src="/img/logos/atlassian.svg" alt="Atlassian logo">Atlassian</span><span class="chip"><img src="/img/logos/notion.svg" alt="Notion logo">Notion</span><span class="chip"><img src="/img/logo-databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logo-snowflake.svg" alt="Snowflake logo">Snowflake</span></div>
<div class="text-xs mt-2 dm-muted">Only connect servers from parties that are trusted: their tools run with the user's access.</div>
</div>
</div>

<style>
.pn { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.35rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.pn.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
.chip { display: inline-flex; align-items: center; gap: 0.25rem; padding: 0.08rem 0.45rem; margin: 0.12rem 0.2rem 0.12rem 0; border-radius: 999px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.58rem; white-space: nowrap; }
.chip img { width: 0.85rem; height: 0.85rem; }
.code { font-family: monospace; font-size: 0.52rem; line-height: 1.45; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.55rem; white-space: pre; }
.tl { font-size: 0.6rem; padding: 0.12rem 0; border-bottom: 1px solid var(--dm-card-border); }
</style>

<!--
Built-in tools come with the model or the harness. Anthropic, for example, publishes bash, a text editor, web search, web fetch, code execution, tool search, a memory tool and computer use. Some run on Anthropic's servers (web search, web fetch, code execution, tool search): the result comes back in the same response. Others run in the application (bash, text editor, memory, computer use): Anthropic defines the schema and trains the model on it, the application executes the call.
Tool search matters once an agent has many tools: instead of putting thousands of tool descriptions in the context, the agent searches for the right one and loads only that.
Custom tools are own code: a Python function, an internal API. The tool definition is a name, a description and an input schema. Frameworks such as Pydantic AI generate that definition from the function: name, docstring and type hints. The description is what the model reads to decide when to call the tool, so it deserves the same care as a prompt.
Tools from MCP servers are built and maintained by the company behind the target system: GitHub, Atlassian, Notion, Databricks, Snowflake and hundreds more. Connect once, and the vendor keeps the tools in line with its own product. The next slide shows how MCP works.
MCP tools run with the access of the connected user. Anthropic's docs warn to connect only to servers that are trusted and to review their security practices first.
VERIFY: the list of companies with an official remote MCP server.
-->

---
tag: From LLM to agent
outline: 38
---

# Model context protocol

<div class="flex flex-col gap-2 mt-1">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-plugs-bold ico"></span> The problem: every system has its own interface, and it keeps changing</div>
<div class="grid items-center gap-4" style="grid-template-columns: 1.3fr 1fr 1fr">
<div>REST endpoints, SDKs, authentication, pagination: complex, and they change with every release. Without a standard, every agent builds and maintains an integration with every system. Ideally the vendor, who knows the system best, maintains it once.</div>
<div><div class="cap">Without MCP: agents × systems</div><svg viewBox="0 0 170 104" style="height: 5.6rem; margin: 0 auto"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><path d="M48,19 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/></svg></div>
<div><div class="cap">With MCP: agents + systems</div><svg viewBox="0 0 170 104" style="height: 5.6rem; margin: 0 auto"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="68" y="30" width="34" height="44" rx="6" style="fill: #543EDC"/><text x="85" y="56" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">MCP</text><path d="M48,19 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,19" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,49 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,49" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,79 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,79" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/></svg></div>
</div>
</div>
<div class="grid grid-cols-3 gap-2">
<div v-click="2" class="pn">
<div class="hd"><img src="/img/logos/mcp.svg" class="w-4 h-4" alt="MCP logo"> An MCP server offers three primitives</div>
<div class="prim"><span class="i-ph-wrench-bold ico"></span><div><b>Tools</b>: actions the model can call. <span class="dm-muted">Model-controlled</span></div></div>
<div class="prim"><span class="i-ph-file-text-bold ico"></span><div><b>Resources</b>: data to read, such as a file or a schema. <span class="dm-muted">Application-controlled</span></div></div>
<div class="prim"><span class="i-ph-chat-text-bold ico"></span><div><b>Prompts</b>: reusable templates the user starts. <span class="dm-muted">User-controlled</span></div></div>
<div class="mt-1">In practice tools are by far the most used.</div>
</div>
<div v-click="3" class="pn">
<div class="hd"><img src="/img/logo-databricks.svg" class="w-4 h-4" alt="Databricks logo"> Example: the Databricks MCP server</div>
<div class="text-xs mb-1">Run by Databricks, remote over HTTP, OAuth login.</div>
<div class="tl"><b>Tools</b> <span class="dm-muted">execute_sql, list_tables, ask_genie</span></div>
<div class="tl"><b>Resources</b> <span class="dm-muted">table schemas and metadata</span></div>
<div class="tl"><b>Prompts</b> <span class="dm-muted">templates such as analyse this table</span></div>
<div class="text-xs mt-1">Databricks keeps the server in line with its own platform. The agent only connects.</div>
</div>
<div v-click="4" class="pn">
<div class="hd"><span class="i-ph-terminal-window-bold ico"></span> Alternative: bash tool + CLI + skill</div>
<div class="text-xs mb-1">The agent already has bash. Databricks already ships a CLI. A skill tells the agent how to use it.</div>
<div class="code">databricks tables list main sales<br>databricks api post /api/2.0/sql/statements \<br>&nbsp;&nbsp;--json '{"statement": "SELECT ..."}'</div>
<div class="text-xs mt-1"><b>+</b> no server, nothing in the context until needed. <b>-</b> needs a shell and the CLI, runs with the user's shell rights, text output instead of typed results.</div>
</div>
</div>
</div>

<style>
.pn { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.35rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.cap { font-size: 0.55rem; font-weight: 700; color: var(--dm-purple); margin-bottom: 0.1rem; text-align: center; }
.prim { display: flex; gap: 0.4rem; align-items: flex-start; margin: 0.3rem 0; }
.prim .ico { color: var(--dm-purple); font-size: 1rem; flex: none; margin-top: 0.1rem; }
.code { font-family: monospace; font-size: 0.52rem; line-height: 1.45; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.55rem; white-space: pre; }
.tl { font-size: 0.6rem; padding: 0.15rem 0; border-bottom: 1px solid var(--dm-card-border); }
</style>

<!--
The problem MCP solves. Every system has its own interface: REST endpoints, SDKs, authentication, pagination. They are complex and they change. Without a standard, every agent has to build and maintain an integration with every system: agents times systems. The better place to maintain an integration is the vendor, who knows the system and ships the changes. MCP, the Model Context Protocol, is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client: agents plus systems.
Three primitives. Tools are actions the model can call (run a query). Resources are data the application can read and add to the context (a table schema). Prompts are reusable templates that the user starts (analyse this table). Who decides differs: the model picks tools, the application picks resources, the user picks prompts. In practice tools are by far the most used.
Example: the Databricks MCP server, run by Databricks itself. Remote over HTTP with OAuth login. It offers tools such as execute_sql, list_tables and ask_genie, resources for table metadata and prompts. When Databricks changes its platform, Databricks updates the server and every agent benefits. The next slide shows the requests and responses.
Alternative: not every integration needs an MCP server. An agent with a bash tool can run the Databricks CLI, and a skill (next slide) explains when and how. Pro: no server to run, nothing in the context until the skill is loaded, the CLI is maintained by the vendor too. Con: it needs a shell and the CLI on the machine, the commands run with the user's shell rights, and the output is text, not typed results. MCP gives typed tools, works where there is no shell (a chat app) and can be hosted by the vendor.
Caveat for both: more tools in the context cost tokens, and tools run with the user's access. Connect few, trusted servers.
TODO: the storyline is a first draft. VERIFY: the Databricks tool, resource and prompt names (illustrative) and the CLI commands against the Databricks docs. The Anthropic Academy lesson needs a login and was not used as source text.
-->

---
tag: From LLM to agent
outline: 39
---

# MCP flow

<div class="mt-1">
<svg viewBox="0 0 900 530" class="w-full" style="max-height: 24rem">
<defs><marker id="ah37" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker></defs>
<g v-click="11"><path d="M174,82 Q174,74 182,74 L317.0,74 Q325.0,74 325.0,68 Q325.0,74 333.0,74 L468,74 Q476,74 476,82" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="325.0" y="60" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Harness</text></g>
<g v-click="12"><path d="M174,44 Q174,36 182,36 L427.0,36 Q435.0,36 435.0,30 Q435.0,36 443.0,36 L688,36 Q696,36 696,44" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="435.0" y="22" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text></g>
<line x1="62" y1="126" x2="62" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="6" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="62" y="112" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">User</text>
<line x1="230" y1="126" x2="230" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="174" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="230" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="230" dy="0">Server</tspan><tspan x="230" dy="14">(MCP client)</tspan></text>
<line x1="420" y1="126" x2="420" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="364" y="88" width="112" height="38" rx="8" style="fill: #FF3621"/>
<text x="420" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="420" dy="0">Databricks</tspan><tspan x="420" dy="14">MCP server</tspan></text>
<line x1="640" y1="126" x2="640" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="584" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="640" y="112" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">LLM</text>
<line x1="840" y1="126" x2="840" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="784" y="88" width="112" height="38" rx="8" style="fill: #FF3621"/>
<text x="840" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="840" dy="0">Databricks</tspan><tspan x="840" dy="14">SQL warehouse</tspan></text>
<g v-click="1"><path d="M62,164 L230,164" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="146.0" y="149" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Question</text><text x="146.0" y="160" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">“How many orders yesterday?”</text></g>
<g v-click="2"><path d="M230,204 L640,204" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="189" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tools</text><text x="535" y="200" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">tool list from tools/list</text></g>
<g v-click="3"><path d="M640,244 L230,244" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="229" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: tool call</text><text x="535" y="240" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute_sql(“SELECT count(*) …”)</text></g>
<g v-click="4"><path d="M230,284 L420,284" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="325.0" y="269" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">tools/call</text><text x="325.0" y="280" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute_sql</text></g>
<g v-click="5"><path d="M420,324 L840,324" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="740" y="309" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Run the query</text><text x="740" y="320" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">SQL statements API</text></g>
<g v-click="6"><path d="M840,364 L420,364" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="740" y="349" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Rows</text><text x="740" y="360" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284</text></g>
<g v-click="7"><path d="M420,404 L230,404" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="325.0" y="389" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Result</text><text x="325.0" y="400" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284 orders</text></g>
<g v-click="8"><path d="M230,444 L640,444" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="438" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tool result</text></g>
<g v-click="9"><path d="M640,484 L230,484" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="469" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: text</text><text x="535" y="480" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">“We had 1,284 orders yesterday.”</text></g>
<g v-click="10"><path d="M230,522 L62,522" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="146.0" y="516" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Answer to the user</text></g>
</svg>
</div>

<!--
Same request and response pattern as the agent loop (slide 36), now with an MCP server in it. The tool names and results are illustrative. Note the two Databricks blocks: the Databricks MCP server is the interface for agents, the SQL warehouse behind it is the platform that runs the query.
Everything appears step by step. The user asks how many orders there were yesterday. The server (the harness part that talks to the LLM) sends the LLM a request with the context and the tools. These tools came from the MCP server: when the connection started, the MCP client asked tools/list and got a name, a description and an input schema for execute_sql, list_tables, ask_genie and more, the same tool definitions as on slide 35.
The LLM responds with a tool call, execute_sql. The model never talks to Databricks: the server sends tools/call to the MCP server, which runs the query on the SQL warehouse and returns the rows as the result. The server adds the result to the context and calls the LLM again. This time the LLM responds in text and the server answers the user. If the LLM asks for another tool, the loop repeats.
Then the groupings. The harness is the server together with the MCP server: the code around the model. The harness plus the LLM is the agent. The SQL warehouse sits outside: it is the system the agent works on.
The messages between the MCP client and the MCP server are JSON-RPC 2.0, over HTTP for a remote server like Databricks' or over standard input and output for a local one.
TODO: VERIFY the Databricks tool names against the Databricks MCP docs.
-->

---
tag: From LLM to agent
outline: 40
---

# Limitations of the agent

<div class="flex flex-col gap-4 mt-2">
<div v-click="1" class="schema">
<img src="/img/schema-user.png" class="el" style="height: 6.6rem" alt="User: a person pointing">
<div class="arr-wrap"><div class="arr"><div class="lbl">goal</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<img src="/img/schema-agent.png" class="el" style="height: 6.6rem" alt="Agent: a friendly robot">
<div class="arr-wrap"><div class="arr"><div class="lbl">action</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">observation</div></div></div>
<img src="/img/schema-world.png" class="el" style="height: 6.6rem" alt="External world: a globe">
</div>
<div class="grid grid-cols-3 gap-3">
<div v-click="2" class="ctx-part">
<div class="hd"><span class="i-ph-brain-bold"></span> Limited attention</div>
<img src="/img/attention-llm.png" class="w-full object-contain" style="max-height: 4.6rem" alt="LLM context degradation: performance drops as context length grows">
<div class="text-xs mt-1">The fuller the context, the worse the answers.</div>
</div>
<div v-click="3" class="ctx-part">
<div class="hd"><span class="i-ph-snowflake-bold"></span> Frozen</div>
<div class="text-xs">It only knows its training data, up to a cut-off date.</div>
</div>
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-buildings-bold"></span> Generic</div>
<div class="text-xs">It knows nothing about your own data.</div>
</div>
</div>
<div v-click="5" class="ctx-part navy text-center">Context is king</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.arr-wrap { margin-top: 2rem; }
.arr { display: flex; flex-direction: column; align-items: center; }
.schema .lbl { font-size: 0.55rem; color: var(--dm-muted); }
.ctx-part { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; }
.ctx-part .hd span { color: var(--dm-purple); font-size: 1rem; }
.ctx-part.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; font-size: 1rem; padding: 0.6rem; }
</style>

<!--
Start from the picture: a user interacts with an agent to influence the external world. The user gives a goal and gets an answer. The agent acts on the world (an action: run a query, send an email) and observes the result, which is what tools do (slide 35). The user never touches the world directly.
But the LLM inside the agent has limits. Limited attention: the fuller the context window, the worse the answers, even if the right information is in there (slide 23). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Managing that is context engineering, the next slide.
-->

---
tag: From LLM to agent
outline: 41
---

# Context engineering

<div class="flex flex-col gap-2 mt-1">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-stack-bold ico"></span> Prompt engineering vs context engineering</div>
<div style="width: 60%; margin: 0 auto"><svg viewBox="0 0 580 176" class="w-full" style="max-height: 13rem"><text x="8" y="14" text-anchor="start" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Prompt engineering</text><rect x="8" y="34" width="78" height="62" rx="9" style="fill: #efeaff; stroke: #080635; stroke-width: 1.8"/><text x="47" y="50" text-anchor="middle" style="font-size: 10px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Prompt</text><path d="M20,60 L74,60 M20,70 L74,70 M20,80 L56,80" style="fill: none; stroke: #080635; stroke-width: 1.5; stroke-linecap: round"/><path d="M90,65 L128,65" style="fill: none; stroke: #080635; stroke-width: 1.6"/><path d="M120,61 L128,65 L120,69" style="fill: none; stroke: #080635; stroke-width: 1.6"/><rect x="132" y="43" width="62" height="44" rx="9" style="fill: #fff; stroke: #080635; stroke-width: 2"/><text x="163.0" y="69.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM</text><text x="8" y="122" text-anchor="start" style="font-size: 10px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">One instruction, one query:</text><text x="8" y="135" text-anchor="start" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">word it clearly and give examples.</text><path d="M236,8 L236,168" style="fill: none; stroke: #b9b5d9; stroke-width: 1.2; stroke-dasharray: 4 4"/><g transform="translate(40,0)"><text x="228" y="14" text-anchor="start" style="font-size: 12px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif">Context engineering</text><rect x="228" y="28" width="88" height="17" rx="5" style="fill: #f5f4fe; stroke: #8b88a8; stroke-width: 1.3"/><text x="272.0" y="40" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System prompt</text><rect x="228" y="50" width="88" height="17" rx="5" style="fill: #f5f4fe; stroke: #8b88a8; stroke-width: 1.3"/><text x="272.0" y="62" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">AGENTS.md</text><rect x="228" y="72" width="88" height="17" rx="5" style="fill: #f5f4fe; stroke: #8b88a8; stroke-width: 1.3"/><text x="272.0" y="84" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Tools</text><rect x="228" y="94" width="88" height="17" rx="5" style="fill: #f5f4fe; stroke: #8b88a8; stroke-width: 1.3"/><text x="272.0" y="106" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Documents</text><rect x="228" y="116" width="88" height="17" rx="5" style="fill: #f5f4fe; stroke: #8b88a8; stroke-width: 1.3"/><text x="272.0" y="128" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">History</text><path d="M320,78 L352,78" style="fill: none; stroke: #543EDC; stroke-width: 1.6"/><path d="M344,74 L352,78 L344,82" style="fill: none; stroke: #543EDC; stroke-width: 1.6"/><text x="336" y="68" text-anchor="middle" style="font-size: 9.5px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif">curate</text><rect x="356" y="26" width="102" height="116" rx="10" style="fill: none; stroke: #543EDC; stroke-width: 1.8; stroke-dasharray: 6 4"/><text x="407" y="41" text-anchor="middle" style="font-size: 9.5px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif">Context window</text><rect x="366" y="50" width="82" height="17" rx="5" style="fill: #fff; stroke: #543EDC; stroke-width: 1.3"/><text x="407.0" y="62" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">AGENTS.md</text><rect x="366" y="72" width="82" height="17" rx="5" style="fill: #fff; stroke: #543EDC; stroke-width: 1.3"/><text x="407.0" y="84" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Tools</text><rect x="366" y="94" width="82" height="17" rx="5" style="fill: #fff; stroke: #543EDC; stroke-width: 1.3"/><text x="407.0" y="106" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">1 document</text><rect x="366" y="116" width="82" height="17" rx="5" style="fill: #fff; stroke: #543EDC; stroke-width: 1.3"/><text x="407.0" y="128" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Summary</text><path d="M462,84 L480,84" style="fill: none; stroke: #543EDC; stroke-width: 1.6"/><path d="M472,80 L480,84 L472,88" style="fill: none; stroke: #543EDC; stroke-width: 1.6"/><rect x="482" y="62" width="52" height="44" rx="9" style="fill: #fff; stroke: #080635; stroke-width: 2"/><text x="508.0" y="88.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM</text><text x="228" y="160" text-anchor="start" style="font-size: 10px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Choose what the model sees at every step,</text><text x="228" y="173" text-anchor="start" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">as an agent works.</text></g></svg></div>
</div>
<div v-click="2" class="pn">
<div class="hd"><span class="i-ph-file-text-bold ico"></span> Example: AGENTS.md is always in the context</div>
<div class="grid gap-3" style="grid-template-columns: 1fr 1fr 1.2fr">
<div class="code"><span class="dm-muted">my-project/</span><br>├── <b class="fl">AGENTS.md</b>&nbsp;&nbsp;<span class="fl">← always loaded</span><br>├── package.json<br>├── src/<br>│&nbsp;&nbsp;&nbsp;└── ...<br>└── tests/</div>
<div class="code"># AGENTS.md<br>Build: npm run build<br>Test: npm test<br>Style: TypeScript, no default exports<br>Never commit to main.</div>
<div>The harness loads this plain file into the context at the start of every session: always on, for every call. Claude Code reads CLAUDE.md, the same idea. <b>Keep it short:</b> every line costs tokens on every call.</div>
</div>
</div>
<div v-click="3" class="pn navy">The goal: the smallest set of high-signal tokens that makes the right answer likely.</div>
</div>

<style>
.pn { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.35rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.pn.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
.code .fl { color: var(--dm-purple); font-weight: 700; }
.code { font-family: monospace; font-size: 0.55rem; line-height: 1.5; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.55rem; white-space: pre; }
</style>

<!--
Prompt engineering versus context engineering. Prompt engineering is wording one instruction well, for a single query: a prompt, maybe with examples, goes into the LLM. Context engineering is broader. An agent runs many steps, and at every step something decides what goes into the context window: the system prompt, the always-on instructions, the tools, the right documents and a history that may have to be summarised. The window is a finite resource, so the job is to curate it: the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
AGENTS.md is the simplest tool for this. It is a plain file in the project with the instructions every session needs: how to build and test, the style, the rules. The harness loads it into the context at the start of every session, so it is always on, for every call. AGENTS.md is the generic, tool-independent name; Claude Code reads CLAUDE.md, the same idea. Because it is always loaded, keep it short: every line costs tokens on every call. Knowledge that is only needed for some tasks belongs in a skill (next slide), which loads on demand.
Four groups of context engineering options, after Lance Martin: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction) and isolate (subagents, sandbox).
-->

---
tag: From LLM to agent
outline: 42
---

# Skills

<div class="grid gap-3 mt-1" style="grid-template-columns: 1.35fr 1fr">
<div class="flex flex-col gap-2">
<div class="grid gap-2" style="grid-template-columns: 1fr 1fr">
<div v-click="1" class="pn"><div class="hd"><span class="i-ph-folder-bold ico"></span> A skill is a folder</div><div class="code"><span class="dm-muted">my-project/</span><br>├── <b class="fl">AGENTS.md</b><br>└── .claude/<br>&nbsp;&nbsp;&nbsp;&nbsp;└── <b class="fl">skills/</b><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── pdf/<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── SKILL.md<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── forms.md<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── reference.md<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── examples/<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;└── filled-form.pdf<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── scripts/<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── extract_fields.py<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── fill_form.py</div></div>
<div v-click="2" class="pn"><div class="hd"><span class="i-ph-file-text-bold ico"></span> SKILL.md</div><div class="code">&#45;&#45;&#45;<br>name: pdf<br>description: Read, fill in and merge PDF files.<br>&nbsp;&nbsp;Use when a task involves a PDF.<br>allowed-tools: Read, Bash(python scripts/*)<br>user-invocable: true<br>&#45;&#45;&#45;<br># Working with PDFs<br>## Read the text<br>Run <b class="fl">scripts/extract_fields.py</b> on the file.<br>## Fill in a form<br>Read <b class="fl">forms.md</b> first, then run<br><b class="fl">scripts/fill_form.py</b>. Compare the result<br>with <b class="fl">examples/filled-form.pdf</b>.<br>## Merge or split files<br>See <b class="fl">reference.md</b> for all options.</div></div>
</div>
</div>
<div class="flex flex-col gap-2">
<div v-click="3" class="pn"><div class="hd"><span class="i-ph-stack-bold ico"></span> Progressive disclosure</div>Load information in layers, only as deep as the task needs. Like a manual: the table of contents first, then the chapter, then the appendix. 20 skills cost about 2,000 tokens up front, not 100,000.</div>
<div v-click="4" class="lvl"><span class="num">1</span><div><b>Always loaded: name and description</b><div class="text-xs">About 100 tokens per skill, so the agent knows when a skill is relevant.</div></div></div>
<div v-click="5" class="lvl"><span class="num">2</span><div><b>On a matching task: the full SKILL.md</b><div class="text-xs">Under 5,000 tokens, read when the request matches the description.</div></div></div>
<div v-click="6" class="lvl"><span class="num">3</span><div><b>Only when needed: the linked files</b><div class="text-xs">forms.md, reference.md and examples are read when SKILL.md points to them. Scripts run without being loaded into the context.</div></div></div>
</div>
</div>

<style>
.pn { padding: 0.45rem 0.75rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.62rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.25rem; font-size: 0.7rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.code { font-family: monospace; font-size: 0.5rem; line-height: 1.4; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.3rem 0.5rem; white-space: pre; }
.code .fl { color: var(--dm-purple); font-weight: 700; }
.lvl { display: flex; gap: 0.55rem; align-items: flex-start; padding: 0.35rem 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.64rem; }
.lvl .num { flex-shrink: 0; width: 1.25rem; height: 1.25rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.68rem; display: flex; align-items: center; justify-content: center; }
</style>

<!--
A tool lets an agent do something; a skill tells it how to do a task well. Anthropic introduced Agent Skills in October 2025 and published them as an open standard in December 2025. Skills are one of the select options of context engineering (previous slide), and the opposite of AGENTS.md: that file is always loaded, a skill loads on demand.
A skill is a folder with a SKILL.md file and anything else the task needs. Anthropic's example is a PDF skill. Next to SKILL.md it has forms.md (how to fill in a form), reference.md (all options for merging and splitting), an examples folder with a filled-in form, and a scripts folder with two scripts.
SKILL.md starts with frontmatter: a name, a description, allowed-tools and user-invocable. allowed-tools lists the tools the skill may use without asking for approval each time: this PDF skill may read files and run its own scripts, nothing else. user-invocable means the user can start the skill as a slash command, /pdf, next to the agent starting it by itself when the request matches the description. In Claude Code the frontmatter can switch either way of starting off.
After the frontmatter come the instructions. They refer to the other files in the folder: for a form, read forms.md first and run scripts/fill_form.py, then compare with the example. The agent follows these references only when the task needs them.
That is progressive disclosure, the key design idea and the same just-in-time principle as in context engineering: load information in layers, only as deep as the task needs. Think of a manual: the table of contents first, then the chapter you need, then the appendix. Level 1: at start-up only the name and description of every skill go into the system prompt, about 100 tokens each. Level 2: when a request matches, the agent reads the full SKILL.md, under 5,000 tokens. Level 3: it opens the linked files only when the instructions point to them, and scripts run without being loaded into the context at all, so the result is consistent and repeatable. The effect: 20 skills cost about 2,000 tokens up front instead of 100,000.
Skills turn "how we do things here" into reusable knowledge: the house style for slides, the steps to triage an incident, the review checklist for a pull request. This deck was built with a skill that knows the outline format, the slide theme and the review loop.
Skills can contain instructions and code, so a malicious skill is a security risk. Anthropic's advice: install skills only from trusted sources and review the files of any other skill before use.
TODO: VERIFY the frontmatter fields (allowed-tools, user-invocable) and the token numbers against the Claude Code and Agent Skills docs.
-->

---
tag: From LLM to agent
outline: 43
---

# Chain, route, parallelise or let an agent decide

<div class="spec mt-1"><span><b>Workflow:</b> the steps are fixed in code. Predictable, testable, cheap.</span><div class="grad"></div><span><b>Agent:</b> the model chooses. Flexible for open-ended tasks.</span></div>
<div class="grid grid-cols-4 gap-2 mt-2">
<div v-click="1" class="pt">
<div class="hd"><span class="i-ph-arrow-right-bold ico"></span> Prompt chaining</div>
<svg viewBox="0 0 220 84" class="w-full" style="height: 4.6rem"><rect x="2" y="24" width="58" height="34" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="31.0" y="44.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call 1</text><rect x="81" y="24" width="58" height="34" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="110.0" y="44.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call 2</text><rect x="160" y="24" width="58" height="34" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="189.0" y="44.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call 3</text><path d="M60,41 L81,41" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M75.6,43.6 L81,41 L75.6,38.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M139,41 L160,41" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M154.6,43.6 L160,41 L154.6,38.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><circle cx="70.5" cy="41" r="0" /><rect x="66" y="12" width="9" height="9" rx="2" style="fill: #543EDC"/><path d="M67.5,16.5 L69.5,18.5 L73.5,14.5" style="fill: none; stroke: #fff; stroke-width: 1.4"/><rect x="145" y="12" width="9" height="9" rx="2" style="fill: #543EDC"/><path d="M146.5,16.5 L148.5,18.5 L152.5,14.5" style="fill: none; stroke: #fff; stroke-width: 1.4"/><text x="110" y="76" text-anchor="middle" style="font-size: 8px; fill: #4b4b6b; font-family: DM Sans, sans-serif">fixed order, optional check between steps</text></svg>
<div class="lbl">How</div><div>Each call works on the output of the previous one, with optional checks in between.</div>
<div class="lbl">Example</div><div>Write an outline, check it, then write the document.</div>
</div>
<div v-click="2" class="pt">
<div class="hd"><span class="i-ph-signpost-bold ico"></span> Routing</div>
<svg viewBox="0 0 220 84" class="w-full" style="height: 4.6rem"><rect x="2" y="28" width="40" height="28" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="22.0" y="45.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Input</text><path d="M72,22 L100,42 L72,62 L44,42 Z" style="fill: #efeaff; stroke: #543EDC; stroke-width: 1.6"/><text x="72" y="45" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Router</text><path d="M42,42 L48,42" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M42.6,44.6 L48,42 L42.6,39.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M100,42 L134,14" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M131.5,19.4 L134,14 L128.2,15.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M100,42 L134,42" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M128.6,44.6 L134,42 L128.6,39.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M100,42 L134,70" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M128.2,68.6 L134,70 L131.5,64.6" style="fill: none; stroke: #080635; stroke-width: 1.4"/><rect x="136" y="3" width="82" height="24" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="177.0" y="18.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Refunds</text><rect x="136" y="30" width="82" height="24" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="177.0" y="45.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Technical</text><rect x="136" y="57" width="82" height="24" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="177.0" y="72.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">General</text></svg>
<div class="lbl">How</div><div>Classify the input first, then send it to a specialised prompt, tool or model.</div>
<div class="lbl">Example</div><div>Refunds and technical questions go different ways; easy questions go to a small model.</div>
</div>
<div v-click="3" class="pt">
<div class="hd"><span class="i-ph-git-fork-bold ico"></span> Parallelisation</div>
<svg viewBox="0 0 220 84" class="w-full" style="height: 4.6rem"><rect x="2" y="28" width="40" height="28" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="22.0" y="45.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Input</text><rect x="78" y="3" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="110.0" y="17.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call A</text><rect x="78" y="31" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="110.0" y="45.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call B</text><rect x="78" y="59" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="110.0" y="73.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM call C</text><path d="M42,42 L78,14" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M75.3,19.4 L78,14 L72.1,15.3" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M42,42 L78,42" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M72.6,44.6 L78,42 L72.6,39.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M42,42 L78,70" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M72.1,68.7 L78,70 L75.3,64.6" style="fill: none; stroke: #080635; stroke-width: 1.4"/><rect x="172" y="28" width="46" height="28" rx="6" style="fill: #efeaff; stroke: #543EDC; stroke-width: 1.5"/><text x="195.0" y="45.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Combine</text><path d="M142,14 L172,38" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M166.2,36.7 L172,38 L169.4,32.6" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M142,42 L172,42" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M166.6,44.6 L172,42 L166.6,39.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M142,70 L172,46" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M169.4,51.4 L172,46 L166.2,47.3" style="fill: none; stroke: #080635; stroke-width: 1.4"/></svg>
<div class="lbl">How</div><div>Run calls at the same time and combine them in code: independent parts, or the same task several times with a vote.</div>
<div class="lbl">Example</div><div>One call answers while another screens for unsafe content; several reviewers check code.</div>
</div>
<div v-click="4" class="pt ag">
<div class="hd"><span class="i-ph-robot-bold ico"></span> Agent</div>
<svg viewBox="0 0 220 84" class="w-full" style="height: 4.6rem"><rect x="6" y="18" width="64" height="30" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="38.0" y="36.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">LLM</text><rect x="150" y="18" width="64" height="30" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="182.0" y="36.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Tools</text><path d="M70,27 L150,27" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M144.6,29.6 L150,27 L144.6,24.4" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M150,40 L70,40" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M75.4,37.4 L70,40 L75.4,42.6" style="fill: none; stroke: #080635; stroke-width: 1.4"/><text x="110" y="23" text-anchor="middle" style="font-size: 7.5px; fill: #4b4b6b; font-family: DM Sans, sans-serif">tool call</text><text x="110" y="52" text-anchor="middle" style="font-size: 7.5px; fill: #4b4b6b; font-family: DM Sans, sans-serif">result</text><path d="M38,52 L38,70 L182,70 L182,52" style="fill: none; stroke: #543EDC; stroke-width: 1.6; stroke-dasharray: 4 3"/><text x="110" y="80" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif">repeat until the model says it is done</text></svg>
<div class="lbl">How</div><div>The model chooses its own steps and tools in a loop, checks the results and decides when it is done.</div>
<div class="lbl">Example</div><div>A coding agent that resolves an issue across many files.</div>
</div>
</div>
<div v-click="5" class="pn navy mt-2">Start with the simplest pattern that works: often one well-prompted call is enough. Add steps, branches or autonomy only when it measurably helps.</div>

<style>
.pn { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; }
.pn.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
.spec { display: grid; grid-template-columns: 1fr 9rem 1fr; gap: 0.8rem; align-items: center; font-size: 0.64rem; }
.spec span:last-child { text-align: right; }
.spec .grad { height: 0.5rem; border-radius: 999px; background: linear-gradient(90deg, var(--dm-card-border), var(--dm-purple)); }
.pt { padding: 0.45rem 0.6rem; border-radius: 10px; font-size: 0.58rem; line-height: 1.35; border: 1px solid var(--dm-card-border); background: var(--dm-card); }
.pt .hd { font-weight: 700; display: flex; align-items: center; gap: 0.3rem; margin-bottom: 0.15rem; font-size: 0.72rem; }
.pt .ico { color: var(--dm-purple); font-size: 0.95rem; }
.pt .lbl { font-weight: 700; color: var(--dm-purple); font-size: 0.5rem; text-transform: uppercase; letter-spacing: 0.05em; margin-top: 0.3rem; }
.pt.ag { background: #e5e6ff; border-color: var(--dm-purple); }
</style>

<!--
Not every AI system should be a free agent. Anthropic's distinction: workflows orchestrate LLMs and tools through predefined code paths; agents let the LLM direct its own process and tool use. The four patterns below run from the most predictable on the left to the most autonomous on the right.
Prompt chaining: a fixed sequence of calls, each working on the output of the previous one, with optional programmatic checks (gates) in between. Example: write an outline, check it against criteria, then write the document. Use it when the task splits cleanly into fixed steps; you trade some speed for accuracy because each call has an easier job.
Routing: classify the input first, then send it to a specialised prompt, tool or model. Example: a support bot sends refund questions, technical questions and general questions down different paths, or sends easy questions to a small, cheap model and hard ones to a large model. Use it when the input falls into distinct categories that can be classified reliably, by an LLM or by a classic classifier.
Parallelisation: run calls at the same time and combine the results in code. Two variants. Sectioning: split a task into independent parts, for example one call answers the user while another screens the question for unsafe content. Voting: run the same task several times for several opinions, for example several reviewers check code for vulnerabilities and any finding raises a flag. Use it when the parts are independent and speed matters, or when several perspectives raise confidence.
Agent: the model chooses its own steps and tools in a loop (slide 36), checks the results from the environment at every step, and pauses for a human at checkpoints or when it is blocked. Example: a coding agent that resolves an issue across many files. Use it for open-ended problems where you cannot predict the number of steps or hard-code a path, and where you can trust the model in a sandboxed, well-guarded environment. The price: higher cost, higher latency and the risk that errors compound over many steps.
Two more patterns, mentioned but not drawn. Evaluator and optimiser: one call generates, another reviews against clear criteria, and they loop until the result passes, for example in translation. Orchestrator and subagents: a lead agent splits the task dynamically and hands parts to subagents, each with its own clean context that returns only a summary. The difference with parallelisation is that the lead decides the parts at run time, based on the input. Claude Code uses subagents to explore a codebase or review code.
Workflow or agent? Use a workflow when the task is well defined and you want predictability and consistency. Use an agent when you need flexibility and model-driven decisions. Many business processes are best served by a workflow with one or two agent steps inside it. Anthropic's advice: find the simplest solution possible and only increase complexity when it demonstrably improves the outcome. Frameworks help you start, but they can hide the prompts and responses, so understand what they do under the hood.
The Anthropic Academy course (Claude with the Anthropic API) has lessons on parallelisation, chaining, routing, agents and tools, environment inspection and workflows versus agents; it needs a login and was not used as source text.
-->

---
tag: From LLM to agent
outline: 44
---

# Harnesses differ in how much of the stack they provide

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="mx mt-1">
<div class="mrow gh"><div></div><div class="g g2" style="grid-column: 2 / span 2">Core</div><div class="g g1" style="grid-column: 4 / span 2">Context management</div><div class="g g3" style="grid-column: 6 / span 3">Interfaces</div><div class="g g0" style="grid-column: 9">User</div></div>
<div class="mrow ch"><div></div><div>Agent loop</div><div>Custom agentic workflows</div><div>Instruction files</div><div>Skills</div><div>Generic tools</div><div>Plugins</div><div>MCP servers</div><div>User interface</div></div>
<div v-click="1" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k3">Framework and SDK</span></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/anthropic.svg" class="w-4 h-4" alt="Anthropic API SDK logo"><b>Anthropic API SDK</b></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell c"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/pydanticai.svg" class="w-4 h-4" alt="Pydantic AI logo"><b>Pydantic AI</b></div><div class="cell p"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><span class="i-ph-cube-bold" style="color: var(--dm-purple)"></span><b>Agno</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/claude.svg" class="w-4 h-4" alt="Claude Agent SDK logo"><b>Claude Agent SDK</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="2" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k1">Ready-made</span></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/githubcopilot.svg" class="w-4 h-4" alt="GitHub Copilot logo"><b>GitHub Copilot</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/claude.svg" class="w-4 h-4" alt="Claude logo"><b>Claude Code and Claude apps</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/openclaw.svg" class="w-4 h-4" alt="OpenClaw logo"><b>OpenClaw</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><span class="i-ph-terminal-window-bold" style="color: var(--dm-purple)"></span><b>OpenCode</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k2">Low-code</span></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logos/copilot.svg" class="w-4 h-4" alt="Microsoft Copilot Studio logo"><b>Microsoft Copilot Studio</b></div><div class="cell p"></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logos/n8n.svg" class="w-4 h-4" alt="n8n logo"><b>n8n</b></div><div class="cell p"></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logo-databricks.svg" class="w-4 h-4" alt="Databricks logo"><b>Databricks Genie</b><span class="llmtag">incl. LLM</span></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell u"></div><div class="cell u"></div><div class="cell p"></div></div>
<div class="legend"><span><i class="cell p"></i> out of the box</span><span><i class="cell c"></i> configurable: settings, files, forms</span><span><i class="cell u"></i> custom: you build it in code</span></div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.mrow { display: grid; grid-template-columns: 11rem repeat(8, 1fr); gap: 0.18rem; align-items: center; margin-top: 0.14rem; }
.mrow .nm { display: flex; align-items: center; gap: 0.4rem; font-size: 0.62rem; white-space: nowrap; }
.mrow .cell { height: 0.95rem; border-radius: 4px; }
.llmtag { margin-left: 0.2rem; padding: 0 0.3rem; border-radius: 999px; background: #e5e6ff; color: var(--dm-navy); font-size: 0.48rem; font-weight: 700; }
.mrow .llm { text-align: center; font-size: 0.55rem; color: var(--dm-muted); white-space: nowrap; }
.cell.p { background: var(--dm-purple); }
.cell.c { background: var(--dm-lavender); }
.cell.u { background: #f5f4fe; }
.mrow.gh .g { text-align: center; font-size: 0.62rem; font-weight: 700; padding-top: 0.15rem; border-top: 2.5px solid var(--dm-muted); color: var(--dm-muted); }
.mrow.gh .g1 { border-top-color: var(--dm-purple); color: var(--dm-purple); }
.mrow.gh .g2 { border-top-color: var(--dm-navy); color: var(--dm-navy); }
.mrow.gh .g3 { border-top-color: var(--dm-deep-purple); color: var(--dm-deep-purple); }
.mrow.ch div { text-align: center; font-size: 0.54rem; font-weight: 700; line-height: 1.15; }
.mrow.ax { margin-top: 0.1rem; }
.axl { display: flex; align-items: center; gap: 0.4rem; font-size: 0.5rem; color: var(--dm-muted); }
.axl .line { flex: 1; border-top: 1.5px solid var(--dm-muted); position: relative; }
.axl .line::after { content: ''; position: absolute; right: -1px; top: -4px; border-left: 6px solid var(--dm-muted); border-top: 3.5px solid transparent; border-bottom: 3.5px solid transparent; }
.mrow.cat { margin-top: 0.4rem; }
.kind { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.kind.k1 { background: var(--dm-purple); color: #fff; }
.kind.k2 { background: #e5e6ff; color: var(--dm-navy); }
.kind.k3 { background: var(--dm-navy); color: #fff; }
.legend { display: flex; gap: 1.2rem; margin-top: 0.5rem; font-size: 0.55rem; color: var(--dm-muted); }
.legend span { display: flex; align-items: center; gap: 0.3rem; }
.legend .cell { width: 1.1rem; height: 0.7rem; display: inline-block; }
</style>

<!--
Every agent product is a harness around a model, but they do not all cover the same parts. This map shows eight capabilities in four groups. The model itself is not on the map: the LLM is never part of the harness.
Core: the agent loop (call the model, run tools, repeat) and custom agentic workflows (fixed steps, subagents, hooks around the loop). This is the engine.
Context management: how the agent takes in the content it needs. Instruction files are the simple system for that: a file such as AGENTS.md or CLAUDE.md that is always loaded into the context. Skills do the same on demand, in layers (progressive disclosure).
Interfaces: how the agent reaches the world and gets extended. Generic tools such as bash, file access and web search. MCP servers that offer the tools of other systems. Plugins that bundle skills, MCP servers, hooks and subagents into one installable package.
User: the user interface, the way people reach the agent: a terminal, a code editor, a chat app, a visual canvas. Ready-made and low-code products bring one out of the box; with a framework or SDK you build it yourself.
Why no column for custom tools: none of the products has that concept. Own tools come in through an MCP server, a skill with a script or a plugin. Only in a framework do you write a tool as a function in code.
Three levels per capability. Out of the box: it is there and works as is. Configurable: you set it up with settings, files or forms, without writing code. Custom: you build it yourself in code.
Frameworks and SDKs give you the most control and ask for the most code. The Anthropic API SDK is the lowest level: calling the model and defining tools; you write the loop, with the tool runner helper as a shortcut. The Claude Agent SDK has the loop and the generic tools of Claude Code out of the box and lets you configure instruction files, MCP servers, skills, plugins and workflows. Pydantic AI and Agno give you the loop, tool definitions, memory and tracing; the rest is code.
Ready-made harnesses, such as Claude Code, GitHub Copilot, OpenClaw and OpenCode, have the loop and the generic tools out of the box. You configure instruction files, skills, MCP servers, plugins (where the product has them) and workflows with subagents and hooks. You cannot change the loop.
Low-code tools, Microsoft Copilot Studio, n8n and Databricks Genie, have the loop and the tools out of the box. Copilot Studio and n8n add a visual canvas and a workflow engine with an agent step inside. Databricks Genie is a ready-made agent for questions on your data: you configure its instructions, example queries and the tables it may use. It also comes with its own LLM, hosted by Databricks, so there is no model to choose or connect (the tag "incl. LLM"). The model stays outside the harness: Genie only bundles the two. Skills and plugins are not their vocabulary.
The more is out of the box, the faster you start and the less you can change. The more is custom, the more control you have and the more you maintain. Pick the level that fits the own stack and the people who will maintain it. The landscape changes every few months.
VERIFY: which level each product offers per capability (the cells are a first draft; especially plugins and skills for GitHub Copilot, OpenCode, n8n and the frameworks, and everything for Databricks Genie), and the descriptions and licences of each harness.
-->

---
tag: From LLM to agent
outline: 45
source: 'Dataminded deck "AI Roadshow 2026 (KBC)", slides 49 to 74 (internal); Anthropic, Demystifying evals for AI agents'
---

# An agent improves through tests and user feedback

<div class="gl">We test ourselves</div>
<div class="grid grid-cols-3 gap-4">
<div v-click="1" class="st">
<div class="hd"><span class="nb">1</span>Test the sub steps</div>
<div class="vis"><div class="ranks"><i>1</i><i class="hit">2</i><i>3</i><i>4</i><i>5</i></div><div class="sc">expected chunk at rank 2 = score 0.5</div></div>
<div class="tx">Score retrieval alone, without the agent.</div>
</div>
<div v-click="2" class="st">
<div class="hd"><span class="nb">2</span>Set up ground truth</div>
<div class="vis"><div class="flow"><b>chunk #412</b><span class="i-ph-arrow-right-bold"></span><b>question</b></div><div class="sc">the chunk is the expected answer</div></div>
<div class="tx">Generate questions from the sources.</div>
</div>
<div v-click="3" class="st">
<div class="hd"><span class="nb">3</span>Do regression testing</div>
<div class="vis"><table class="reg"><tr><th></th><th>v13</th><th>v14</th></tr><tr><td>Q1</td><td class="ok">✓</td><td class="ok">✓</td></tr><tr><td>Q2</td><td class="no">✗</td><td class="ok">✓</td></tr><tr><td>Q3</td><td class="ok">✓</td><td class="no">✗</td></tr></table><div class="sc">Q3 is a regression</div></div>
<div class="tx">Pin agent and sources, re-run every question.</div>
</div>
</div>

<div class="gl mt-5">We test with users</div>
<div class="grid grid-cols-2 gap-4">
<div v-click="4" class="st">
<div class="hd"><span class="nb">4</span>Hold feedback sessions</div>
<div class="tx2"><span class="i-ph-user-circle-bold ico"></span><div>Only the researcher who asked can tell if the answer is right.</div></div>
</div>
<div v-click="5" class="st">
<div class="hd"><span class="nb">5</span>Collect feedback and improve</div>
<div class="tx2"><span class="i-ph-arrows-clockwise-bold ico"></span><div>Unhappy answer, trace, fix, re-run the tests. Each verdict adds ground truth.</div></div>
</div>
</div>

<div v-click="5" class="back"><span class="i-ph-arrow-u-down-left-bold ico"></span>Repeat: every verdict makes the next round of tests better<span class="i-ph-arrow-u-down-left-bold ico"></span></div>

<style>
.gl { font-size: 0.62rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--dm-purple); margin: 0.5rem 0 0.3rem; }
.st { background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.55rem 0.8rem; color: var(--dm-navy); }
.st .hd { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 0.78rem; }
.st .nb { flex: none; width: 1.4rem; height: 1.4rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: inline-flex; align-items: center; justify-content: center; font-size: 0.7rem; }
.st .vis { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; height: 5.6rem; justify-content: center; }
.st .tx { font-size: 0.62rem; color: var(--dm-muted); text-align: center; }
.st .sc { font-size: 0.58rem; color: var(--dm-muted); }
.ranks { display: flex; gap: 0.25rem; }
.ranks i { font-style: normal; width: 1.5rem; height: 1.5rem; border: 1.5px solid var(--dm-navy); border-radius: 6px; background: #fff; display: flex; align-items: center; justify-content: center; font-size: 0.65rem; font-weight: 700; }
.ranks i.hit { background: var(--dm-purple); border-color: var(--dm-purple); color: #fff; }
.flow { display: flex; align-items: center; gap: 0.4rem; color: var(--dm-purple); }
.flow b { color: var(--dm-navy); background: #fff; border: 1.5px solid var(--dm-navy); border-radius: 6px; padding: 0.15rem 0.5rem; font-size: 0.65rem; }
.reg { border-collapse: collapse; font-size: 0.62rem; }
.reg th, .reg td { padding: 0 0.6rem; text-align: center; border: 0; background: none; line-height: 1.2; color: var(--dm-navy); }
.reg th { font-weight: 700; color: var(--dm-purple); }
.back { display: flex; align-items: center; justify-content: center; gap: 0.5rem; margin-top: 0.9rem; font-size: 0.66rem; font-weight: 700; color: var(--dm-purple); }
.back .ico { font-size: 1.1rem; }
.reg .ok { color: #1a8f4a; font-weight: 700; }
.reg .no { color: #d6336c; font-weight: 700; }
.st .tx2 { display: flex; align-items: center; gap: 0.6rem; font-size: 0.66rem; line-height: 1.35; margin-top: 0.3rem; }
.st .tx2 .ico { flex: none; font-size: 1.7rem; color: var(--dm-purple); }
</style>

<!--
An agent is never finished. Prompts, skills, tools and sources keep changing, so we keep measuring. You cannot improve what you cannot measure, and you cannot fix what you do not know is broken. The traces we log for every run, in a tool such as Phoenix, are the raw material for all five steps.
Step 1, test the sub steps. A good end result is the product of many steps, so test them one by one. Start with retrieval, without the agent: give the search tool a question and check whether the right chunk comes back. If the expected chunk is at rank 2, the reciprocal rank is 0.5. Errors compound: 95% per step over 10 steps gives about 60% end-to-end success.
Step 2, set up ground truth. Few real questions come with an answer. So we generate questions from the source chunks, in the style of the real questions, and the chunk a question came from is the expected answer. Later the verdicts of users add ground truth that we cannot write ourselves.
Step 3, do regression testing. Pin the agent (a git commit: prompt, model, tools, skills) and the sources (a snapshot). Then re-run every logged question on both versions, several times, because the agent is non-deterministic. Something users were happy with that now fails is a regression, and nothing ships with one.
Step 4, feedback sessions with users. A benchmark question has one expected chunk, but a researcher's question can span many papers. Only the researcher who asked can tell whether the answer is right. Plan the structure, the audience, the iteration and the timing before the first session, and expect that users do not always agree.
Step 5, collect feedback and use it to improve. Every unhappy answer goes through the same loop: find the reason in the trace, build the fix, re-run the regression tests on the same snapshot. If something breaks, go back to the fix. Each verdict also joins the ground truth, so the next round of tests is better.
VERIFY: All of this slide is new and comes from the roadshow deck. Check the story and the numbers (rank 2 gives 0.5, 95% per step over 10 steps gives 60%), and check whether the examples may be reused outside that engagement. The working name Logging no longer fits: the slide is about evaluation, tracing is only one input.
-->

---
tag: From LLM to agent
outline: 46
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---

# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-4">

| Term | Definition |
|---|---|
| **Agent** | An LLM in a loop with tools that decides its own steps to reach a goal. |
| **Harness** | The code around the model: orchestration, tools and memory. Harness plus LLM is the agent. |
| **Tool** | A function the LLM can ask the harness to run: its eyes (read the world) and hands (change it). |
| **MCP** | Model Context Protocol: an open standard for offering tools, so a vendor maintains one server for every agent. |
| **Context engineering** | Curating what goes into the context window at every step: not too much, not too little. |
| **AGENTS.md** | A plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md. |
| **Skill** | A folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it. |
| **Subagent** | An agent started by another agent to do part of a task in its own clean context. |
| **Trace** | The record of every LLM call and tool call in a turn, to debug, measure and audit an agent. |

</div>

<style>
.vocab-table td:first-child { width: 13rem; white-space: nowrap; }
.vocab-table table { font-size: 0.72rem; }
.vocab-table td, .vocab-table th { padding-top: 0.28rem; padding-bottom: 0.28rem; }
</style>

<!--
A recap of the terms from the section on agents, before moving on to what agents are used for.
An agent is an LLM in a loop, with tools, that decides its own steps to reach a goal.
The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
A tool is a function the LLM can ask the harness to run: its eyes to read the world and its hands to change it.
MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
Context engineering is curating what goes into the context window at every step: not too much, not too little.
AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
A subagent is an agent started by another agent to do part of a task in its own clean context.
A trace is the record of every LLM call and tool call in a turn, used to debug, measure and audit an agent.
-->

---
layout: section
outline: 47
---

# Agentic capabilities

Where agents deliver value today

---
tag: Agentic capabilities
outline: 48
---

# 3 agentic use cases

<div class="grid grid-cols-3 gap-5 mt-8">
<Card number="1" title="Agentic software delivery">Agents write, test and review code.
<div class="term"><b>Coding agent</b>: an agent that reads, writes, runs and reviews code, such as Claude Code or GitHub Copilot.</div>
<div class="term"><b>SDLC</b>: the software development life cycle, from plan, build and test to release and operate.</div>
</Card>
<Card number="2" title="Talk to your data">Business users ask questions to data in plain language.</Card>
<Card number="3" title="Business process automation">Agents take over steps between systems that need judgement.
<div class="term"><b>Dark factory</b>: a process that runs with almost no humans in the loop, like a factory with the lights off. Agents do the work end to end.</div>
</Card>
</div>

<style>
.term { margin-top: 0.5rem; font-size: 0.7rem; line-height: 1.4; }
.term b { color: var(--dm-navy); }
</style>

<!--
Three areas where we see agents work in practice. Each gets a few slides; talk to your data has its own module in the AI Academy.
Terms in the cards. A coding agent is an agent that reads, writes, runs and reviews code. SDLC is the software development life cycle: plan, build, test, review, release and operate. A dark factory belongs to business process automation: like a factory that runs with the lights off because no people work in it, agents do the whole process end to end with almost no humans in the loop. Most organisations are far from that; the later slides show the steps in between.
-->

---
tag: Agentic software delivery
outline: 49
---

# Coding agents

<div class="grid grid-cols-4 gap-3 mt-3">
<div v-click="1" class="pn"><div class="hd"><span class="i-ph-rocket-launch-bold ico"></span> Fast adopters</div>Developers are tech people. They try new tools early and share what works.</div>
<div v-click="2" class="pn"><div class="hd"><span class="i-ph-brackets-curly-bold ico"></span> Structured languages</div>Strict syntax and clear conventions make code easy for an agent to read and write.</div>
<div v-click="3" class="pn"><div class="hd"><span class="i-ph-check-circle-bold ico"></span> Verifiable outcome</div>Tests, compilers and linters say pass or fail, so the agent checks its own work.</div>
<div v-click="4" class="pn"><div class="hd"><span class="i-ph-books-bold ico"></span> Plenty of examples</div>Open-source code, documentation and Stack Overflow filled the training data.</div>
</div>
<div v-click="5" class="cap">The developer desktop, step by step</div>
<div class="strip">
<img v-click="5" src="/img/desk-1-paste.png" alt="IDE with copy paste">
<div v-click="6" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="6" src="/img/desk-2-sidebar.png" alt="IDE">
<div v-click="7" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="7" src="/img/desk-3-half.png" alt="IDE">
<div v-click="8" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="8" src="/img/desk-4-terminal.png" alt="Terminal">
<div v-click="9" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="9" src="/img/desk-5-parallel.png" alt="Terminals">
</div>
<div class="strip ic">
<div v-click="5" class="icn"><img src="/img/logos/openai.svg" alt="ChatGPT logo"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="6" class="ar3"></div>
<div v-click="6" class="icn"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="7" class="ar3"></div>
<div v-click="7" class="icn"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="8" class="ar3"></div>
<div v-click="8" class="icn"><img src="/img/logos/claude.svg" alt="Claude logo"></div>
<div v-click="9" class="ar3"></div>
<div v-click="9" class="icn"><img src="/img/logos/claude.svg" alt="Claude logo"><img src="/img/logos/cmux.png" alt="cmux logo"></div>
</div>
<div class="strip tl">
<div v-click="5" class="tlc"><i></i><span>Start of ChatGPT</span></div>
<div v-click="6" class="ar2"></div>
<div v-click="6" class="tlc"><i></i><span>Start of 2024</span></div>
<div v-click="7" class="ar2"></div>
<div v-click="7" class="tlc"><i></i><span>End of 2024</span></div>
<div v-click="8" class="ar2"></div>
<div v-click="8" class="tlc"><i></i><span>Mid 2025</span></div>
<div v-click="9" class="ar2"></div>
<div v-click="9" class="tlc future"><i></i><span>Start of 2026</span></div>
</div>

<style>
.pn { padding: 0.6rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; line-height: 1.4; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.25rem; font-size: 0.72rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.strip { display: grid; grid-template-columns: 1fr 1rem 1fr 1rem 1fr 1rem 1fr 1rem 1fr; gap: 0.2rem; align-items: center; }
.strip img { width: 100%; }
.strip .ar { color: var(--dm-purple); font-size: 0.95rem; text-align: center; }
.strip.ic { margin-top: 0.5rem; }
.strip .icn { display: flex; justify-content: center; gap: 0.5rem; }
.strip .icn img { width: 1.3rem; height: 1.3rem; }
.strip .icn img[src$="cmux.png"] { width: 1.7rem; height: 1.7rem; margin: -0.2rem; }
.strip.tl { margin-top: 0.7rem; }
.strip .tlc { position: relative; border-top: 2px solid var(--dm-purple); padding-top: 0.55rem; text-align: center; font-size: 0.6rem; font-weight: 700; color: var(--dm-navy); }
.strip .tlc i { position: absolute; top: -0.33rem; left: calc(50% - 0.3rem); width: 0.6rem; height: 0.6rem; border-radius: 50%; background: var(--dm-purple); }
.strip .ar3 { }
.strip .tlc.future { border-top-color: transparent; background: linear-gradient(var(--dm-purple), var(--dm-purple)) 0 0 / 50% 2px no-repeat, repeating-linear-gradient(90deg, var(--dm-purple) 0 7px, transparent 7px 14px) 100% 0 / 50% 2px no-repeat; background-origin: border-box; }
.strip .tlc.future i { top: -0.33rem; }
.strip .ar2 { border-top: 2px solid var(--dm-purple); align-self: start; margin: 0 -0.25rem; }
.cap { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 1.6rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.05em; }
</style>

<!--
Code is the domain where agents made the biggest leap, for four reasons.
First, developers are tech people. They adopt new tools quickly, try them on their own work and share what works, so the feedback loop between builders and users is short.
Second, programming languages are structured. Strict syntax and clear conventions make code easy for a model to read, write and refactor, and a compiler or type checker rejects what is invalid.
Third, the outcome is verifiable. Tests, compilers and linters give a fast, objective pass or fail. The agent loop can check its own work and correct itself, which is what makes a long autonomous run possible.
Fourth, there is a lot of material on the internet: open-source code, documentation and question sites such as Stack Overflow. Models were trained on huge amounts of it.
The developer desktop shows how fast this moved, in five steps. At the start of ChatGPT we copied code from a chat window and pasted it into VS Code. Then the agent moved into the editor, in a panel on the right-hand side. That panel grew until the agent took up half of the screen. Now many developers work in a full agent view in the terminal, with a tool such as Claude Code. The latest step is several agent windows in parallel, for example in tmux or a similar tool, each working on its own task.
The bottleneck shifts from writing code to specifying what to build and reviewing what was built.
-->

---
tag: Agentic software delivery
outline: 50
source: '<a href="https://martinfowler.com/articles/harness-engineering.html">Birgitta Böckeler: Harness engineering for coding agent users</a> (martinfowler.com). Meme: <a href="https://programmerhumor.io/ai-memes/how-to-be-a-vibe-coder-g2lw">programmerhumor.io</a>'
---

# Vibe coding vs SDLC

<div class="grid mt-1" style="grid-template-columns: 0.9fr 1.6fr; gap: 0.6rem">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-sunglasses-bold ico"></span> Vibe coding</div>
<img src="/img/vibe-coder-meme.png" style="margin: 0.1rem auto 0.3rem; display: block; max-height: 19rem; width: auto; border-radius: 6px" alt="Meme: how to be a vibe coder. Open the editor, prompt the AI, view the output, get a bunch of errors, ask the AI to fix them, now it is somehow worse">
</div>
<div v-click="2" class="pn">
<div class="hd"><span class="i-ph-gear-six-bold ico"></span> Full SDLC with a harness</div>
<img src="/img/sdlc-feedforward-feedback.png" class="w-full" style="margin-top: 0.3rem; border-radius: 6px; background: #fff" alt="Böckeler: examples of feedforward and feedback in the change lifecycle. Feedforward guides (LSP, architecture.md, AGENTS.md, skills) feed the coding agent; feedback sensors run in initial generation, the self-correction loop, human review and the pipeline">
</div>
</div>

<style>
.pn { padding: 0.6rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; line-height: 1.4; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.25rem; font-size: 0.72rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.strip { display: grid; grid-template-columns: 1fr 1rem 1fr 1rem 1fr 1rem 1fr 1rem 1fr; gap: 0.2rem; align-items: center; }
.strip img { width: 100%; }
.strip .ar { color: var(--dm-purple); font-size: 0.95rem; text-align: center; }
.cap { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 1.6rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.05em; }
</style>

<!--
Vibe coding is a term by Andrej Karpathy from February 2025: describe what you want, accept whatever the agent produces and never read the code. The meme says it with a smile: open the editor, prompt the AI, get a bunch of errors, ask the AI to fix them, and now it is somehow worse. For a prototype or a personal tool that is fine. For production code, speed without control creates technical debt faster than ever.
The right-hand picture is from Birgitta Böckeler's article on harness engineering on martinfowler.com. It shows what a full software development life cycle adds, over time. A harness is everything in an agent except the model: agent equals model plus harness. For coding agents the article looks at the controls a team builds around the agent it buys.
Guides steer the agent before it acts, which is feedforward: on the left an LSP, architecture.md, AGENTS.md, a knowledge graph through MCP, a how-to-test command and API docs. Sensors observe after it acts, which is feedback, and they run at four moments: during the initial generation, in the self-correction loop (code review, eslint, semgrep, test coverage, dependency checks), in human review and in the pipeline after integration, where mutation testing and architecture review join in. Pink marks inferential controls, teal marks computational ones. A harness needs both. With only feedback, the agent repeats the same mistakes. With only guides, we never learn whether the rules work.
The controls come in two kinds. Computational controls, such as tests, linters and type checkers, are fast and deterministic. Inferential controls, such as AI code review, are slower, more expensive and less certain. We run cheap checks early, in the self-correction loop, and expensive ones later in the pipeline, such as mutation tests and architecture review.
After integration the pipeline gives feedback again. The arrow in the picture shows the loop: humans or self-correcting agents create new commits based on the pipeline feedback.
The human steers by improving the harness. When a mistake keeps coming back, we improve a guide or a sensor so it becomes less likely. The harness does not remove the human. It directs human attention to where it matters most.
The article names three things a harness regulates: maintainability, which is the easiest to cover with computational sensors, architecture fitness, and behaviour, which is the hardest and still unresolved. Codebases with strong types and clear module boundaries are easier to harness.
This links back to the earlier slides: AGENTS.md and skills are guides, and the harness landscape slide shows how much of this each product gives out of the box.
-->

---
tag: Talk to your data
outline: 51
---

# Talk to your data

<div class="grid grid-cols-2 gap-8 mt-2 items-start">
<div v-click="1">
<Chat>
<ChatMsg from="user" avatar="/avatars/person-6.png" name="Sofie">What was net revenue per region last quarter, compared to target?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Data assistant">Q3 net revenue: Benelux €4.2M (103% of target), DACH €3.1M (94%), France €2.4M (88%). Source: finance KPIs, refreshed today at 06:00.</ChatMsg>
<ChatMsg from="user" avatar="/avatars/person-6.png" name="Sofie">Why is France below target?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Data assistant">France had 12% fewer orders in August while the average order value stayed flat. The drop sits in the Lyon and Marseille stores. Shall I break it down per store?</ChatMsg>
</Chat>
</div>
<div class="flex flex-col gap-3">
<div v-click="2" class="cap2">Three difficulties</div>
<div v-click="2" class="df"><div class="hd"><span class="ib"><span class="i-ph-question-bold"></span></span><b>Entity ambiguity</b><span class="i-ph-warning-bold wn"></span></div>Which "revenue": gross, net or booked?</div>
<div v-click="3" class="df"><div class="hd"><span class="ib"><span class="i-ph-clock-counter-clockwise-bold"></span></span><b>Data staleness</b><span class="i-ph-warning-bold wn"></span></div>The table was last refreshed 2 months ago.</div>
<div v-click="4" class="df"><div class="hd"><span class="ib"><span class="i-ph-table-bold"></span></span><b>Retrieval failure</b><span class="i-ph-warning-bold wn"></span></div>5,000 tables, and the agent picks the wrong one.</div>
</div>
</div>


<style>
.df { padding: 0.7rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.8rem; color: var(--dm-muted); }
.df .hd { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem; color: var(--dm-navy); font-size: 1rem; }
.df .ib { width: 2rem; height: 2rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1rem; }
.df .wn { margin-left: auto; color: var(--dm-purple); font-size: 1.2rem; }
.cap2 { font-size: 0.65rem; font-weight: 700; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.05em; }
</style>
<!--
Left, the dream: Sofie, a sales manager, asks a data assistant about net revenue per region and a follow-up about France (taken over from the Talk to your data module, the numbers are illustrative). Right, three things that go wrong behind such an answer.
Coding has tests as guardrails. Analytics often has a single correct answer from a single correct source, and no automatic way to prove an answer is right.
Three typical failures: entity ambiguity (which "revenue"?), stale data, and retrieval failure (the agent picks the wrong table).
One wrong number and business users stop trusting the tool.
The "Talk to your data" module of the AI Academy goes deep into this.
-->

---
tag: Talk to your data
outline: 52
---

# Tables need text-to-SQL, documents need RAG

<div class="grid grid-cols-2 gap-4 mt-1">
<div v-click class="pn2">
<div class="hd"><span class="i-ph-table-bold ico"></span> Structured data: text-to-SQL</div>
<svg viewBox="0 0 440 182" class="w-full" style="max-height:8.6rem"><defs><marker id="m080635" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#080635"/></marker></defs><rect x="4" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Question</text><path d="M72,78 L184,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="186" y="62" width="68" height="32" rx="7" style="fill:#080635;stroke:#080635;stroke-width:1.6"/><text x="220.0" y="76.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">LLM</text><text x="220.0" y="86.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">writes SQL</text><path d="M254,78 L365,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="367" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="401.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Answer</text><path d="M220,94 L220,126" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)" marker-start="url(#m080635)"/><text x="228" y="114" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">tool calls: SQL and rows</text><rect x="170" y="126" width="100" height="28" rx="7" style="fill:#fff;stroke:#080635;stroke-width:1.6"/><text x="220.0" y="143.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Data warehouse</text></svg>
</div>
<div v-click class="pn2">
<div class="hd"><span class="i-ph-files-bold ico"></span> Unstructured data: RAG</div>
<svg viewBox="0 0 440 182" class="w-full" style="max-height:8.6rem"><defs><marker id="m080635" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#080635"/></marker></defs><path d="M38,60 L38,40 L280,40 L280,60" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="159" y="37" text-anchor="middle" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">question</text><rect x="4" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Question</text><path d="M72,78 L123,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="125" y="62" width="68" height="32" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="159.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Retriever</text><path d="M193,78 L244,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="218" y="72" text-anchor="middle" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">passages</text><rect x="246" y="62" width="68" height="32" rx="7" style="fill:#080635;stroke:#080635;stroke-width:1.6"/><text x="280.0" y="76.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">LLM</text><text x="280.0" y="86.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">answers</text><path d="M314,78 L365,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="367" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="401.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Answer</text><path d="M159,126 L159,96" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="165" y="114" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">vectors</text><rect x="125" y="126" width="68" height="28" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="159.0" y="138.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Embedding</text><text x="159.0" y="148.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">model</text><rect x="4" y="126" width="68" height="28" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="143.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Documents</text><path d="M72,140 L123,140" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="205" y="143" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">indexing, in advance</text></svg>
</div>
</div>

<div v-click class="cap3">Data platforms ship this out of the box</div>
<div v-click class="grid grid-cols-3 gap-4">
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-databricks.svg" class="h-5" alt="Databricks logo"><strong>Databricks</strong></div>
<img src="/img/databricks-one-genie.gif" class="w-full h-[5.5rem] object-cover object-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Genie in Databricks One">
<div class="mt-1">Metric Views and Genie spaces, in Databricks One</div>
</div>
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-snowflake.svg" class="h-5" alt="Snowflake logo"><strong>Snowflake</strong></div>
<img src="/img/snowflake-cowork.png" class="w-full h-[5.5rem] object-cover object-left-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Snowflake CoWork">
<div class="mt-1">Semantic Views and Cortex Agents, in Snowflake Intelligence</div>
</div>
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-microsoft.svg" class="h-5" alt="Microsoft Fabric logo"><strong>Microsoft Fabric</strong></div>
<img src="/img/fabric-data-agent.png" class="w-full h-[5.5rem] object-cover object-left-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Fabric data agent">
<div class="mt-1">Power BI semantic models and Fabric data agents</div>
</div>
</div>

<style>
.pn2 { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.pn2 .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.2rem; font-size: 0.72rem; }
.pn2 .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.pn2 .cp { font-size: 0.6rem; line-height: 1.35; color: var(--dm-muted); margin-top: 0.15rem; }
.cap3 { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 0.5rem 0 0.25rem; text-transform: uppercase; letter-spacing: 0.05em; }
.pt { font-size: 0.58rem; line-height: 1.35; color: var(--dm-muted); }
.pt strong { color: var(--dm-navy); font-size: 0.7rem; }
</style>

<!--
Two kinds of data need two different approaches. Tables are structured: the LLM does not get the data, it gets tools. It writes SQL, the data warehouse runs it, and the rows come back, in as many rounds of tool calls as it needs. Then the LLM gives the answer. There is one right answer, so the quality of the context matters: the schema, a semantic layer with metrics defined once, and verified queries. The Talk to your data module goes deep into this.
Documents are unstructured: PDFs, wiki pages, tickets, emails. Here we use retrieval augmented generation. A retriever finds the passages that match the question, and the LLM answers from those passages. In parallel, and in advance, an embedding model turns the documents into vectors that the retriever searches. The core idea is easy, but making a useful implementation is hard: how we split documents into chunks, which embeddings we use, how we rank and how we check the answer. The RAG diagram follows the one in the PXL deck, slide 17.
The big data platforms ship the text-to-SQL part ready-made: a semantic model plus a chat agent plus the platform's access control. Databricks has Metric Views and Genie spaces, packaged for business users in Databricks One. Snowflake has Semantic Views and Cortex Agents, packaged as Snowflake Intelligence. Fabric has Power BI semantic models and Fabric data agents. All three follow the same pattern: a semantic model as the source of truth, an agent on top.
VERIFY: the Snowflake Intelligence product page now redirects to "Snowflake CoWork", the screenshot shows that name. VERIFY: the Microsoft Fabric tile.
-->

---
tag: Business processes
outline: 53
---

# Dark factory

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="mt-4"><svg viewBox="0 0 764 188" class="w-full" style="max-height:11rem"><defs><marker id="m080635" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#080635"/></marker><marker id="m543EDC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#543EDC"/></marker></defs><text x="52" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">CUSTOMER</text><rect x="4" y="34" width="96" height="44" rx="8" style="fill:#fff;stroke:#080635;stroke-width:1.6"/><text x="52.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">New claim</text><text x="52.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">submitted</text><path d="M101,56 L113,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="162" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">IT AUTOMATION</text><rect x="114" y="34" width="96" height="44" rx="8" style="fill:#e5e6ff;stroke:#080635;stroke-width:1.6"/><text x="162.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Validate</text><text x="162.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">data</text><path d="M211,56 L223,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="272" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">AI AGENT</text><rect x="224" y="34" width="96" height="44" rx="8" style="fill:#543EDC;stroke:#543EDC;stroke-width:1.6"/><text x="272.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">Assess fraud</text><text x="272.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">and risk</text><path d="M321,56 L333,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="382" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">AI AGENT</text><rect x="334" y="34" width="96" height="44" rx="8" style="fill:#543EDC;stroke:#543EDC;stroke-width:1.6"/><text x="382.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">Decide</text><text x="382.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">settlement</text><path d="M431,56 L443,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="492" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">AI AGENT</text><rect x="444" y="34" width="96" height="44" rx="8" style="fill:#543EDC;stroke:#543EDC;stroke-width:1.6"/><text x="492.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">Draft closing</text><text x="492.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">letter</text><path d="M541,56 L553,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="602" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">IT AUTOMATION</text><rect x="554" y="34" width="96" height="44" rx="8" style="fill:#e5e6ff;stroke:#080635;stroke-width:1.6"/><text x="602.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Execute</text><text x="602.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">payout</text><path d="M651,56 L663,56" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="712" y="26" text-anchor="middle" style="font-size:7.5px;font-weight:700;letter-spacing:0.05em;fill:#4b4b6b;font-family:DM Sans,sans-serif">OUTCOME</text><rect x="664" y="34" width="96" height="44" rx="8" style="fill:#080635;stroke:#080635;stroke-width:1.6"/><text x="712.0" y="53.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">Paid</text><text x="712.0" y="64.9" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">in minutes</text><g v-click="1"><path d="M272,80 L272,126" style="fill:none;stroke:#543EDC;stroke-width:1.4;stroke-dasharray:4 3" marker-end="url(#m543EDC)"/><path d="M382,80 L382,126" style="fill:none;stroke:#543EDC;stroke-width:1.4;stroke-dasharray:4 3" marker-end="url(#m543EDC)"/><path d="M492,80 L492,126" style="fill:none;stroke:#543EDC;stroke-width:1.4;stroke-dasharray:4 3" marker-end="url(#m543EDC)"/><text x="388" y="108" text-anchor="start" style="font-size:7.5px;fill:#543EDC;font-family:DM Sans,sans-serif">escalates when unsure</text><rect x="224" y="128" width="326" height="52" rx="9" style="fill:#fff;stroke:#543EDC;stroke-width:1.6;stroke-dasharray:5 4"/><text x="387" y="148" text-anchor="middle" style="font-size:10.5px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Human in the loop</text><text x="387" y="164" text-anchor="middle" style="font-size:8.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">complex, disputed or high-value claims: about 5% of cases</text></g></svg></div>

<div class="grid grid-cols-3 gap-4 mt-4">
<div v-click="2" class="rc"><div class="hd"><span class="sq" style="background:#e5e6ff;border-color:#080635"></span><b>Standard IT automation</b></div>Fixed rules and known inputs. Deterministic, fast and repeatable.</div>
<div v-click="2" class="rc"><div class="hd"><span class="sq" style="background:#543EDC;border-color:#543EDC"></span><b>AI agent</b></div>Reads messy information, reasons over it, decides and calls tools to act.</div>
<div v-click="2" class="rc"><div class="hd"><span class="sq" style="background:#fff;border-color:#543EDC"></span><b>Human in the loop</b></div>Stays accountable and handles the hard edge cases the agent escalates.</div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.rc { padding: 0.7rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.78rem; color: var(--dm-muted); line-height: 1.4; }
.rc .hd { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.25rem; color: var(--dm-navy); font-size: 0.9rem; }
.rc .sq { width: 0.9rem; height: 0.9rem; border-radius: 3px; border: 1.5px solid; }
</style>

<!--
A business process is a series of steps that people repeat for every case: a claim comes in, an invoice arrives, a customer sends an email. Business process automation means a computer does steps of that process instead of a person.
We know classic automation: IT automation, scripts, workflow tools and RPA, robotic process automation. It handles steps with fixed rules and known inputs. It is deterministic, fast and repeatable, but it breaks when the input is messy, such as a free-text email or a scanned form.
An agent adds the steps that need reading and judgement. It perceives the context, reasons over messy information, decides and calls tools to act. The diagram shows an insurance claim. The customer submits a claim, IT automation validates the data, three agent steps assess fraud and risk, decide the settlement and draft the closing letter, and IT automation executes the payout. The claim is paid in minutes. This is straight-through processing: no person touches the case, and it takes seconds to minutes instead of days.
The human stays in the loop. In the example about 5% of the cases are complex, disputed or high-value. The agent escalates those, and an expert handles them and stays accountable. The 5% is an illustration from our own material, the real share depends on the process and on how much we trust the agent.
Agents, IT automation and humans go hand in hand. We use each where it is strongest: fixed rules for the predictable steps, agents for the judgement steps, people for accountability and hard cases.
The goal is to apply AI to reduce manual work and the throughput time of jobs.
VERIFY: the 5% and the step names are illustrative, taken from the internal Facts and Breakfast of 26 June 2026.
-->

---
tag: Agentic capabilities
outline: 54
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---

# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-4">

| Term | Definition |
|---|---|
| **Coding agent** | An agent that reads, writes, runs and reviews code, such as Claude Code or GitHub Copilot. |
| **SDLC** | The software development life cycle: plan, build, test, review, release and operate. |
| **Vibe coding** | Describing what you want and accepting whatever the agent writes, without reading the code. Fine for prototypes. |
| **Agentic engineering** | Keeping the speed of coding agents and adding guardrails: a spec, tests, review and shared standards. |
| **Dark factory** | A process that runs with almost no humans in the loop, like a factory with the lights off. |
| **Semantic layer** | Business definitions, such as metrics and entities, stored outside the BI tool so an agent can use them. |
| **Talk to your data** | Business users ask questions about data in plain language and an agent answers. |
| **RPA** | Robotic process automation: scripts that click through steps with fixed rules. |
| **Human in the loop** | A person checks or approves the decisions that have impact. |

</div>

<style>
.vocab-table td:first-child { width: 13rem; white-space: nowrap; }
.vocab-table table { font-size: 0.72rem; }
.vocab-table td, .vocab-table th { padding-top: 0.28rem; padding-bottom: 0.28rem; }
</style>

<!--
A recap of the terms from the section on agentic capabilities.
A coding agent is an agent that reads, writes, runs and reviews code, such as Claude Code or GitHub Copilot.
SDLC is the software development life cycle: plan, build, test, review, release and operate.
Vibe coding, a term by Andrej Karpathy from February 2025, is describing what you want and accepting whatever the agent writes, without reading the code. Fine for prototypes.
Agentic engineering keeps the speed of coding agents and adds guardrails: a spec, tests the agent must pass, human review and instructions that encode the team's standards.
A dark factory is a process that runs with almost no humans in the loop, like a factory with the lights off.
The semantic layer holds the business definitions, such as metrics and entities, outside the BI tool, so an agent can use them and a question about revenue always means the same revenue.
Talk to your data: business users ask questions about data in plain language and an agent answers from a semantic model.
RPA, robotic process automation, is classic automation: scripts that click through steps with fixed rules. Agents take over the steps that need judgement.
Human in the loop: a person checks or approves the decisions that have impact.
-->

---
layout: end
outline: 55
---

# Thank you

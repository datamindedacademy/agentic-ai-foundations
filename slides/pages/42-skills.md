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

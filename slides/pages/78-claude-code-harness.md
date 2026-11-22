---
outline: 78
tag: Wrap-up
source: 'Claude Code docs: <a href="https://docs.claude.com/en/docs/claude-code/overview">docs.claude.com/en/docs/claude-code</a> · what the proxy shows in proxy/captures/'
review: new
reviewNote: "New: Claude Code as the same harness picture; fewer, bigger chips"
---

# Claude Code: the same picture, <span class="dm-accent">fully loaded</span>

<div class="cch">
<div class="bar"><span class="i-ph-chat-circle-text-bold"></span><b>Entrypoint</b><span class="ch j5">Terminal</span><span class="ch">IDEs</span><span class="ch">Desktop, web</span><span class="ch">SDK</span><em class="lg"><span class="ch j5">= J5 has it too</span></em></div>
<div class="hn">
<div class="hn-lbl">Harness</div>
<div class="pn"><div class="hd"><span class="i-ph-flow-arrow-bold"></span>Orchestration</div><span class="ch j5">Agent loop</span><span class="ch">Subagents</span><span class="ch">Hooks</span><span class="ch">Plan mode</span></div>
<div class="pn"><div class="hd"><span class="i-ph-wrench-bold"></span>Tools</div><span class="ch j5">Bash</span><span class="ch j5">File tools</span><span class="ch">Search</span><span class="ch">Web fetch</span></div>
<div class="pn"><div class="hd"><span class="i-ph-shield-check-bold"></span>Permissions</div><span class="ch j5">Ask y/n</span><span class="ch">Rules</span><span class="ch">Modes</span><span class="ch">Sandbox</span></div>
<div class="pn"><div class="hd"><span class="i-ph-stack-bold"></span>Context</div><span class="ch j5">System prompt</span><span class="ch j5">History</span><span class="ch">Reminders</span><span class="ch">Auto-compact</span></div>
<div class="pn"><div class="hd"><span class="i-ph-database-bold"></span>Memory</div><span class="ch">CLAUDE.md</span><span class="ch">Auto memory</span><span class="ch">Resume</span></div>
<div class="pn"><div class="hd"><span class="i-ph-puzzle-piece-bold"></span>Extensions</div><span class="ch">MCP</span><span class="ch">Skills</span><span class="ch">Plugins</span></div>
</div>
<div class="bar api"><span class="i-ph-cloud-bold"></span><b>API side</b><span class="ch j5">Claude model</span><span class="ch">Small model for side calls</span><span class="ch">Web search</span><span class="ch">Prompt cache</span></div>
</div>

<style>
.cch { display: flex; flex-direction: column; gap: 0.45rem; margin-top: 0.1rem; margin-bottom: 1.6rem; }
.cch .bar { display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; padding: 0.3rem 0.8rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; }
.cch .bar.api { border-color: var(--dm-purple); background: #f3f1ff; }
.cch .bar b { font-size: 1.05rem; color: var(--dm-navy); margin-right: 0.3rem; }
.cch .bar > [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); }
.cch .bar .lg { margin-left: auto; font-style: normal; }
.cch .hn { position: relative; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.5rem; padding: 1.5rem 0.5rem 0.5rem; border: 2px dashed var(--dm-navy); border-radius: 14px; }
.cch .hn-lbl { position: absolute; top: 0.3rem; left: 0.8rem; font-size: 0.95rem; font-weight: 700; color: var(--dm-navy); }
.cch .pn { display: flex; flex-wrap: wrap; align-content: flex-start; gap: 0.35rem; padding: 0.45rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.cch .hd { width: 100%; display: flex; align-items: center; gap: 0.4rem; font-size: 1.15rem; font-weight: 700; color: var(--dm-navy); margin-bottom: 0; }
.cch .hd [class^="i-ph"] { font-size: 1.3rem; color: var(--dm-purple); }
.cch .ch { padding: 0.1rem 0.6rem; border-radius: 999px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 1rem; color: var(--dm-navy); white-space: nowrap; }
.cch .ch.j5 { background: #e9f8dc; border-color: #8fdb3d; font-weight: 700; color: #2f6b0c; }
</style>

<!--
Same picture as at the start, now for a finished product. Every box you built today is in Claude Code too (green), and around it a lot more. Orchestration: the same agent loop, plus subagents that run in their own context, a plan mode, hooks that run your scripts before or after a tool, and auto-compact that summarises the history when the context fills up. Tools: bash and the file tools like J5, plus search, web access and a to-do list. Permissions: where J5 asks y/n every time, Claude Code has allow, ask and deny rules per tool, permission modes and a sandbox. Context: the system prompt and the history like J5, plus the system reminders and the cache markers we saw in the proxy. Memory: CLAUDE.md files and an automatic memory, and you can resume a session. Extensions: MCP servers, skills, plugins and slash commands. Entrypoints: the terminal, the IDEs, desktop and web. Entrypoints also include headless mode and the Agent SDK. At the bottom, what runs on Anthropic's side, not on your laptop: the main Claude model, a small model for side calls such as the session title, web search (a server tool: the model asks for it and Anthropic's API runs the search and puts the results in the response; Claude Code never runs it), the prompt cache behind the cache markers, and token counting. Web fetch, by contrast, runs on your machine. That's the 65,741 characters: every box adds a bit to the context.

VERIFY: the feature list against the current Claude Code docs before presenting; it changes every few weeks.
-->

---
tag: What's in a "hi"
source: 'proxy/captures/02_first_turn.json, messages[0].content'
outline: 55
---

# Your "hi" arrives with company

<div class="grid mt-4" style="grid-template-columns: 21rem 1fr; gap: 1.4rem; align-items: center">
<div class="turn">
<div class="lb">messages[0] · role: user</div>
<div class="blk r">&lt;system-reminder&gt; deferred tools</div>
<div class="blk r">&lt;system-reminder&gt; skills</div>
<div class="blk r">&lt;system-reminder&gt; selected lines</div>
<div class="blk r">&lt;system-reminder&gt; currentDate</div>
<div class="blk y">hi!</div>
</div>
<div class="flex flex-col gap-2">
<div class="rr"><span class="i-ph-toolbox-bold"></span><div><b>Deferred tools</b>Tool names to load on demand, MCP tools too</div></div>
<div class="rr"><span class="i-ph-lightning-bold"></span><div><b>Skills</b>Every skill, with its description</div></div>
<div class="rr"><span class="i-ph-cursor-text-bold"></span><div><b>Your selection in VS Code</b>"The user selected the lines 72 to 72 from plan.md"</div></div>
<div class="rr"><span class="i-ph-calendar-bold"></span><div><b>The date</b>"Today's date is 2026-04-06"</div></div>
<div class="rr"><span class="i-ph-brain-bold"></span><div><b>Memory</b>Your CLAUDE.md, when you have one</div></div>
</div>
</div>

<style>
.turn { display: flex; flex-direction: column; gap: 0.35rem; padding: 0.8rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; }
.turn .lb { font-family: monospace; font-size: 0.85rem; color: var(--dm-muted); margin-bottom: 0.1rem; }
.turn .blk { padding: 0.4rem 0.7rem; border-radius: 8px; font-family: monospace; font-size: 0.9rem; }
.turn .blk.r { background: #fde3dd; color: #a8381f; border-left: 5px solid #fc6b51; }
.turn .blk.y { background: #e6f7d4; color: #2f6b0c; border-left: 5px solid #8fdb3d; font-weight: 700; }
.rr { display: flex; align-items: center; gap: 0.8rem; padding: 0.4rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.95rem; line-height: 1.3; color: var(--dm-muted); }
.rr [class^="i-ph"] { font-size: 1.5rem; color: var(--dm-purple); flex: none; }
.rr b { display: block; font-size: 1.05rem; color: var(--dm-navy); }
</style>

<!--
Your message is not sent alone. Before your "hi!", Claude Code puts four system-reminder blocks in the same user turn: the deferred tools (tool names it can load later, MCP tools land here too), the list of skills with their descriptions, the line you had selected in VS Code, and the date. Memory (your CLAUDE.md files) is added the same way when you have one. The model can't tell who wrote what: to the model, all of it is "the user".

VERIFY: That CLAUDE.md memory arrives as a system-reminder in the current Claude Code version; the capture has no CLAUDE.md.
-->

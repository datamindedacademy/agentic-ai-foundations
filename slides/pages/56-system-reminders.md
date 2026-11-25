---
tag: What's in a "hi"
source: 'proxy/captures/01_session_title.json · 02_first_turn.json · 03_tool_call.json (Claude Code 2.1, April 2026)'
outline: 57
review: edit
reviewNote: "Jesus: the extras mapped onto the drawing, one part per click"
clicks: 5
---

# What Claude Code adds to your "hi"

<div class="grid cca mt-4" style="grid-template-columns: auto 18rem; gap: 1.4rem; align-items: center">
<HarnessSchema :hl="[['', 'entry', 'tools', 'orchestration', 'memory', 'llm'][$clicks]]" harness-label="Claude Code" entry="Terminal or IDE" orchestration="Its loop" memory="Its memory" tools="Its tools" llm="Claude" />
<div class="flex flex-col gap-2">
<div v-show="$clicks === 0" class="pt hint"><span class="i-ph-cursor-click-bold"></span><div>Click through the picture: what Claude Code puts in each part</div></div>
<div v-for="(it, i) in [
  { part: 'Entrypoint', icon: 'i-ph-chat-circle-text-bold', html: 'Your message gets extras: every <b>skill</b>, your <b>selection</b>, the <b>date</b>' },
  { part: 'Tools', icon: 'i-ph-wrench-bold', html: '<b>9 tools</b> with long descriptions: <b>half</b> the call' },
  { part: 'Orchestration', icon: 'i-ph-flow-arrow-bold', html: 'A <b>27k-character</b> system prompt, and a <b>side call</b> to name the session' },
  { part: 'Memory', icon: 'i-ph-database-bold', html: 'The <b>whole history</b> every turn, plus <b>CLAUDE.md</b>' },
  { part: 'LLM', icon: 'i-ph-brain-bold', html: 'Reads <b>~16k tokens</b> before your &quot;hi&quot;' },
]" :key="i" v-show="$clicks === i + 1" class="pt on">
<span :class="it.icon"></span><div><b class="hd">{{ it.part }}</b><span v-html="it.html"></span></div>
</div>
</div>
</div>

<style>
.cca .pt { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.9rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 1.3rem; line-height: 1.4; color: var(--dm-muted); }
.cca .pt .hd { display: block; margin-bottom: 0.3rem; font-size: 1.4rem; color: var(--dm-navy); }
.cca .pt :deep(b), .cca .pt b { color: var(--dm-navy); }
.cca .pt [class^="i-ph"] { flex: none; font-size: 1.8rem; color: var(--dm-purple); margin-top: 0.1rem; }
.cca .pt.on { border: 2px solid #fc6b51; background: #fff1ed; }
</style>

<!--
Same picture again, now filled with what Claude Code adds. One click per part: the part lights up in the drawing and its card shows on the right.
Click 1, entrypoint: before your "hi!", Claude Code adds system-reminder blocks with the skills, the line you had selected in VS Code and the date. To the model, all of that is "the user".
Click 2, tools: 9 tool definitions with long descriptions, about half of the 65k characters.
Click 3, orchestration: the system prompt, 27,000 characters: read a line or two out loud. The emoji rule explains why Claude Code never uses emojis; there's a list of risky actions to confirm first (rm -rf, force-push, git reset --hard). And a call you never see: before your answer it asks Haiku for a 3–7 word session title (01_session_title.json).
Click 4, memory: it resends the whole history every turn (03_tool_call.json), plus your CLAUDE.md, and marks the stable prefix with cache_control so those 16k tokens aren't paid in full every time.
Click 5, the LLM: it reads all of that, about 16k tokens, before it writes a word about your "hi". On a 9B laptop model that was the 3 minutes.

VERIFY: The capture is from Claude Code 2.1 (April 2026). Recheck against a fresh capture before presenting, and check that CLAUDE.md memory still arrives as a system-reminder.
-->

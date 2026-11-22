---
tag: What's in a "hi"
source: 'proxy/captures/01_session_title.json · 02_first_turn.json · 03_tool_call.json (Claude Code 2.1, April 2026)'
outline: 56
review: new
reviewNote: "Reworked: merged slide, plainer title and headings"
---

# What Claude Code adds to your "hi"

<div class="grid grid-cols-3 gap-5 mt-6 cmp3">
<div class="c">
<div class="hd"><span class="i-ph-chat-text-bold"></span>In your message</div>
<ul><li>Every skill, with its description</li><li>The lines you selected in VS Code</li><li>Today's date</li><li>Your memory files</li></ul>
</div>
<div v-click="1" class="c">
<div class="hd"><span class="i-ph-scroll-bold"></span>In the system prompt</div>
<ul><li>"Only use emojis if the user explicitly requests it."</li><li>Risky commands to confirm first: <code>rm -rf</code>, force-push</li><li>How its memory works</li></ul>
</div>
<div v-click="2" class="c navy">
<div class="hd"><span class="i-ph-eye-slash-bold"></span>Hidden from the UI</div>
<ul><li>A side call to a small model, to name the session</li><li>The whole history, every turn</li><li>Cache markers to make repeats cheaper</li></ul>
</div>
</div>

<style>
.cmp3 .c { min-height: 19rem; padding: 1.1rem 1.2rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; }
.cmp3 .hd { display: flex; align-items: center; gap: 0.55rem; font-size: 1.4rem; font-weight: 700; color: var(--dm-navy); margin-bottom: 0.8rem; }
.cmp3 .hd [class^="i-ph"] { font-size: 1.8rem; color: var(--dm-purple); }
.cmp3 ul { margin: 0 !important; padding-left: 1.1rem !important; }
.cmp3 li { font-size: 1.25rem; line-height: 1.35; color: var(--dm-muted); margin: 0.85rem 0 !important; }
.cmp3 .navy { background: var(--dm-navy); border-color: var(--dm-navy); }
.cmp3 .navy .hd { color: #fff; }
.cmp3 .navy .hd [class^="i-ph"] { color: var(--dm-lavender); }
.cmp3 .navy li { color: #e5e6ff; }
</style>

<!--
Three places where extra context comes from. Inside your own message: before your "hi!", Claude Code adds system-reminder blocks with the skills, the line you had selected in VS Code, the date, and your CLAUDE.md memory. To the model, all of that is "the user". Click 1, the system prompt, 27,000 characters: read a line or two out loud. The emoji rule explains why Claude Code never uses emojis; there's a list of risky actions to confirm first (rm -rf, force-push, git reset --hard) and a whole section on its file-based memory. Click 2, what you never see: before your answer it asks Haiku for a 3–7 word session title (01_session_title.json), it resends the whole history every turn (03_tool_call.json), and it marks the stable prefix with cache_control so those 16k tokens aren't paid in full every time.

VERIFY: The capture is from Claude Code 2.1 (April 2026). Recheck against a fresh capture before presenting, and check that CLAUDE.md memory still arrives as a system-reminder.
-->

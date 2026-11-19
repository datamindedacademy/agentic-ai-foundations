---
tag: What's in a "hi"
source: 'proxy/captures/02_first_turn.json, system[0] to system[3]'
outline: 11
---

# Things you find in the system prompt

<div class="grid grid-cols-2 gap-4 mt-4">
<div class="qc"><div class="q">x-anthropic-billing-header: cc_version=2.1.92</div><p>The first system block is a billing header.</p></div>
<div class="qc"><div class="q">Only use emojis if the user explicitly requests it.</div><p>Style lives in the prompt, not in the model.</p></div>
<div class="qc"><div class="q">rm -rf, … force-pushing, <span style="white-space: nowrap">git reset --hard</span></div><p>A list of risky actions to confirm first.</p></div>
<div class="qc"><div class="q"># auto memory · You have a persistent, file-based memory system</div><p>Memory is a prompt section plus files.</p></div>
</div>

<style>
.qc { padding: 0.9rem 1.1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-left: 6px solid var(--dm-purple); border-radius: 10px; }
.qc .q { font-family: monospace; font-size: 1.05rem; font-weight: 700; color: var(--dm-navy); line-height: 1.4; }
.qc p { margin: 0.5rem 0 0 !important; font-size: 1.05rem; color: var(--dm-muted); }
</style>

<!--
27,000 characters of instructions. Read a few lines out loud. The first system block is a billing header, not an instruction. The tone rules ("only use emojis if the user explicitly requests it") explain why Claude Code never uses emojis. There are safety rules, a list of risky actions to confirm first (rm -rf, force-push, git reset --hard), and a whole section on how its file-based memory works. Every one of these lines is read again on every turn.
-->

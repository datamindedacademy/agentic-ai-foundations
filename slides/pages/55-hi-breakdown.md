---
tag: What's in a "hi"
source: 'proxy/captures/02_first_turn.json (Claude Code 2.1, April 2026) · ~4 characters per token'
outline: 56
review: new
reviewNote: "Reworked: '~16k tokens before hi' moved in from the cut slide"
---

# 65,741 characters sent. You typed <span class="dm-accent">3</span>.

<div class="flex mt-10" style="height: 4.2rem; border-radius: 10px; overflow: hidden">
<div style="flex: 34142; background: #080635"></div>
<div style="flex: 27407; background: #543edc"></div>
<div style="flex: 4189; background: #fc6b51"></div>
<div style="width: 5px; background: #8fdb3d"></div>
</div>

<div class="grid grid-cols-4 gap-6 mt-8">
<div class="lgd" style="border-top-color: #080635"><b>52% · tools</b>9 tool definitions with long descriptions</div>
<div class="lgd" style="border-top-color: #543edc"><b>42% · system</b>The system prompt: rules, style, memory</div>
<div class="lgd" style="border-top-color: #fc6b51"><b>6% · reminders</b>Injected into your message: skills, date, IDE</div>
<div class="lgd" style="border-top-color: #8fdb3d"><b>0.005% · you</b>"hi!"</div>
</div>

<div v-click="1" class="callout mt-7" style="font-size: 1.3rem">≈ 16,000 tokens before "hi". A 9B laptop model reads all of it before it writes a word: that was the 3 minutes.</div>

<style>
.lgd { border-top: 6px solid; padding-top: 0.8rem; font-size: 1.2rem; color: var(--dm-muted); line-height: 1.4; }
.lgd b { display: block; font-family: 'El Messiri', Arial, serif; font-size: 1.7rem; color: var(--dm-navy); margin-bottom: 0.35rem; }
</style>

<!--
Walk the room through the JSON live if the demo works; otherwise open proxy/captures/02_first_turn.json. Point out: tools are the biggest chunk, not the system prompt. The system-reminders are written by the harness but sent as if the user said them. 65,741 characters is roughly 16k tokens. Click: that's the answer to the 3-minute wait. Before the model writes a single word, it reads everything. A frontier model on a datacenter GPU with prompt caching reads that in a blink; a 9B model on a laptop doesn't. In the LM Studio chat, "hi" was a dozen tokens.
-->

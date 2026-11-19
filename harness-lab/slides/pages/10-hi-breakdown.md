---
tag: What's in a "hi"
source: 'proxy/captures/02_first_turn.json (Claude Code 2.1, April 2026) · ~4 characters per token'
outline: 10
---

# 65,741 characters sent. You typed <span class="dm-accent">3</span>.

<div class="flex mt-8" style="height: 3.2rem; border-radius: 10px; overflow: hidden">
<div style="flex: 34142; background: #080635"></div>
<div style="flex: 27407; background: #543edc"></div>
<div style="flex: 4189; background: #fc6b51"></div>
<div style="width: 5px; background: #8fdb3d"></div>
</div>

<div class="grid grid-cols-4 gap-5 mt-6">
<div class="lgd" style="border-top-color: #080635"><b>52% · tools</b>9 tool definitions with long descriptions</div>
<div class="lgd" style="border-top-color: #543edc"><b>42% · system</b>The system prompt: rules, style, memory</div>
<div class="lgd" style="border-top-color: #fc6b51"><b>6% · reminders</b>Injected into your message: skills, date, IDE</div>
<div class="lgd" style="border-top-color: #8fdb3d"><b>0.005% · you</b>"hi!"</div>
</div>

<style>
.lgd { border-top: 5px solid; padding-top: 0.6rem; font-size: 0.75rem; color: var(--dm-muted); line-height: 1.35; }
.lgd b { display: block; font-family: 'El Messiri', Arial, serif; font-size: 1.25rem; color: var(--dm-navy); margin-bottom: 0.2rem; }
</style>

<!--
Walk the room through the JSON live if the demo works; otherwise open proxy/captures/02_first_turn.json. Point out: tools are the biggest chunk, not the system prompt. The system-reminders are written by the harness but sent as if the user said them. 65,741 characters is roughly 16k tokens.
-->

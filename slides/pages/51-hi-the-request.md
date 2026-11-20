---
tag: What's in a "hi"
source: 'proxy/captures/02_first_turn.json, shortened · the full file is in the repo'
outline: 51
---

# POST /v1/messages, abridged

<div class="demo-badge"><span class="i-ph-presentation-chart-bold"></span>Demo</div>

<div class="grid req" style="grid-template-columns: minmax(0, 1fr) 13rem; gap: 0.9rem; align-items: start">
<div>

```json
{
  "model": "claude-sonnet-4-6",
  "system": [
    "You are Claude Code, Anthropic's official CLI for Claude.",
    "You are an interactive agent … (11,696 chars)",
    "# Session-specific guidance … (15,646 chars)" ],
  "tools": [ Agent, Bash, Edit, Glob, Grep, Read,
             Skill, ToolSearch, Write ],
  "messages": [ { "role": "user", "content": [
    "<system-reminder> The following deferred tools …",
    "<system-reminder> The following skills …",
    "<system-reminder> The user selected the lines …",
    "<system-reminder> # currentDate … 2026-04-06 …",
    { "text": "hi!", "cache_control": { "type": "ephemeral" } }
  ] } ],
  "max_tokens": 8000, "stream": true
}
```

</div>
<div class="flex flex-col gap-3">
<div class="lg" style="border-left-color: #543edc"><b>system</b>27k characters of rules and style</div>
<div class="lg" style="border-left-color: #080635"><b>tools</b>9 definitions, 34k characters</div>
<div class="lg" style="border-left-color: #fc6b51"><b>reminders</b>Added to your message by the harness</div>
<div class="lg" style="border-left-color: #8fdb3d"><b>you</b>3 characters</div>
</div>
</div>

<style>
.req .slidev-code { font-size: 0.9rem !important; line-height: 1.3 !important; padding: 0.5rem 0.8rem !important; }
.lg { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-left: 6px solid; border-radius: 10px; font-size: 0.95rem; line-height: 1.3; color: var(--dm-muted); }
.lg b { display: block; font-size: 1.1rem; color: var(--dm-navy); }
</style>

<!--
Point at the shape: system is a list of text blocks, tools is a list of definitions (shown by name only), and messages has ONE user turn that holds four system-reminders before the "hi!". The cache_control marker on the last block tells the API it may cache everything up to there. Open the real file or the call viewer to show the full size.

Demo (replaces the old inspect lab): walk 02_first_turn.json live. Mark system, tools, the system-reminders and the user's text; find cache_control; open the hidden call in 01_session_title.json (which model, and why?). Participants can repeat it in the extra "Inspect Claude Code's request".
-->

---
tag: The story
source: 'From the meetup talk runbook (ai-meetup-harness-workshop/talk-runbook.md)'
outline: 52
review: keep
---

# So I pointed Claude Code at it

<div class="cmd mt-2">

```bash
ANTHROPIC_BASE_URL=http://127.0.0.1:1234 \
ANTHROPIC_AUTH_TOKEN=local \
CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536 \
CLAUDE_CODE_MODEL_CAPABILITIES=-mid_conv_system \
claude --model qwen/qwen3.5-9b
```

</div>

<div class="flow small mt-5">
<div class="sn navy"><span class="i-ph-terminal-window-bold"></span><b>Terminal</b><span class="sub">you type "hi"</span></div>
<div class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-robot-bold"></span><b>Claude Code</b><span class="sub">the harness</span></div></div>
<div class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-plug-bold"></span><b>LM Studio :1234</b><span class="sub">local API</span></div></div>
<div class="step"><div class="arr">→</div><div class="sn navy"><span class="i-ph-cpu-bold"></span><b>Qwen 3.5 9B</b><span class="sub">on the laptop</span></div></div>
</div>

<style>
.cmd .slidev-code { font-size: 1.05rem !important; line-height: 1.6 !important; padding: 0.8rem 1.2rem !important; }
</style>

<!--
Claude Code reads its API address from ANTHROPIC_BASE_URL. Point it at LM Studio and pass the local model name. Two extra settings make it work: CLAUDE_CODE_MAX_CONTEXT_TOKENS must match the context length you loaded the model with (Claude Code doesn't know this model and would assume 200k), and -mid_conv_system stops Claude Code from sending a system message mid-conversation, which LM Studio refuses with a 400. Then: say "hi".
-->

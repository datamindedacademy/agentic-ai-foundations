---
tag: The story
outline: 53
review: edit
reviewNote: "Jesus: back to the anchor drawing: Claude Code is the harness, Qwen in LM Studio the LLM"
---

# So I pointed Claude Code at it

<div class="cmd">

```bash
ANTHROPIC_BASE_URL=http://127.0.0.1:1234 claude --model qwen/qwen3.5-9b
```

</div>

<div class="mt-1">
<HarnessSchema :hl="['harness', 'llm']" agent-label="All on my laptop" harness-label="Claude Code" entry='Terminal: "hi"' orchestration="Its loop" memory="Its memory" tools="Its tools" llm="Qwen 3.5 9B in LM Studio :1234" />
</div>

<style>
.cmd .slidev-code { font-size: 0.95rem !important; line-height: 1.45 !important; padding: 0.6rem 1.2rem !important; }
</style>

<!--
Claude Code reads its API address from ANTHROPIC_BASE_URL. Point it at LM Studio and pass the local model name. The full command (from the meetup talk runbook, ai-meetup-harness-workshop/talk-runbook.md): ANTHROPIC_BASE_URL=http://127.0.0.1:1234 ANTHROPIC_AUTH_TOKEN=local CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536 CLAUDE_CODE_MODEL_CAPABILITIES=-mid_conv_system claude --model qwen/qwen3.5-9b. Two extra settings make it work: CLAUDE_CODE_MAX_CONTEXT_TOKENS must match the context length you loaded the model with (Claude Code doesn't know this model and would assume 200k), and -mid_conv_system stops Claude Code from sending a system message mid-conversation, which LM Studio refuses with a 400. Back to the picture: Claude Code is the harness, Qwen in LM Studio is the LLM, and all of it runs on my laptop. Then: say "hi".
-->

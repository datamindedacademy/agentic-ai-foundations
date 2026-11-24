---
tag: Build our own
source: 'docs/talk-runbook.md · .env: ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api'
outline: 62
review: edit
reviewNote: "Same drawing as the story (54): now J5 and the workshop model behind the proxy"
---

# Run it through the proxy

<div class="mt-0">
<HarnessSchema :hl="['harness']" harness-label="J5" :hide="['tools']" :agent-frame="false" entry='Terminal: "hi"' orchestration="A while loop" memory="A list you resend" llm="qwen/qwen3.5-9b · OpenRouter" proxy="Proxy :8080" />
</div>

<div class="cmd mt-2">

```bash
proxy/start.sh                                              # terminal 1
uv run --project agent python agent/mini/j5_00_vanilla.py   # terminal 2
```

</div>

<div class="grid grid-cols-3 gap-3 mt-2 seen">
<div><span class="i-ph-arrow-right-bold"></span><p><b>One <code>POST</code> per turn</b>Every message you type is one call to the model.</p></div>
<div><span class="i-ph-stack-bold"></span><p><b><code>messages</code> grows by two</b>Your question and the answer are added each turn.</p></div>
<div><span class="i-ph-trend-up-bold"></span><p><b><code>usage.input_tokens</code> climbs</b>The whole history goes along again, and you pay for it again.</p></div>
</div>

<style>
.cmd .slidev-code { font-size: 0.9rem !important; line-height: 1.45 !important; padding: 0.5rem 1rem !important; }
.seen > div { display: flex; align-items: flex-start; gap: 0.5rem; padding: 0.4rem 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; color: var(--dm-navy); }
.seen p { margin: 0 !important; font-size: 0.85rem; line-height: 1.3; color: var(--dm-muted); }
.seen p b { display: block; font-size: 0.95rem; color: var(--dm-navy); margin-bottom: 0.15rem; }
.seen [class^="i-ph"] { color: var(--dm-purple); font-size: 1.4rem; flex: none; margin-top: 0.1rem; }
</style>

<!--
Same picture and same proxy as the story, but now the harness is J5 and the model is qwen/qwen3.5-9b on OpenRouter. No tools yet: step 1 is chat only. .env already points ANTHROPIC_BASE_URL at http://127.0.0.1:8080/api, so J5 talks to the proxy without knowing it. Type "hi", then open the viewer: one POST per turn, the messages list grows by two each turn, and usage shows the input tokens. Compare with what Claude Code sent.
-->

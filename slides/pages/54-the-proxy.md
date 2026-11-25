---
tag: The story
source: 'Reverse mode: no certificates · proxy/README.md · docs/talk-runbook.md'
outline: 55
review: edit
reviewNote: "Jesus: same anchor drawing, the proxy sits on the wire to the model"
---

# So I put a proxy in the middle

<div class="demo-badge"><span class="i-ph-presentation-chart-bold"></span>Demo</div>

<div class="mt-0">
<HarnessSchema :hl="['harness']" harness-label="Claude Code" entry='Terminal: "hi"' :agent-frame="false" orchestration="Its loop" memory="Its memory" tools="Its tools" llm="Claude · Anthropic API" proxy="Proxy :8080" />
</div>

<div v-click="1" class="mt-1 cmd">

```bash
UPSTREAM=https://api.anthropic.com proxy/start.sh   # terminal 1: proxy
ANTHROPIC_BASE_URL=http://127.0.0.1:8080 claude     # terminal 2: Claude Code
```

</div>

<style>
.cmd .slidev-code { font-size: 0.9rem !important; line-height: 1.45 !important; padding: 0.5rem 1rem !important; }
</style>

<!--
To see why, I pointed Claude Code back at Anthropic, with a proxy in between that records every call. Same picture as before, the model is Claude again. The proxy sits on the wire between the harness and the model, the one place where the whole context passes by. Click 1: the two commands. Reverse mode means the agent thinks the proxy IS the API, so no certificate install on anyone's laptop. Open the call viewer on http://127.0.0.1:8082 (keep "follow newest" ticked) and type "hi!": the call appears while the model is still thinking.

For the Claude Code demo, start the proxy with UPSTREAM=https://api.anthropic.com (see docs/talk-runbook.md). Don't open request headers in mitmweb (:8081): it shows your login token. In the labs the same proxy sits in front of OpenRouter.

Demo (replaces the old setup lab): show the setup once on the big screen: Codespace or clone, cp .env.example .env with the key from the card, proxy/start.sh, then J5 and "hi" in the viewer. Everyone does it themselves in C01.
-->

---
tag: The story
source: 'Reverse mode: no certificates · proxy/README.md · docs/talk-runbook.md'
outline: 54
review: keep
reviewNote: "Live demo"
---

# So I put a proxy in the middle

<div class="demo-badge"><span class="i-ph-presentation-chart-bold"></span>Demo</div>

<div class="flow mt-4">
<div class="sn navy"><span class="i-ph-terminal-window-bold"></span><b>Terminal</b><span class="sub">you type</span></div>
<div v-click="1" class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-robot-bold"></span><b>Harness</b><span class="sub">Claude Code, runs the tools</span></div></div>
<div v-click="2" class="step"><div class="arr">→</div><div class="sn navy"><span class="i-ph-eye-bold"></span><b>Proxy :8080</b><span class="sub">live call viewer :8082</span></div></div>
<div v-click="3" class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-cloud-bold"></span><b>Model</b><span class="sub">Anthropic API</span></div></div>
</div>

<div v-click="4" class="mt-8 cmd">

```bash
UPSTREAM=https://api.anthropic.com proxy/start.sh   # terminal 1: proxy
ANTHROPIC_BASE_URL=http://127.0.0.1:8080 claude     # terminal 2: Claude Code
```

</div>

<style>
.cmd .slidev-code { font-size: 1rem !important; line-height: 1.55 !important; }
</style>

<!--
To see why, I pointed Claude Code back at Anthropic, with a proxy in between that records every call. Build the picture one box per click: you type in a terminal, the harness turns it into an HTTP call, the proxy shows every call, the model answers. Reverse mode means the agent thinks the proxy IS the API, so no certificate install on anyone's laptop. Open the call viewer on http://127.0.0.1:8082 (keep "follow newest" ticked) and type "hi!": the call appears while the model is still thinking.

For the Claude Code demo, start the proxy with UPSTREAM=https://api.anthropic.com (see docs/talk-runbook.md). Don't open request headers in mitmweb (:8081): it shows your login token. In the labs the same proxy sits in front of OpenRouter.

Demo (replaces the old setup lab): show the setup once on the big screen: Codespace or clone, cp .env.example .env with the key from the card, proxy/start.sh, then J5 and "hi" in the viewer. Everyone does it themselves in exercise 1.
-->

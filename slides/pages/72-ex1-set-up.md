---
tag: Your turn
source: 'lab/C01-setup-check/README.md'
outline: 79
---

# C01 · Set up

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/C01-setup-check</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You get J5 running and send it "hi" through the proxy.</p>
<ol class="lab-steps">
<li>Open the Codespace and add your key</li>
<li>Start the proxy, then J5</li>
<li>Type "hi" and find it in the call viewer</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>Your "hi" shows in the viewer, with its token count.</div>
</div>
<HarnessSchema :hl="['proxy']" :hide="['tools']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" llm="Any model" entry='Terminal: "hi"' proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Ten minutes, easy. The picture shows where this exercise looks: the proxy between J5 and the model. Nobody moves on until everyone sees their own "hi" in the viewer. Walk around: the usual problems are a missing /api in the base URL, a key pasted with a trailing space, or the proxy not running.

Commands: cp .env.example .env (key in ANTHROPIC_API_KEY; in a Codespace .env is already there and the LLM_API_KEY secret wins) · terminal 1: proxy/start.sh · terminal 2: uv run --project agent python agent/mini/j5_00_vanilla.py · viewer: http://127.0.0.1:8082 (Codespaces: Ports tab). Last step: read usage, the numbers C02 starts from.
-->

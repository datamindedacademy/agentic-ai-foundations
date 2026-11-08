---
tag: Timeline
outline: 36
timeline: agents
---

# Choose the right setup


<div class="route mt-2">
<div class="colh"><span style="grid-column: 2">Buy vs build</span><span style="grid-column: 3">Cost model</span><span style="grid-column: 4">Model type</span><span style="grid-column: 5">Who sees your data</span></div>
<div v-click class="pr dir"><div class="box"><div class="bt">Vendor subscription</div><div><span class="chip"><img src="/img/logos/claude.svg" alt="Claude logo">Claude</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Codex</span></div></div><div class="cost bb2">Buy</div><div class="cost">Subscription per user</div><div class="cost">Commercial</div><div class="cost">Vendor</div></div>
<div v-after class="appcol" style="grid-column: 1; grid-row: 2; margin-bottom: 0.4rem"><div class="app sm">Harness<span class="as"><img src="/img/logos/claude.svg" alt="Claude logo"><img src="/img/logos/openai.svg" alt="OpenAI logo" class="inv"></span></div></div>
<div class="appcol" style="grid-column: 1; grid-row: 3"><div v-click class="app"><div class="i-ph-app-window-bold text-2xl"></div>Harness</div></div>
<div class="midcol" style="grid-column: 2; grid-row: 3"><div v-click class="midin"><div class="aline"></div><div class="spine"></div><div class="router">Router (optional)<div class="rs">LiteLLM</div></div></div></div>
<div class="rows" style="grid-column: 3; grid-row: 3">
<div v-click class="pr"><div class="box"><div class="bt">Vendor API</div><div><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Gemini logo">Gemini</span></div></div><div class="cost bb2">Buy</div><div class="cost">Pay per token</div><div class="cost">Commercial</div><div class="cost">Vendor</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Cloud platform</div><div><span class="chip"><img src="/img/logos/bedrock.svg" alt="AWS Bedrock logo">AWS Bedrock</span><span class="chip"><img src="/img/logos/azureai.svg" alt="Azure AI Foundry logo">Azure AI Foundry</span><span class="chip"><img src="/img/logos/vertexai.svg" alt="Google Vertex AI logo">Google Vertex AI</span></div></div><div class="cost bb2">Buy</div><div class="cost">Pay per token</div><div class="cost">Commercial and open weight</div><div class="cost">You, in your cloud</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Custom platform</div><div><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake logo">Snowflake</span><span class="chip"><img src="/img/logos/openrouter.svg" alt="OpenRouter logo">OpenRouter</span></div></div><div class="cost bb2">Buy + build</div><div class="cost">Pay per token</div><div class="cost">Commercial and open weight</div><div class="cost">You, in your platform</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Open-weight hosting</div><div><span class="chip"><img src="/img/logos/groq.svg" alt="Groq logo">Groq</span><span class="chip"><img src="/img/logos/together.svg" alt="Together AI logo">Together AI</span><span class="chip"><img src="/img/logos/scaleway.svg" alt="Scaleway logo">Scaleway</span></div></div><div class="cost bb2">Buy + build</div><div class="cost">Pay per token</div><div class="cost">Open weight</div><div class="cost">The host</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Self-hosted</div><div><span class="chip"><img src="/img/logos/vllm.svg" alt="vLLM logo">vLLM</span><span class="chip"><img src="/img/logos/ollama.svg" alt="Ollama logo">Ollama</span></div></div><div class="cost bb2">Build</div><div class="cost">Own hardware</div><div class="cost">Open weight</div><div class="cost">Only you</div></div>
</div>
</div>

<div v-click class="warn"><div class="i-ph-warning-bold text-xl shrink-0"></div><div>The real cost is higher: the vendors run at a loss. Build a business case that survives price rises.</div></div>

<style>
.route { display: grid; grid-template-columns: 4.6rem 6.6rem 1fr; align-items: stretch; font-size: 0.7rem; }
.appcol { display: flex; align-items: center; }
.app { width: 100%; padding: 0.7rem 0.4rem; text-align: center; font-weight: 700; background: var(--dm-navy); color: #fff; border-radius: 12px; display: flex; flex-direction: column; align-items: center; gap: 0.2rem; }
.app.sm { padding: 0.3rem 0.4rem; height: 2.7rem; justify-content: center; gap: 0; }
.app .as { display: flex; align-items: center; gap: 0.4rem; }
.app .as img { height: 0.9rem; width: 0.9rem; flex: none; }
.app .as img.inv { filter: invert(1); }
.app .as { font-weight: 400; font-size: 0.58rem; opacity: 0.8; }
.midcol { position: relative; }
.midin { position: absolute; inset: 0; }
.aline { position: absolute; left: 0; right: 1.2rem; top: 50%; border-top: 2px solid var(--dm-purple); }
.router { position: absolute; left: 0.5rem; right: 2.2rem; top: 50%; transform: translateY(-50%); padding: 0.35rem 0.3rem; text-align: center; font-weight: 700; background: #fff; border: 2px dashed var(--dm-purple); border-radius: 10px; color: var(--dm-navy); font-size: 0.58rem; }
.router .rs { font-weight: 400; font-size: 0.52rem; color: var(--dm-muted); }
.pr.dir { grid-column: 3; grid-row: 2; margin-bottom: 0.4rem; }
.pr.dir::before { left: -6.6rem; width: 6.6rem; }
.rows { display: flex; flex-direction: column; gap: 0.4rem; }
.pr, .colh { display: grid; grid-template-columns: minmax(0, 1fr) 3.8rem 4.6rem 5rem 6.6rem; gap: 0.5rem; }
.colh { margin-right: 1rem; white-space: nowrap; grid-column: 3; grid-row: 1; font-size: 0.52rem; font-weight: 700; color: var(--dm-purple); text-transform: uppercase; letter-spacing: 0.02em; margin-bottom: 0.2rem; }
.colh span { justify-self: start; text-align: left; }
.pr { position: relative; height: 2.7rem; align-items: center; }
.pr::before { content: ''; position: absolute; left: -1.2rem; width: 1.2rem; top: 50%; border-top: 2px solid var(--dm-purple); }
.spine { position: absolute; right: 1.2rem; top: 1.35rem; bottom: 1.35rem; border-left: 2px solid var(--dm-purple); }
.box { height: 100%; padding: 0.2rem 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; display: flex; flex-direction: column; justify-content: center; }
.bt { font-weight: 700; color: var(--dm-navy); font-size: 0.68rem; }
.chip { display: inline-flex; align-items: center; gap: 0.2rem; margin-right: 0.4rem; white-space: nowrap; font-size: 0.6rem; }
.chip img { height: 0.9rem; width: 0.9rem; }
.cost.bb2 { color: var(--dm-purple); font-weight: 700; }
.cost { font-size: 0.6rem; line-height: 1.25; color: var(--dm-muted); font-weight: 600; }
.bb { display: flex; flex-direction: column; align-items: center; font-weight: 700; font-size: 0.68rem; color: var(--dm-purple); }
.bb .bar { flex: 1; width: 0; border-left: 2px solid var(--dm-purple); margin: 0.2rem 0; position: relative; }
.bb .bar::after { content: ''; position: absolute; bottom: -1px; left: -6px; border: 5px solid transparent; border-top: 8px solid var(--dm-purple); border-bottom: 0; }
.warn { margin-top: 0.9rem; padding: 0.6rem 1rem; background: var(--dm-navy); color: #fff; border-radius: 12px; display: flex; align-items: center; gap: 0.7rem; font-weight: 700; font-size: 0.82rem; }
</style>

<!--
An application can reach a model in several ways, and every route comes with its own cost model. The routes line up on a build versus buy spectrum, from software as a service to infrastructure you run yourself.
Buy: a subscription with a vendor, such as Claude or Codex. The user works in the vendor's own app and reaches the vendor's models directly, with no application of your own in between (Claude Pro and ChatGPT Plus about $20 a month; GitHub Copilot and Cursor work the same way). Fixed price per seat with usage limits. It is the simplest and the most bought option, but flat-rate subscriptions are the most subsidised.
Pay per token: the API, directly from the vendor (also when your own app calls it, which is billed per token and not per user) or through a cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI) or a custom platform (Databricks, Snowflake, OpenRouter). Input tokens (everything sent, including the full history on every call) and output tokens (about five times more, reasoning tokens included) are billed per million. Cached input costs about a tenth. Cloud platforms add the existing contract, access control and EU regions.
Router in between: a gateway such as LiteLLM (a proxy a company runs itself) puts hundreds of models behind one API key, to compare models, fall back when a provider is down and centralise budgets. Because most routes accept the same OpenAI-style request, switching often means changing the URL, the key and the model name.
Open-weight hosting: providers such as Groq, Together AI and Scaleway (EU) host open models and charge per token, without own GPUs.
Build: self-hosted with vLLM on own GPU servers or Ollama on a laptop. No per-token price, but the cost of GPUs, power and people, full control, and full responsibility for scaling and updates. Reserved capacity sits in between: cloud platforms rent dedicated model capacity for a fixed fee, worth it at high, constant load.
Four dimensions line up on the right. Buy versus build: the further down, the more you run yourself. Cost model: subscription per user, pay per token or own hardware. Model type: commercial models are closed and only available through the vendor or a platform that offers them; open-weight models can be downloaded and hosted by yourself or by a host. Security: who sees your data. With a vendor subscription or API the data goes to the vendor, so check the retention and training terms. A cloud or custom platform keeps it inside your own account, region and access control. An open-weight host is a third party, with EU options. Self-hosted never leaves you.
The real cost is higher than the price. The vendors are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios), and according to SemiAnalysis Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. At the same time the price for the same capability falls 5 to 10 times a year. Build a business case that still works if prices go up.
VERIFY: which labs each cloud platform offers (AWS Bedrock, Azure AI Foundry, Google Vertex AI).
TODO: VERIFY all prices and plan details against the official pricing pages. The pricing table (seat plus credits, per outcome, reserved capacity) is in git history.
References: Axios (https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing) (March 2026), The Register (https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470) (October 2026), OpenRouter (https://openrouter.ai/)
-->

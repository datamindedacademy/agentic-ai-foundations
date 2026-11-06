---
tag: Timeline
outline: 28
timeline: models
source: '<a href="https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing">Axios</a> (March 2026), <a href="https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470">The Register</a> (October 2026), <a href="https://openrouter.ai/">OpenRouter</a>'
---

# How you reach a model decides how you pay for it

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="route mt-2">
<div class="appcol"><div v-click class="app"><div class="i-ph-app-window-bold text-2xl"></div>Application</div></div>
<div class="midcol"><div v-click class="midin"><div class="aline"></div><div class="router">Router (optional)<div class="rs">OpenRouter, LiteLLM</div></div></div></div>
<div class="rows">
<div v-click class="pr"><div class="box"><div class="bt">Vendor API</div><div><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Google</span></div></div><div class="cost">Subscription per user (chat apps, coding tools) or pay per token</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Cloud platform</div><div><span class="chip"><img src="/img/logos/bedrock.svg" alt="AWS Bedrock logo">AWS Bedrock</span><span class="chip"><img src="/img/logos/azureai.svg" alt="Azure AI Foundry logo">Azure AI Foundry</span><span class="chip"><img src="/img/logos/vertexai.svg" alt="Google Vertex AI logo">Google Vertex AI</span></div></div><div class="cost">Pay per token</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Data platform</div><div><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake logo">Snowflake</span></div></div><div class="cost">Pay per token</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Open-weight hosting</div><div><span class="chip"><img src="/img/logos/groq.svg" alt="Groq logo">Groq</span><span class="chip"><img src="/img/logos/together.svg" alt="Together AI logo">Together AI</span><span class="chip"><img src="/img/logos/scaleway.svg" alt="Scaleway logo">Scaleway</span></div></div><div class="cost">Pay per token</div></div>
<div v-click class="pr"><div class="box"><div class="bt">Self-hosted</div><div><span class="chip"><img src="/img/logos/vllm.svg" alt="vLLM logo">vLLM</span><span class="chip"><img src="/img/logos/ollama.svg" alt="Ollama logo">Ollama</span></div></div><div class="cost">Own hardware</div></div>
</div>
<div v-click class="bb"><span class="b1">Buy</span><div class="bar"></div><span class="b2">Build</span></div>
</div>

<div v-click class="warn"><div class="i-ph-warning-bold text-xl shrink-0"></div><div>The real cost is higher: the labs run at a loss. Build a business case that survives price rises.</div></div>

<style>
.tbc { position: absolute; top: -0.85rem; right: 0; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
.route { display: grid; grid-template-columns: 6rem 8.5rem 1fr 3rem; align-items: stretch; font-size: 0.7rem; }
.appcol { display: flex; align-items: center; }
.app { width: 100%; padding: 0.7rem 0.4rem; text-align: center; font-weight: 700; background: var(--dm-navy); color: #fff; border-radius: 12px; display: flex; flex-direction: column; align-items: center; gap: 0.2rem; }
.midcol { position: relative; }
.midin { position: absolute; inset: 0; }
.aline { position: absolute; left: 0; right: 0; top: 50%; border-top: 2px solid var(--dm-purple); }
.router { position: absolute; left: 0.6rem; right: 1.6rem; top: 50%; transform: translateY(-50%); padding: 0.35rem 0.3rem; text-align: center; font-weight: 700; background: #fff; border: 2px dashed var(--dm-purple); border-radius: 10px; color: var(--dm-navy); font-size: 0.68rem; }
.router .rs { font-weight: 400; font-size: 0.6rem; color: var(--dm-muted); }
.rows { display: flex; flex-direction: column; gap: 0.4rem; }
.pr { position: relative; height: 2.7rem; display: grid; grid-template-columns: 1fr 12rem; gap: 0.7rem; align-items: center; }
.pr::before { content: ''; position: absolute; left: -1.2rem; width: 1.2rem; top: 50%; border-top: 2px solid var(--dm-purple); }
.pr:not(:first-child)::after { content: ''; position: absolute; left: -1.2rem; top: -1.75rem; height: 3.1rem; border-left: 2px solid var(--dm-purple); }
.box { height: 100%; padding: 0.2rem 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; display: flex; flex-direction: column; justify-content: center; }
.bt { font-weight: 700; color: var(--dm-navy); font-size: 0.68rem; }
.chip { display: inline-flex; align-items: center; gap: 0.25rem; margin-right: 0.7rem; white-space: nowrap; font-size: 0.64rem; }
.chip img { height: 0.9rem; width: 0.9rem; }
.cost { font-size: 0.64rem; color: var(--dm-muted); font-weight: 600; }
.bb { display: flex; flex-direction: column; align-items: center; font-weight: 700; font-size: 0.68rem; color: var(--dm-purple); }
.bb .bar { flex: 1; width: 0; border-left: 2px solid var(--dm-purple); margin: 0.2rem 0; position: relative; }
.bb .bar::after { content: ''; position: absolute; bottom: -1px; left: -6px; border: 5px solid transparent; border-top: 8px solid var(--dm-purple); border-bottom: 0; }
.warn { margin-top: 0.9rem; padding: 0.6rem 1rem; background: var(--dm-navy); color: #fff; border-radius: 12px; display: flex; align-items: center; gap: 0.7rem; font-weight: 700; font-size: 0.82rem; }
</style>

<!--
An application can reach a model in several ways, and every route comes with its own cost model. The routes line up on a build versus buy spectrum, from software as a service to infrastructure you run yourself.
Buy: subscription per user. The chat apps and coding tools (Claude Pro and ChatGPT Plus about $20 a month, GitHub Copilot, Cursor). Fixed price per seat with usage limits. Simple, but flat-rate subscriptions are the most subsidised.
Pay per token: the API, directly from the vendor or through a cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI) or a data platform (Databricks, Snowflake). Input tokens (everything sent, including the full history on every call) and output tokens (about five times more, reasoning tokens included) are billed per million. Cached input costs about a tenth. Cloud platforms add the existing contract, access control and EU regions.
Router in between: a gateway such as OpenRouter (hosted) or LiteLLM (a proxy a company runs itself) puts hundreds of models behind one API key, to compare models, fall back when a provider is down and centralise budgets. Because most routes accept the same OpenAI-style request, switching often means changing the URL, the key and the model name.
Open-weight hosting: providers such as Groq, Together AI and Scaleway (EU) host open models and charge per token, without own GPUs.
Build: self-hosted with vLLM on own GPU servers or Ollama on a laptop. No per-token price, but the cost of GPUs, power and people, full control, and full responsibility for scaling and updates. Reserved capacity sits in between: cloud platforms rent dedicated model capacity for a fixed fee, worth it at high, constant load.
The real cost is higher than the price. The labs are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios), and according to SemiAnalysis Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. At the same time the price for the same capability falls 5 to 10 times a year. Build a business case that still works if prices go up.
VERIFY: which labs each cloud platform offers (AWS Bedrock, Azure AI Foundry, Google Vertex AI).
TODO: VERIFY all prices and plan details against the official pricing pages. The pricing table (seat plus credits, per outcome, reserved capacity) is in git history.
-->

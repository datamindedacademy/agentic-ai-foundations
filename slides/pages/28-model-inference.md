---
tag: The LLM
outline: 28
---


# Model inference

<table class="models mt-1">
<thead><tr><th>Route</th><th>Examples</th><th>Models</th><th>Why choose it</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-buildings-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Directly from vendor</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google Gemini logo">Google Gemini</span></td><td>The vendor's own models</td><td>Newest models and features first, simplest setup</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-cloud-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Cloud platforms</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/bedrock.svg" alt="AWS Bedrock logo">AWS Bedrock</span><span class="chip"><img src="/img/logos/azureai.svg" alt="Azure AI Foundry logo">Azure AI Foundry</span><span class="chip"><img src="/img/logos/vertexai.svg" alt="Google Vertex AI logo">Google Vertex AI</span></td><td>Several vendors, plus open-weight models</td><td>Existing cloud contract, billing and access control, EU regions, private networking</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-database-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Data platforms</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake Cortex logo">Snowflake Cortex</span></td><td>Several vendors, next to the data</td><td>Governance of the data platform, data does not move</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-shuffle-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Routers</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/openrouter.svg" alt="OpenRouter logo">OpenRouter</span><span class="chip">LiteLLM (self-hosted proxy)</span></td><td>Hundreds of models, one API</td><td>Switch, compare and fall back between models with one key</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lightning-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Open-weight hosting</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/groq.svg" alt="Groq logo">Groq</span><span class="chip"><img src="/img/logos/together.svg" alt="Together AI logo">Together AI</span><span class="chip"><img src="/img/logos/scaleway.svg" alt="Scaleway (EU) logo">Scaleway (EU)</span></td><td>Open-weight models</td><td>Pay per token without own GPUs, often very fast</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-hard-drives-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Self-hosted</span></div></td><td style="min-width: 15rem"><span class="chip"><img src="/img/logos/vllm.svg" alt="vLLM logo">vLLM</span><span class="chip"><img src="/img/logos/ollama.svg" alt="Ollama logo">Ollama</span></td><td>Open-weight models</td><td>Full control, no data leaves the company</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.66rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.12rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models td.co { border-bottom: 2px solid var(--dm-card-border); background: var(--dm-card); }
.models tr.last td { border-bottom: 2px solid var(--dm-card-border); }
.models .tier { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.models .t1 { background: var(--dm-navy); color: #fff; }
.models .t2 { background: var(--dm-purple); color: #fff; }
.models .t3 { background: var(--dm-lavender); color: var(--dm-navy); }
.models .t4 { background: var(--dm-card); color: var(--dm-navy); border: 1px solid var(--dm-card-border); }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
.models .chip { display: inline-flex; align-items: center; gap: 0.25rem; margin: 0.08rem 0.5rem 0.08rem 0; white-space: nowrap; }
.models .chip img { height: 0.95rem; width: 0.95rem; }
</style>

<!--
A model can be reached in several ways. Directly from vendor is the simplest and gets new models and features first.
Most companies already have a cloud contract. AWS Bedrock, Azure AI Foundry and Google Vertex AI resell models from several vendors: Claude is available on all three, GPT on Azure, Gemini on Google. The advantage is the existing billing, access control (IAM), private networking and the choice of an EU region. New models and features sometimes arrive there a little later, and prices can differ slightly.
Data platforms such as Databricks and Snowflake also host models next to the data, under the governance that is already in place.
Routers put hundreds of models behind one API key. OpenRouter is a hosted service; LiteLLM is an open-source proxy a company runs itself to centralise keys, budgets and logging. Useful to compare models and fall back when a provider is down.
Open-weight models do not need own GPUs: inference providers such as Groq and Together AI host them and charge per token. Scaleway does the same on European infrastructure, and so do Fireworks, Hugging Face and OVHcloud.
Or run them yourself: vLLM on own GPU servers, Ollama on a laptop. Full control, but also full responsibility for scaling and updates.
Because most of these routes accept the same OpenAI-style request (slide 22), switching between them often means changing only the URL, the key and the model name.
VERIFY: which vendors each cloud platform offers, and the EU inference providers.
-->

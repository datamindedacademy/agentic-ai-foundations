---
tag: Timeline
outline: 37
timeline: agents
---

# Pick and choose your setup

<div class="acc mt-3">
<div class="sn"><span class="i-ph-chat-circle-text-bold"></span><span>Entrypoint</span></div>
<div class="arr"><svg viewBox="0 0 70 30" style="width: 2.8rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg></div>
<div class="grp">
<div class="grp-lbl">Harness</div>
<div class="sn xs"><span class="i-ph-wrench-bold"></span><span>Tools</span></div>
<div class="sn xs"><span class="i-ph-flow-arrow-bold"></span><span>Orchestration</span></div>
<div class="sn xs"><span class="i-ph-database-bold"></span><span>Memory</span></div>
<div v-click="1" class="hopts">
<span class="chip"><img src="/img/logos/claude.svg" alt="Claude logo">Claude Code</span>
<span class="chip"><img src="/img/logos/githubcopilot.svg" alt="GitHub Copilot logo">Copilot</span>
<span class="chip"><span class="i-ph-cube-bold" style="color: var(--dm-purple)"></span>Agno</span>
<span class="chip"><img src="/img/logos/pydanticai.svg" alt="Pydantic AI logo">Pydantic AI</span>
<span class="chip"><img src="/img/logos/n8n.svg" alt="n8n logo">n8n</span>
<span class="chip"><img src="/img/logos/openclaw.svg" alt="OpenClaw logo">OpenClaw</span>
</div>
</div>
<div class="arr"><svg viewBox="0 0 70 30" style="width: 2.8rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg></div>
<div class="models">
<div class="mid"><div v-click="2" class="fan"><div class="aline"></div><div class="spine"></div></div><div v-click="7" class="router">Router<div class="rs">optional, e.g. LiteLLM</div></div></div>
<div class="rows">
<div v-click="2" class="pr"><div class="bt">Vendor API</div><div class="chips"><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Gemini logo">Gemini</span></div></div>
<div v-click="3" class="pr"><div class="bt">Cloud platform</div><div class="chips"><span class="chip"><img src="/img/logos/bedrock.svg" alt="AWS Bedrock logo">Bedrock</span><span class="chip"><img src="/img/logos/azureai.svg" alt="Azure AI Foundry logo">Azure AI</span><span class="chip"><img src="/img/logos/vertexai.svg" alt="Google Vertex AI logo">Vertex AI</span></div></div>
<div v-click="4" class="pr"><div class="bt">Other platform</div><div class="chips"><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake logo">Snowflake</span><span class="chip"><img src="/img/logos/openrouter.svg" alt="OpenRouter logo">OpenRouter</span></div></div>
<div v-click="5" class="pr"><div class="bt">Open-weight hosting</div><div class="chips"><span class="chip"><img src="/img/logos/groq.svg" alt="Groq logo">Groq</span><span class="chip"><img src="/img/logos/together.svg" alt="Together AI logo">Together</span><span class="chip"><img src="/img/logos/scaleway.svg" alt="Scaleway logo">Scaleway</span></div></div>
<div v-click="6" class="pr"><div class="bt">Self-hosted</div><div class="chips"><span class="chip"><img src="/img/logos/vllm.svg" alt="vLLM logo">vLLM</span><span class="chip"><img src="/img/logos/ollama.svg" alt="Ollama logo">Ollama</span></div></div>
</div>
</div>
</div>

<style>
.hcol { display: flex; flex-direction: column; align-items: stretch; gap: 0.45rem; flex: none; }
.hopts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.25rem 0.5rem; padding: 0.4rem 0.2rem 0; border-top: 1px dashed var(--dm-card-border); }
.hopts .chip { font-size: 0.72rem; }
.hopts .chip [class^="i-ph"] { font-size: 0.95rem; }
.acc { display: flex; align-items: center; gap: 0.35rem; }
.sn { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.1rem; min-width: 5.4rem; height: 3.6rem; padding: 0 0.5rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); text-align: center; flex: none; }
.sn [class^="i-ph"] { font-size: 1.5rem; color: var(--dm-purple); }
.sn.xs { min-width: 7rem; height: 2.7rem; flex-direction: row; gap: 0.4rem; }
.sn.xs [class^="i-ph"] { font-size: 1.2rem; }
.arr { display: flex; flex-direction: column; align-items: center; flex: none; }
.arr .lbl { font-size: 0.75rem; color: var(--dm-muted); text-align: center; line-height: 1.15; white-space: nowrap; }
.grp { position: relative; display: flex; flex-direction: column; gap: 0.5rem; padding: 1.6rem 0.6rem 0.7rem; border: 2px dashed var(--dm-navy); border-radius: 14px; flex: none; }
.grp-lbl { position: absolute; top: 0.3rem; left: 0.7rem; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); }
.models { flex: 1; min-width: 0; display: grid; grid-template-columns: 6.6rem minmax(0, 1fr); }
.mid { position: relative; }
.fan { position: absolute; inset: 0; }
.aline { position: absolute; left: 0; right: 1rem; top: 50%; border-top: 1.5px solid var(--dm-navy); }
.spine { position: absolute; right: 1rem; top: 1.3rem; bottom: 1.3rem; border-left: 1.5px solid var(--dm-navy); }
.router { position: absolute; left: 0.1rem; right: 1.5rem; top: 50%; transform: translateY(-50%); padding: 0.35rem 0.1rem; text-align: center; font-weight: 700; background: #fff; border: 2px dashed var(--dm-purple); border-radius: 10px; color: var(--dm-navy); font-size: 0.8rem; line-height: 1.2; }
.router .rs { font-weight: 400; font-size: 0.7rem; color: var(--dm-muted); }
.rows { display: flex; flex-direction: column; gap: 0.35rem; }
.pr { position: relative; height: 2.6rem; display: flex; flex-direction: column; justify-content: center; padding: 0 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.pr::before { content: ''; position: absolute; left: -1rem; width: 1rem; top: 50%; border-top: 1.5px solid var(--dm-navy); }
.bt { font-weight: 700; color: var(--dm-navy); font-size: 0.8rem; line-height: 1.2; }
.chips { display: flex; flex-wrap: nowrap; gap: 0.5rem; }
.chip { display: inline-flex; align-items: center; gap: 0.25rem; white-space: nowrap; font-size: 0.75rem; color: var(--dm-navy); }
.chip img { height: 0.9rem; width: 0.9rem; }
</style>

<!--
The same schema as before: an entrypoint, the harness with its tools, orchestration and memory, and on the right the model. Both sides are a choice. For the harness: a ready-made one such as Claude Code or GitHub Copilot, a framework such as Agno or Pydantic AI, a workflow tool such as n8n, or an open-source agent such as OpenClaw (see the previous slide). This slide zooms in on that right side: the harness can reach a model in several ways.
Vendor API: straight from the lab that trained the model: Anthropic, OpenAI, Google Gemini. Your own app calls it and pays per token.
Cloud platform: the same models through your existing cloud contract: AWS Bedrock, Azure AI Foundry, Google Vertex AI. They add access control, EU regions and the procurement you already have.
Other platform: Databricks and Snowflake serve models next to your data; OpenRouter puts hundreds of models from many providers behind one API.
Open-weight hosting: providers such as Groq, Together AI and Scaleway (EU) host open models and charge per token, without your own GPUs.
Self-hosted: vLLM on your own GPU servers, or Ollama on a laptop. No per-token price, but the cost of GPUs, power and people, and full responsibility for scaling and updates.
Router in between: a gateway such as LiteLLM (a proxy a company runs itself) puts many models behind one API key, to compare models, fall back when a provider is down and centralise budgets. Because most routes accept the same OpenAI-style request, switching often means changing the URL, the key and the model name.
Which route you choose decides two things: how you pay and who sees your data. That is the next slide.
VERIFY: which labs each cloud platform offers (AWS Bedrock, Azure AI Foundry, Google Vertex AI).
References: OpenRouter (https://openrouter.ai/), LiteLLM (https://www.litellm.ai/)
-->

---
tag: Timeline
outline: 27
timeline: models
---

# Pick a model on capability, cost, efficiency and control

<div class="dm-compare dm-compare-sm mt-1">

| | Commercial (closed) | Open weights |
|---|---|---|
| Capability | Frontier leader | A few months behind, close enough for many tasks |
| Cost | Per million tokens; up to 40x between fast and frontier tier | No token price; GPUs, power and people |
| Efficiency | Size is the provider's problem | Size decides the hardware: from a laptop (small) to a GPU cluster (large) |
| Security and data | Data goes to the provider | Data stays inside the own infrastructure |
| Customisation | Limited fine-tuning | Full control, fine-tune freely |

</div>

<div v-click class="logos grid grid-cols-2 gap-4 mt-3">
<div class="lg"><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI</span><span class="chip"><img src="/img/logos/anthropic.svg" alt="Anthropic logo">Anthropic</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Google</span></div>
<div class="lg"><span class="chip"><img src="/img/logos/deepseek.svg" alt="DeepSeek logo">DeepSeek</span><span class="chip"><img src="/img/logos/mistral.svg" alt="Mistral logo">Mistral</span><span class="chip"><img src="/img/logos/qwen.svg" alt="Qwen logo">Qwen</span><span class="chip"><img src="/img/logos/meta.svg" alt="Llama logo">Llama</span><span class="chip"><img src="/img/logos/openai.svg" alt="gpt-oss logo">gpt-oss</span><span class="chip"><img src="/img/logos/gemma.svg" alt="Gemma logo">Gemma</span></div>
</div>

<style>
.logos .lg { padding: 0.6rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); display: flex; flex-wrap: wrap; align-items: center; }
.logos .chip { display: inline-flex; align-items: center; gap: 0.35rem; margin: 0.15rem 0.9rem 0.15rem 0; white-space: nowrap; }
.logos .chip img { height: 1.2rem; width: 1.2rem; }
</style>

<!--
After ChatGPT every lab ships models, and companies have to choose. A table of model names would be out of date in months. What stays valid are the trade-offs.
Two families. Commercial (closed) models are only available as a service through an API. Open-weight models publish the trained parameters: anyone can download them and run them on their own infrastructure. Open weights is not open source: most do not publish training data or code, and some licences add limits (Llama). MIT and Apache 2.0 allow almost everything.
Capability: commercial frontier models lead on hard reasoning and long agent runs. Open-weight models trail the frontier by a few months, close enough for many tasks.
Cost: commercial models charge per million tokens, and output costs about five times more than input. Every lab sells tiers, from fast and cheap to frontier. Between the fast and the frontier tier of one lab the price differs by up to a factor of 40, so the smallest tier that does the job is the biggest cost lever. Open weights have no token price, but cost GPUs, power and people.
Efficiency: size decides where a model runs. Compressed to 4 bits, a model needs about 0.55 GB per billion parameters. Many large open models are a mixture of experts: only a part of the parameters works on each token, which makes them fast, but all of them must fit in memory. Small language models (Gemma, Phi, small Qwen) run on a laptop.
Security and data: with a commercial API, data goes to the provider, under its contract and region. Open weights keep all data inside the own infrastructure, for example in an EU data centre.
Customisation: open weights can be fine-tuned freely. Commercial providers offer limited fine-tuning.
A common pattern: an agent uses a large model to plan and small models for the many simple steps. A test on the own use case is the only reliable comparison.
VERIFY: the factor 40 between fast and frontier tier (Claude Haiku 5.5 against Claude Opus 5.5) against the official pricing page.
-->

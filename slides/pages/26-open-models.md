---
tag: The LLM
outline: 26
---


# Open models

<table class="models mt-2">
<thead><tr><th>Model</th><th>Parameters</th><th>Memory needed<br><span class='font-normal'>4-bit, estimate</span></th><th>Runs on</th><th>Context window</th><th>Licence</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/deepseek.svg" class="h-5 w-5" alt="DeepSeek (China) logo"><span class="font-bold whitespace-nowrap">DeepSeek V4-Pro</span><span class="dm-muted text-xs whitespace-nowrap">DeepSeek (China)</span></div></td><td><span class="whitespace-nowrap">1.6T (49B active)</span></td><td><b class="whitespace-nowrap">~900 GB</b></td><td><span class="whitespace-nowrap">GPU cluster</span></td><td>1M</td><td><span class="lic"><span class="whitespace-nowrap">MIT</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/mistral.svg" class="h-5 w-5" alt="Mistral (France) logo"><span class="font-bold whitespace-nowrap">Mistral Large 3</span><span class="dm-muted text-xs whitespace-nowrap">Mistral (France)</span></div></td><td><span class="whitespace-nowrap">675B (41B active)</span></td><td><b class="whitespace-nowrap">~380 GB</b></td><td><span class="whitespace-nowrap">Multi-GPU server</span></td><td>256K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 235B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">235B (22B active)</span></td><td><b class="whitespace-nowrap">~130 GB</b></td><td><span class="whitespace-nowrap">Two large GPUs</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/openai.svg" class="h-5 w-5" alt="OpenAI logo"><span class="font-bold whitespace-nowrap">gpt-oss-120b</span><span class="dm-muted text-xs whitespace-nowrap">OpenAI</span></div></td><td><span class="whitespace-nowrap">117B (5B active)</span></td><td><b class="whitespace-nowrap">~65 GB</b></td><td><span class="whitespace-nowrap">One large GPU</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/meta.svg" class="h-5 w-5" alt="Meta logo"><span class="font-bold whitespace-nowrap">Llama 4 Scout</span><span class="dm-muted text-xs whitespace-nowrap">Meta</span></div></td><td><span class="whitespace-nowrap">109B (17B active)</span></td><td><b class="whitespace-nowrap">~60 GB</b></td><td><span class="whitespace-nowrap">One large GPU</span></td><td>10M</td><td><span class="lic"><span class="whitespace-nowrap">Llama licence, with limits</span><span class="pill ow">Open weights</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 30B-A3B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">30B (3B active)</span></td><td><b class="whitespace-nowrap">~17 GB</b></td><td><span class="whitespace-nowrap">Laptop with 32 GB</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/gemma.svg" class="h-5 w-5" alt="Google logo"><span class="font-bold whitespace-nowrap">Gemma 3</span><span class="dm-muted text-xs whitespace-nowrap">Google</span></div></td><td><span class="whitespace-nowrap">1B to 27B</span></td><td><b class="whitespace-nowrap">1 to 16 GB</b></td><td><span class="whitespace-nowrap">Laptop</span></td><td>128K</td><td><span class="lic"><span class="whitespace-nowrap">Gemma terms</span><span class="pill ow">Open weights</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/microsoft.svg" class="h-5 w-5" alt="Microsoft logo"><span class="font-bold whitespace-nowrap">Phi-4</span><span class="dm-muted text-xs whitespace-nowrap">Microsoft</span></div></td><td><span class="whitespace-nowrap">14B</span></td><td><b class="whitespace-nowrap">~9 GB</b></td><td><span class="whitespace-nowrap">Laptop</span></td><td>16K</td><td><span class="lic"><span class="whitespace-nowrap">MIT</span><span class="pill os">Open source</span></span></td></tr>
<tr><td><div class="flex items-center gap-2"><img src="/img/logos/qwen.svg" class="h-5 w-5" alt="Alibaba (China) logo"><span class="font-bold whitespace-nowrap">Qwen3 0.6B to 14B</span><span class="dm-muted text-xs whitespace-nowrap">Alibaba (China)</span></div></td><td><span class="whitespace-nowrap">0.6B to 14B</span></td><td><b class="whitespace-nowrap">0.4 to 8 GB</b></td><td><span class="whitespace-nowrap">Laptop or phone</span></td><td>32K to 128K</td><td><span class="lic"><span class="whitespace-nowrap">Apache 2.0</span><span class="pill os">Open source</span></span></td></tr>
</tbody>
</table>


<style>
.models { width: 100%; font-size: 0.68rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.3rem 0.55rem; }
.models td { padding: 0.26rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models .pill { display: inline-block; padding: 0.05rem 0.55rem; border-radius: 999px; font-size: 0.6rem; font-weight: 700; white-space: nowrap; }
.models .pill.os { background: var(--dm-purple); color: #fff; }
.models .pill.ow { background: var(--dm-navy); color: #fff; }
.models .lic { display: inline-flex; align-items: center; gap: 0.5rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
</style>

<!--
Open-weight models publish the trained parameters. Anyone can download them and run them on own infrastructure: on premise, in an EU data centre or on a laptop. No data leaves the company, and nobody can change or retire the model.
Open weights is not the same as open source. Most open-weight models do not publish their training data or training code, and some licences add limits: Llama, for example, restricts very large companies and certain uses. MIT and Apache 2.0 allow almost everything.
The Licence column says which kind of release it is. Open source means the weights come under an open-source licence such as MIT or Apache 2.0. Open weights means the weights are public, but under the vendor's own terms with limits. Even the open-source ones do not publish their training data, so strictly they are open weights too. Fully open models such as OLMo and Apertus also publish data and code, which makes them auditable, but we left them out here because they are smaller and less capable.
Memory decides where a model runs. Every parameter has to be loaded, so the estimate is simple: compressed to 4 bits (quantised), a model needs about 0.55 GB per billion parameters, plus extra memory for the context. At full precision (16 bits) that becomes 2 GB per billion parameters.
Many large open models are a mixture of experts: only a small part of the parameters (the active parameters) works on each token. That makes them fast, but all parameters still have to fit in memory. The Runs on column translates the memory into hardware: DeepSeek V4-Pro needs a cluster of GPUs, gpt-oss-120b fits on one large GPU, and Gemma, Phi and the small Qwen3 models run on a laptop with Ollama or LM Studio.
Alibaba's Qwen family is one of the most used open-weight families, with sizes from under 1B to over 200B parameters. That is why it has three rows: the 235B flagship, the 30B-A3B mixture of experts that has only 3B active parameters, and the small dense models. Chinese and US labs lead in open weights; Mistral is the European option.
Open-weight models are usually a few months behind the frontier, but close enough for many tasks.
VERIFY: every model name, parameter count, context window and licence against the model cards on Hugging Face, in particular the Qwen version (newer Qwen releases exist), and the context windows of the small Qwen3 models. The memory column is an estimate (0.55 GB per billion parameters at 4-bit), not a measured figure.
-->

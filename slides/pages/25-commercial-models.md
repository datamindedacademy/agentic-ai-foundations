---
tag: The LLM
outline: 25
source: 'Indicative list prices October 2026, n/a: no reliable price found. Prices: <a href="https://benchlm.ai/anthropic/api-pricing">BenchLM</a>, <a href="https://thebriefscript.com/ai-api-price-index/">AI API price index</a>, to verify. Logos: <a href="https://github.com/lobehub/lobe-icons">Lobe Icons</a>'
---


# Commercial models

<table class="models mt-1">
<thead><tr><th>Company</th><th>Tier</th><th>Best for</th><th>Model</th><th>Context window</th><th>Input<br><span class="font-normal">$ per 1M tokens</span></th><th>Output<br><span class="font-normal">$ per 1M tokens</span></th></tr></thead>
<tbody>
<tr><td rowspan="3" class="co"><div class="flex items-center gap-2"><img src="/img/logos/openai.svg" class="h-5 w-5" alt="OpenAI logo"><span class="font-bold whitespace-nowrap">OpenAI</span></div></td><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">GPT-6 Astra</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">GPT-6.1 Sol</td><td>~1M</td><td>$2</td><td>$10</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">GPT-6 Luna</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td rowspan="4" class="co"><div class="flex items-center gap-2"><img src="/img/logos/anthropic.svg" class="h-5 w-5" alt="Anthropic logo"><span class="font-bold whitespace-nowrap">Anthropic</span></div></td><td><span class="tier t1">Flagship</span></td><td class="bf">Hardest problems</td><td class="font-bold whitespace-nowrap">Claude Fable 5.1</td><td>1M</td><td>$10</td><td>$50</td></tr>
<tr><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">Claude Opus 5.5</td><td>1M</td><td>$4</td><td>$20</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">Claude Sonnet 5.5</td><td>1M</td><td>$2</td><td>$10</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">Claude Haiku 5.5</td><td>1M</td><td>$0.10</td><td>$0.50</td></tr>
<tr><td rowspan="3" class="co"><div class="flex items-center gap-2"><img src="/img/logos/gemini.svg" class="h-5 w-5" alt="Google logo"><span class="font-bold whitespace-nowrap">Google</span></div></td><td><span class="tier t2">Frontier</span></td><td class="bf">Complex reasoning, long agent runs</td><td class="font-bold whitespace-nowrap">Gemini 4 Argon</td><td>~1M</td><td>n/a</td><td>n/a</td></tr>
<tr><td><span class="tier t3">Balanced</span></td><td class="bf">Coding, agents, everyday work</td><td class="font-bold whitespace-nowrap">Gemini 3.8 Flash</td><td>~1M</td><td>$0.75</td><td>$3.75</td></tr>
<tr class="last"><td><span class="tier t4">Fast</span></td><td class="bf">Classification, extraction, routing</td><td class="font-bold whitespace-nowrap">Gemini 3.1 Flash-Lite</td><td>~1M</td><td>$0.25</td><td>$1.50</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.66rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.17rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models td.co { border-bottom: 2px solid var(--dm-card-border); background: var(--dm-card); }
.models tr.last td { border-bottom: 2px solid var(--dm-card-border); }
.models .tier { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.models .t1 { background: var(--dm-navy); color: #fff; }
.models .t2 { background: var(--dm-purple); color: #fff; }
.models .t3 { background: var(--dm-lavender); color: var(--dm-navy); }
.models .t4 { background: var(--dm-card); color: var(--dm-navy); border: 1px solid var(--dm-card-border); }
.models td.bf { color: var(--dm-muted); font-size: 0.6rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
.models .chip { display: inline-flex; align-items: center; gap: 0.25rem; margin: 0.08rem 0.5rem 0.08rem 0; white-space: nowrap; }
.models .chip img { height: 0.95rem; width: 0.95rem; }
</style>

<!--
Commercial (closed) models are only available as a service, through an API (slide 28 shows where). The labs do not disclose their size.
Every lab sells its models in tiers. Anthropic, for example: Fable is the flagship, Opus the frontier reasoning model, Sonnet the balanced workhorse, Haiku the fast and cheap one. OpenAI and Google follow the same pattern. The column Best for shows what each tier is good at.
Price is per million tokens, and output costs about five times more than input. Between Claude Haiku and Claude Opus the price differs by a factor of 40: the same task can cost 4 cents or 1.60 dollars.
The context window is the maximum number of tokens per call. About a million tokens is now standard for the frontier, enough for several books or a large codebase.
The frontier tier reasons best on hard problems but is slower and much more expensive. The fast tier is cheap, good for simple, high-volume tasks such as classification, extraction or routing. The balanced tier is the default for most work, including coding and agents.
A common pattern: an agent uses a large model to plan and small models for the many simple steps. Picking the smallest tier that does the job well is the biggest cost lever (slide 29).
Prices change often and usually go down for the same capability. A test on the own use case is the only reliable comparison.
VERIFY: every tier name, context window and price against the official model and pricing pages before each session. The prices and context windows come from third-party aggregators, and the context window per tier is mostly assumed from the family. Fill in the n/a prices (GPT-6 Astra, GPT-6 Luna, Gemini 4 Argon). The Haiku 5.5 price holds for prompts up to 100K tokens.
-->

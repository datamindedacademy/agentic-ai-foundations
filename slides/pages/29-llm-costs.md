---
tag: The LLM
outline: 29
source: '<a href="https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing">Axios</a>, <a href="https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470">The Register / SemiAnalysis</a>, <a href="https://benchlm.ai/github-copilot/pricing">BenchLM</a>, to verify'
---


# LLM costs

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<table class="models mt-1">
<thead><tr><th>Pricing model</th><th>How it works</th><th>Examples</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-coins-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Pay per token</span></div></td><td>Input, output, reasoning and cached tokens, billed per million</td><td>Anthropic, OpenAI and Gemini APIs, cloud platforms</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-user-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Subscription per user</span></div></td><td>Fixed monthly price, with usage limits that reset every few hours</td><td>Claude Pro and ChatGPT Plus ($20 per month), Claude Max ($100 or $200 for 5 or 20 times more usage)</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-ticket-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Seat plus credits</span></div></td><td>Monthly seat with a pool of credits, extra usage billed at API rates</td><td>GitHub Copilot ($10 Pro, $19 Business per user), Cursor ($20 Pro with a $20 credit pool)</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-check-circle-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Per outcome</span></div></td><td>Pay only when the AI completes the task</td><td>Intercom Fin and Zendesk: per conversation the AI resolves</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lock-key-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Reserved capacity</span></div></td><td>Fixed hourly or monthly fee for guaranteed throughput</td><td>AWS Bedrock provisioned throughput, Azure provisioned throughput units</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-hard-drives-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Own hardware</span></div></td><td>GPU servers bought or rented per hour</td><td>Open-weight models with vLLM or Ollama</td></tr>
</tbody>
</table>

<div class="subsidy mt-3"><div class="i-ph-warning-bold text-xl shrink-0"></div><div><b>The real cost is higher.</b> OpenAI expects to burn about $14 billion in 2026. Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. Prices can rise once the labs have to make a profit.</div></div>

<style>
.models { width: 100%; font-size: 0.64rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.26rem 0.55rem; }
.models td { padding: 0.2rem 0.55rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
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
.subsidy { display: flex; gap: 0.7rem; align-items: center; padding: 0.55rem 0.9rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; }
</style>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
There is no single price for AI. How a company pays depends on how it uses it.
Pay per token: the API. Every call is billed on what goes in and out (the usage field, slide 22). Input tokens are everything sent, including the full history on every call. Output tokens cost about five times more. Reasoning models also bill their hidden thinking tokens as output. Cached input, a repeated start of the prompt, costs about a tenth. Batch requests that can wait 24 hours get about half off.
Subscription per user: the chat apps. Claude Pro and ChatGPT Plus cost about $20 a month. Claude Max costs $100 or $200 for five or twenty times the Pro usage. The limits reset in a rolling five-hour window, with an extra weekly cap. Team and enterprise plans are priced per seat.
Seat plus credits: most coding tools. GitHub Copilot costs $10 a month (Pro) or $19 per user (Business). Since June 2026 every seat includes monthly AI credits, consumed at the models' API rates, and extra usage is billed per credit. Before that, Copilot counted premium requests at $0.04 each above the allowance. Cursor's $20 Pro plan includes a $20 credit pool; picking expensive models drains it faster.
Per outcome: some customer-service platforms charge only when the AI resolves a conversation (Intercom Fin, Zendesk). Still rare: only about 5% of AI products price this way.
Reserved capacity: for large, steady volumes, cloud platforms rent dedicated model capacity for a fixed fee (Bedrock provisioned throughput, Azure PTUs). Only worth it at a high, constant load, roughly above half of the reserved capacity.
Own hardware: open-weight models on own or rented GPUs. No per-token price, but the cost of the GPUs, power and people.
The real cost is higher than the price. The labs are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios). Subscriptions are subsidised most: according to SemiAnalysis, Claude subscriptions take up 42% of Anthropic's inference compute but bring in only 10% of its revenue, and a fully used ChatGPT Pro subscription can cost OpenAI far more in compute than its price.
At the same time, the price for the same capability keeps falling, by 5 to 10 times a year, and some API inference is already profitable. The risk is less in the API price than in flat-rate subscriptions: build a business case that still works if prices go up.
VERIFY: all prices and plan details against the official pricing pages (claude.com/pricing, github.com/features/copilot/plans, cursor.com/pricing, openai.com/chatgpt/pricing). The sources are mostly secondary. Check the ChatGPT Plus price, the Copilot AI credit allowances, and the SemiAnalysis figures in the original report. Anthropic's profitability is unclear: Axios reports both a positive margin for 2025 and losses.
-->

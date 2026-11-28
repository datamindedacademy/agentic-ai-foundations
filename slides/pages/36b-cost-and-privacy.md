---
tag: Timeline
outline: 37
timeline: agents
---

# Before you choose...

<div class="grid gap-5 mt-1" style="grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr)">
<div class="pane">
<div class="ph"><span class="i-ph-coins-bold"></span> Cost: two ways to pay</div>
<div v-click="1" class="opt">
<div class="oh"><span class="tag sub">Subscription</span><b>Fixed price per user per month</b></div>
<div class="ex2"><img src="/img/logos/claude.svg" alt="Claude logo"><span><b>Claude</b>: Pro about $20, Max $100 or $200 per month, with usage limits. Works in the vendor's own apps.</span></div>
<div class="warn"><span class="i-ph-warning-bold"></span><span><b>Not the real price.</b> Subscriptions are funded by investors.</span></div>
</div>
<div v-click="2" class="opt">
<div class="oh"><span class="tag tok">Per token</span><b>Pay for what you send and get back</b></div>
<div class="ex2"><img src="/img/logos/anthropic.svg" alt="Anthropic logo"><span><b>Claude Sonnet API</b>, per million tokens:</span></div>
<div class="tk3">
<div><b>Input</b><span class="pr">$3</span><small>everything you send</small></div>
<div><b>Output</b><span class="pr">$15</span><small>the answer</small></div>
<div><b>Reasoning</b><span class="pr">$15</span><small>hidden thinking</small></div>
</div>
</div>
</div>

<div v-click="3" class="pane">
<div class="ph"><span class="i-ph-shield-check-bold"></span> Privacy: who sees your data</div>
<div class="ladder">
<div class="lr"><span class="i-ph-buildings-bold"></span><div><b>The vendor</b><small>Subscription, vendor API. Check retention and training terms.</small></div></div>
<div class="lr"><span class="i-ph-cloud-bold"></span><div><b>A third-party host</b><small>Open-weight hosting, with EU options.</small></div></div>
<div class="lr"><span class="i-ph-lock-key-bold"></span><div><b>You, in your cloud</b><small>Cloud or data platform: your account, region and access control.</small></div></div>
<div class="lr"><span class="i-ph-house-bold"></span><div><b>Only you</b><small>Self-hosted. Nothing leaves.</small></div></div>
<div class="axis"><span>more control, more work</span></div>
</div>
</div>
</div>


<style>
.opt { display: flex; flex-direction: column; gap: 0.35rem; padding: 0.5rem 0.7rem; margin-bottom: 0.5rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.8rem; line-height: 1.35; color: var(--dm-navy); }
.opt .oh { display: flex; align-items: center; gap: 0.6rem; font-size: 0.85rem; }
.opt .tag { flex: none; width: 6.2rem; text-align: center; padding: 0.1rem 0; border-radius: 999px; font-weight: 700; font-size: 0.75rem; }
.opt .ex2 { display: flex; align-items: flex-start; gap: 0.5rem; }
.opt .ex2 img { width: 1rem; height: 1rem; margin-top: 0.15rem; flex: none; }
.opt .ex2 [class^="i-ph"] { font-size: 1.1rem; color: var(--dm-purple); flex: none; margin-top: 0.05rem; }
.opt .tk3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.4rem; }
.opt .tk3 > div { display: flex; flex-direction: column; align-items: center; padding: 0.25rem 0.3rem; border-radius: 8px; background: #f4f3ff; text-align: center; line-height: 1.2; }
.opt .tk3 .pr { font-weight: 700; color: var(--dm-purple); font-size: 0.95rem; }
.opt .tk3 small { font-size: 0.7rem; color: var(--dm-muted); }
.opt .warn { display: flex; align-items: flex-start; gap: 0.5rem; padding: 0.3rem 0.5rem; border-radius: 8px; background: #fdecea; color: #8a1c12; }
.opt .warn [class^="i-ph"] { font-size: 1.1rem; color: #b42318; flex: none; margin-top: 0.05rem; }
.pane { padding: 0.6rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; }
.ph { display: flex; align-items: center; gap: 0.4rem; font-weight: 700; font-size: 0.95rem; color: var(--dm-navy); margin-bottom: 0.45rem; }
.ph [class^="i-ph"] { font-size: 1.3rem; color: var(--dm-purple); }
.cm { display: flex; flex-direction: column; gap: 0.35rem; }
.cmi { display: flex; gap: 0.6rem; align-items: flex-start; font-size: 0.8rem; line-height: 1.35; color: var(--dm-navy); }
.cmi .tag { flex: none; width: 6.2rem; text-align: center; padding: 0.1rem 0; border-radius: 999px; font-weight: 700; font-size: 0.75rem; }
.tag.sub { background: var(--dm-purple); color: #fff; }
.tag.tok { background: var(--dm-purple); color: #fff; }
.ex { font-size: 0.75rem; color: var(--dm-muted); line-height: 1.35; }
.ladder { position: relative; display: flex; flex-direction: column; gap: 0.4rem; padding-right: 2rem; }
.lr { display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.7rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.85rem; color: var(--dm-navy); }
.lr [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); flex: none; }
.lr small { display: block; font-size: 0.75rem; color: var(--dm-muted); line-height: 1.3; }
.axis { position: absolute; right: 0; top: 0; bottom: 0; width: 1.4rem; display: flex; align-items: center; justify-content: center; border-left: 2px solid var(--dm-purple); }
.axis::after { content: ''; position: absolute; bottom: -2px; left: -7px; border: 6px solid transparent; border-top: 9px solid var(--dm-purple); border-bottom: 0; }
.axis span { writing-mode: vertical-rl; font-size: 0.75rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
</style>

<!--
The route you pick on the previous slide decides two things: how you pay, and who sees your data.
Two cost models. A subscription is a fixed price per user per month, with usage limits: Claude Pro and ChatGPT Plus cost about $20, heavier plans up to about $200. You work in the vendor's app. Pay per token is how every API works, also when your own harness calls the vendor: you pay for the tokens you send (input) and the tokens you get back (output), priced per million. Output costs about five times more than input, reasoning tokens included. Cached input costs about a tenth. And remember the chatbot slide: every call resends the whole conversation, so long sessions and agents that loop many times get expensive fast.
Claude as the example. The subscription: Pro costs about $20 a month, Max $100 or $200 a month for more usage, all with usage limits, in the Claude apps and Claude Code. The API: Claude Sonnet costs $3 per million input tokens (everything you send: system prompt, history, tool results) and $15 per million output tokens (the answer). Reasoning tokens, the hidden thinking, are billed as output tokens, so a model that thinks long costs more even when the visible answer is short. For heavy users, like developers running a coding agent all day, the flat subscription is far cheaper than paying per token. That is not because it is efficient: the subscription is subsidised.
The example: 10,000 tokens of context and a 1,000-token answer at $3 input and $15 output per million tokens (a mid-size model): 0.03 + 0.015, about 5 cents. Small per call, but an agent makes dozens of calls per task, each with the full history.
Privacy: who sees your data. With a vendor subscription or the vendor API, the data goes to the vendor, so check the retention and training terms (business plans usually exclude training). An open-weight host is a third party, with EU options such as Scaleway. A cloud or data platform keeps it inside your own account, region and access control. Self-hosted, nothing leaves your machines. The further down, the more control and the more work.
Reserved capacity sits in between: cloud platforms rent dedicated model capacity for a fixed fee, worth it at high, constant load.
The real cost is higher than the price. The vendors are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios), and according to SemiAnalysis Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. At the same time the price for the same capability falls 5 to 10 times a year. Build a business case that still works if prices go up.
TODO: VERIFY all prices and plan details against the official pricing pages (Claude Pro, Max 5x and 20x, Sonnet API pricing).
References: Axios (https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing) (March 2026), The Register (https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470) (October 2026)
-->

---
tag: Extras
source: 'Keys work only with the workshop models (docs/openrouter.md) · switched off after the session · the card shown is an example'
outline: 88
review: keep
reviewNote: "Extra"
---

# Rules for the workshop keys

<div class="grid" style="grid-template-columns: 16rem 1fr; gap: 2rem; align-items: center">
<div class="todo-img" style="height: 10rem; transform: rotate(-4deg)"><b>TODO: image</b>Workshop key card: QR code, the three .env lines, the setup pointer, an example key and the Dataminded logo</div>
<div class="flex flex-col gap-2">
<div class="rl"><span class="n">1</span><div><b>One card, one person</b>Don't share, post or commit the key.</div></div>
<div class="rl"><span class="n">2</span><div><b>Workshop exercises only</b>No bulk scripts, no load tests.</div></div>
<div class="rl"><span class="n">3</span><div><b>Play by the providers' rules</b>OpenRouter's terms and the model makers' policies apply.</div></div>
<div class="rl"><span class="n">4</span><div><b>Someone else's servers</b>No company code, personal data or secrets.</div></div>
<div class="rl"><span class="n">5</span><div><b>About €10 a day, off after Friday</b>Lost card, leaked key, no credit? Tell us.</div></div>
</div>
</div>

<style>
.rl { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.35rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.95rem; line-height: 1.3; color: var(--dm-muted); }
.rl .n { flex: none; width: 1.5rem; height: 1.5rem; margin-top: 0.15rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.9rem; display: flex; align-items: center; justify-content: center; }
.rl b { display: block; font-size: 1.05rem; color: var(--dm-navy); }
</style>

<!--
Hand out a card to everyone. The full rules: don't share, post or commit the key (no repos, Slack or screenshots); no bulk scripts or load tests, and don't try to get around the limits; OpenRouter's terms and the model makers' usage policies apply (nothing illegal, harmful or abusive, no jailbreaks); no company code, personal data or secrets in your prompts. Rule 4 is the real lesson: a remote model means your prompt leaves your laptop. If a key leaks (e.g. pushed to GitHub): uv run openrouter_keys.py list in the private academy-openrouter-keys repo to find it, then disable it in the OpenRouter dashboard; out of credit: hand out a spare card. Guardrails already block other models and cap every key at about €10 a day.

TODO: Image missing: the workshop key card. Make an Academy version of the card and replace the placeholder. Budget per key: about €10 a day, €50 over the week (academy-openrouter-keys repo).
-->

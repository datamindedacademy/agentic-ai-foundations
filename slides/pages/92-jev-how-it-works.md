---
tag: Extras
outline: 92
review: keep
reviewNote: "Extra"
---

# Jev: questions in, probabilities out

<div class="jev mt-2">
<div class="flex flex-col gap-3">
<div class="pn"><div class="lb">state <span>· the situation, as text</span></div><div class="big">User: Is 91 a prime number?</div></div>
<div class="pn"><div class="lb">questions <span>· each with its own options</span></div>
<div class="qq"><b>route</b> · choice <span class="dm-muted">“yes or no?”</span></div><div class="opts"><span class="opt">yes_no</span><span class="opt">open</span></div>
<div class="qq mt-2"><b>answer</b> · noul <span class="dm-muted">“Is 91 prime?”</span></div><div class="opts"><span class="opt">yes</span><span class="opt">no</span><span class="dm-muted" style="font-size: 0.9rem">always</span></div>
</div>
</div>
<div class="ar"><svg viewBox="0 0 70 30" style="width: 2.6rem; height: 1.2rem"><line x1="3" y1="15" x2="65" y2="15" style="stroke:#080635;stroke-width:1.5"/><path d="M57 10 L66 15 L57 20" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg></div>
<div class="jv"><div class="nm">Jev</div><div>one call<br>all questions</div></div>
<div class="ar"><svg viewBox="0 0 70 30" style="width: 2.6rem; height: 1.2rem"><line x1="3" y1="15" x2="65" y2="15" style="stroke:#080635;stroke-width:1.5"/><path d="M57 10 L66 15 L57 20" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg></div>
<div class="flex flex-col gap-3">
<div class="pn">
<div class="lb">answers</div>
<div class="qq"><b>route</b></div>
<div class="br"><span class="k">yes_no</span><span class="b" style="width: 7rem; background: var(--dm-purple)"></span><span>1.00</span></div>
<div class="br"><span class="k">open</span><span class="b" style="width: 0.2rem"></span><span>0.00</span></div>
<div class="qq mt-2"><b>answer</b></div>
<div class="br"><span class="k">yes</span><span class="b" style="width: 0.45rem"></span><span>0.05</span></div>
</div>
<div class="dm-muted" style="font-size: 1rem; line-height: 1.3">No text comes back: a number per option, ready for an <b class="dm-accent">if</b>.</div>
</div>
</div>

<style>
.jev { display: grid; grid-template-columns: 1fr auto 7rem auto 1fr; gap: 0.3rem; align-items: center; }
.jev .pn { padding: 0.7rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1rem; }
.jev .lb { font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--dm-purple); margin-bottom: 0.4rem; }
.jev .lb span { text-transform: none; letter-spacing: 0; font-weight: 400; color: var(--dm-muted); }
.jev .big { font-size: 1.15rem; font-weight: 700; }
.jev .opts { display: flex; gap: 0.4rem; align-items: center; margin-top: 0.25rem; }
.jev .opt { padding: 0.05rem 0.55rem; background: #fff; border: 1.5px solid var(--dm-purple); border-radius: 8px; font-size: 0.9rem; font-family: monospace; color: var(--dm-purple); }
.jev .jv { align-self: stretch; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.3rem; background: var(--dm-navy); color: var(--dm-lavender); border-radius: 14px; text-align: center; font-size: 0.95rem; }
.jev .jv .nm { font-family: 'El Messiri', Arial, serif; font-size: 2.2rem; font-weight: 700; color: #fff; line-height: 1; }
.jev .br { display: flex; align-items: center; gap: 0.5rem; font-size: 0.95rem; margin-top: 0.25rem; }
.jev .br .k { width: 4rem; flex: none; font-family: monospace; }
.jev .br .b { height: 0.9rem; border-radius: 4px; background: var(--dm-lavender); }
</style>

<!--
Same idea as the LLM slide (19), but you choose the options. You send one state (the situation: the conversation so far, as text) and one or more typed questions. The possible answers live in the questions, not in the state: a choice question lists its options in criteria (here yes_no and open), a noul question is always yes/no. Types: choice (pick one of your options), noul (yes/no, returns the probability of yes) and score. Jev returns a probability per option, plus a confidence for choices, and no text. All questions in one call share the same state, so asking two costs barely more than one. Measured: about 370 input tokens per call (the questions carry overhead), about $0.000015. Real output for "Is 91 a prime number?": route yes_no 1.00, answer 0.05 = "no".
-->

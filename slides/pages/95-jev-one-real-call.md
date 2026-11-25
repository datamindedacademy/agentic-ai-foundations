---
tag: Extras
outline: 96
review: keep
reviewNote: "Extra"
---

# One real Jev call, as JSON

<div class="grid grid-cols-2 gap-4 jc">
<div>
<div class="lb">Request · <code>POST /api/alpha/decisions</code></div>

```json
{
  "model": "typesafe/jev-1.14",
  "state": "User: Is 91 a prime number?",
  "questions": {
    "route": { "type": "choice",
      "instructions": "Yes/no question?",
      "criteria": {
        "yes_no": "Yes: closed yes/no",
        "open": "No: needs explaining" } },
    "answer": { "type": "noul",
      "instructions": "Is 91 prime?" }
  }
}
```

</div>
<div>
<div class="lb">Response · ≈ $0.000015</div>

```json
{
  "answers": {
    "route": { "type": "choice",
      "choice": "yes_no",
      "probabilities": {
        "yes_no": 1, "open": 0 },
      "confidence": 1 },
    "answer": { "type": "noul",
      "noul": 0.05 }
  },
  "usage": { "input_tokens": 364,
             "output_tokens": 50 }
}
```

</div>
</div>

<p class="dm-muted mt-2" style="font-size: 1rem"><code>criteria</code> = the options you allow · <code>noul</code> = probability of yes: 0.05 → “no”, 95% sure</p>

<style>
.jc .slidev-code { font-size: 0.9rem !important; line-height: 1.35 !important; padding: 0.55rem 0.8rem !important; }
.jc .lb { font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--dm-purple); margin-bottom: 0.3rem; }
.jc .lb code { text-transform: none; font-size: 1em; }
</style>

<!--
state is the situation, as text. A real request, with the instructions shortened to fit the slide, and the response it got. Two questions about one state in one call. The route question is a choice: its criteria are the options Jev may pick, each with a short description that tells Jev what the option means. The answer question is a noul: Jev returns the probability that the answer is yes. A router would then check: route yes_no with confidence ≥ 0.8, and the answer at least 0.8 one way or the other (0.05 → 95% sure of no) → phrase it; otherwise → the agent loop.
-->

---
tag: Extras
outline: 42
---

# One real Jev call, as JSON

<div class="grid grid-cols-2 gap-5 jc">
<div>
<div class="lb">Request · <code>POST /api/alpha/decisions</code></div>

```json
{
  "model": "typesafe/jev-1.14",
  "state": "User: Is 91 a prime number?",
  "questions": {
    "route": {
      "type": "choice",
      "instructions": "Yes/no question?",
      "criteria": {
        "yes_no": "Yes: a closed yes/no question",
        "open": "No: needs an explanation, code…"
      }
    },
    "answer": { "type": "noul",
      "instructions": "Is 91 a prime number?" }
  }
}
```

</div>
<div>
<div class="lb">Response · ≈ $0.000015</div>

```json
{
  "answers": {
    "route": {
      "type": "choice",
      "choice": "yes_no",
      "probabilities": {
        "yes_no": 1, "open": 0
      },
      "confidence": 1
    },
    "answer": { "type": "noul", "noul": 0.05 }
  },
  "usage": { "input_tokens": 364,
             "output_tokens": 50 }
}
```

</div>
</div>

<p class="text-xs dm-muted mt-3"><code>state</code> = the situation · <code>criteria</code> = the options you allow · <code>noul</code> = probability of yes: 0.05 → “no”, 95% sure</p>

<style>
.jc .slidev-code { font-size: 0.7rem !important; line-height: 1.38 !important; }
.jc .lb { font-size: 0.62rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--dm-purple); margin-bottom: 0.3rem; }
.jc .lb code { text-transform: none; }
</style>

<!--
A real request, with the instructions shortened to fit the slide, and the response it got. Two questions about one state in one call. The route question is a choice: its criteria are the options Jev may pick, each with a short description that tells Jev what the option means. The answer question is a noul: Jev returns the probability that the answer is yes. A router would then check: route yes_no with confidence ≥ 0.8, and the answer at least 0.8 one way or the other (0.05 → 95% sure of no) → phrase it; otherwise → the agent loop.

TODO: The meetup's j5_03_jev.py router is not in harness-lab/agent/. Port it for lab 6, or leave the router as a build-it-yourself option?
-->

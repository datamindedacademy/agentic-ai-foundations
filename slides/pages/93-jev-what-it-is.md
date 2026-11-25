---
tag: Extras
source: 'Works with your workshop key · $0.04 per million input tokens · typesafe/jev-1.14 on OpenRouter'
outline: 94
review: keep
reviewNote: "Extra"
---

# A model that picks instead of writes

<div class="grid ho" style="grid-template-columns: auto 1fr; gap: 0.9rem; align-items: start">
<div>

```bash
KEY=sk-or-v1-...  # the key from your card
curl -s https://openrouter.ai/api/alpha/decisions \
  -H "Authorization: Bearer $KEY" \
  -H 'content-type: application/json' \
  -d '{"model": "typesafe/jev-1.14",
    "state": "User: What is in README.md?",
    "questions": {"tool": {"type": "choice",
      "instructions": "Which tool should the agent call next?",
      "criteria": {"bash": "Run a shell command",
        "read_file": "Read a file from disk",
        "answer": "No tool needed, answer directly"}}}}'
```

<div class="res">→ "choice": "read_file" · bash 0.01 · read_file 0.98 · answer 0.01</div>
</div>
<div class="flex flex-col gap-3">
<div class="ctx-part"><div class="hd"><span class="i-ph-chat-slash-bold ico"></span> It doesn't chat</div>Typed questions in, a probability per option out.</div>
<div class="ctx-part"><div class="hd"><span class="i-ph-plug-bold ico"></span> Its own endpoint</div>Not the Messages API: J5 can't use it as is.</div>
<div class="ctx-part"><div class="hd"><span class="i-ph-trophy-bold ico"></span> Challenge</div>Jev picks the tool, a bigger model writes.</div>
</div>
</div>

<style>
.ho .slidev-code { font-size: 0.9rem !important; line-height: 1.38 !important; padding: 0.6rem 0.8rem !important; }
.res { margin-top: 0.6rem; padding: 0.45rem 0.8rem; background: var(--dm-navy); color: #fff; border-radius: 8px; font-family: monospace; font-size: 0.9rem; }
.ctx-part { padding: 0.6rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1rem; line-height: 1.3; color: var(--dm-muted); }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.2rem; font-size: 1.1rem; color: var(--dm-navy); }
.ctx-part .ico { color: var(--dm-purple); font-size: 1.3rem; }
</style>

<!--
Jev answers typed questions (yes/no, pick one, a score) with a probability per option. The challenge: let Jev pick the tool, and a bigger model write the answer. Jev is TypeSafe's "System One" model: a structured decision model, not a text model. Sending it to /v1/messages gives a clear error pointing to /api/alpha/decisions. The example was tested on a workshop key: read_file at 98%, about $0.000014. Other question types: "noul" (yes/no), "score" (pick on a scale). For the labs: a two-model harness where Jev routes (which tool? done yet?) and qwen or Haiku writes the text. It's one of the extra exercises (Jev router), not part of the core five.

VERIFY: The meetup pointed to "docs/remote-model.md → Optional: typesafe/jev-1.14"; docs/openrouter.md in this repo has no Jev section yet.
-->

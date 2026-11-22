---
tag: Build our own
outline: 66
review: new
reviewNote: "Reworked: drawn on Stefan's picture, y/n gate on the tool call"
---

# Step 3 adds: ask before you run

<div style="margin-top: 0.4rem"><HarnessSchema size="lg" :hl="['gate']" gate :agent-frame="false" entry="Your terminal" orchestration="A while loop" memory="A list you resend" tools="bash" llm="Any model" /></div>

<p class="dm-muted text-center" style="margin-top: 0.6rem; font-size: 1.2rem">The model only asks. Your code decides, and a "no" goes back as the tool result.</p>

<!--
One gate added on the way to the tools: a person says y or n. A no doesn't stop the loop: "Denied by user" goes back as the tool result, and the model reads it and tries something else. This is the harness deciding what's allowed, as on Stefan's slide. Still J5 v1. Next slide: the code, and why a blocklist isn't enough.
-->

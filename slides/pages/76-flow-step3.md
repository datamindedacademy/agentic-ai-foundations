---
tag: Build our own
outline: 76
---

# Step 3 adds: ask before you run

<div style="max-width: 57rem; margin: 0 auto"><AgentFlow :step="3" /></div>

<p class="dm-muted" style="margin-top: 0.4rem; font-size: 1.05rem">The model only asks. Your code decides, and a "no" goes back as the tool result.</p>

<!--
One box added between "asks for a tool" and "run the tool": a person says y or n. A no doesn't stop the loop: "Denied by user" goes back as the tool result, and the model reads it and tries something else. Still J5 v1. Next slide: the code, and why a blocklist isn't enough.
-->

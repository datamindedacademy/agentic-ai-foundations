---
tag: Build our own
outline: 78
---

# Step 4 adds: a table of tools

<div style="max-width: 57rem; margin: 0 auto"><AgentFlow :step="4" /></div>

<p class="dm-muted" style="margin-top: 0.4rem; font-size: 1.05rem">Same loop. "Run the tool" becomes a lookup: tool name in, Python function out.</p>

<!--
The shape doesn't change any more: this is the full flow from the overview. Only the "run" box grows up. Instead of one hard-coded bash call, J5 looks the tool name up in TOOL_HANDLERS and calls that function with the model's input. Adding a tool is now a function plus a line in two tables: exactly what exercise 3 asks. J5 v2.
-->

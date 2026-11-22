---
tag: Build our own
outline: 68
review: new
reviewNote: "Reworked: drawn on Stefan's picture, Tools becomes the tool table"
---

# Step 4 adds: a table of tools

<div style="margin-top: 0.4rem"><HarnessSchema size="lg" :hl="['tools']" gate :agent-frame="false" entry="Your terminal" orchestration="A while loop" memory="A list you resend" tools="A tool table" llm="Any model" /></div>

<p class="dm-muted text-center" style="margin-top: 0.6rem; font-size: 1.2rem">Same loop. The tools box becomes a lookup: name in, function out.</p>

<!--
The shape doesn't change any more: this is the full harness from the start. Only the tools box grows up. Instead of one hard-coded bash call, J5 looks the tool name up in TOOL_HANDLERS and calls that function with the model's input: bash, read_file, write_file, edit_file. Adding a tool is now a function plus a line in two tables: exactly what exercise 3 asks. J5 v2.
-->

---
tag: What's in a "hi"
source: 'proxy/captures/01_session_title.json · 03_tool_call.json · 02_first_turn.json'
outline: 12
---

# What you don't see in the UI

<div class="grid grid-cols-3 gap-5 mt-8">
<Card number="1" title="A side call to a small model">Before your answer, Claude Code asks Haiku to write a 3–7 word title for the session.</Card>
<Card number="2" title="The whole history, every time">The model is stateless. Five turns in, all 11 messages plus every tool result go out again.</Card>
<Card number="3" title="Cache markers"><code>cache_control</code> tells the API to reuse the stable prefix, so those 16k tokens aren't paid in full on every turn.</Card>
</div>

<!--
Each card maps to a capture file. 01: model claude-haiku-4-5, tiny prompt, no tools. 02: open 03_tool_call.json and scroll: you'll see "hi", "hello", "tst" and the ls tool call all resent. 03: search for cache_control.
-->

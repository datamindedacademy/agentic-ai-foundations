---
layout: statement
outline: 14
---

# ~16,000 tokens <span class="dm-accent">before "hi"</span>

A 9B model on a laptop has to read all of it before it writes a word. That was the 3 minutes.

<!--
This is the answer to the 3-minute wait. Before the model can write a single word, it has to read everything: the system prompt, every tool definition, the reminders. About 16k tokens. A frontier model on a datacenter GPU, with prompt caching, reads that in a blink. A 9B model on a laptop reads it slowly, and all of it comes before the first output token: that was the 3 minutes. In the LM Studio chat, "hi" was a dozen tokens.
-->

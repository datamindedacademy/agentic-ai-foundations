---
tag: The story
source: 'LM Studio docs: Anthropic-compatible endpoint'
outline: 49
---

# Developer mode has a server

<div class="grid mt-4" style="grid-template-columns: 1fr 17rem; gap: 2rem; align-items: center">
<div class="todo-img" style="height: 19rem"><b>TODO: image</b>Screenshot: LM Studio developer tab, server running on 127.0.0.1:1234</div>
<div class="flex flex-col gap-4">
<div class="callout" style="font-size: 1.15rem">It speaks the Anthropic API: <code>POST /v1/messages</code></div>
<p class="dm-muted" style="font-size: 1.05rem">Same endpoint Claude Code talks to.</p>
</div>
</div>

<!--
In developer mode LM Studio starts a local server on port 1234. And that server speaks the Anthropic API: the same POST /v1/messages that Claude Code uses. That gave me an idea.

TODO: Image missing: LM Studio developer-mode screenshot with the server running.

VERIFY: the LM Studio docs page name for the Anthropic-compatible endpoint.
-->

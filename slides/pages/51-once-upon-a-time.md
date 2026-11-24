---
tag: The story
source: '<a href="https://lmstudio.ai">lmstudio.ai</a> · screenshots: LM Studio 0.4, November 2026'
outline: 51
review: edit
reviewNote: "Jesus: the why up front: a small, fast model on my laptop"
---

# Once upon a time, on a train…

<div class="grid st" style="grid-template-columns: 15rem minmax(0, 1fr); gap: 1.4rem; align-items: center">
<div class="flex flex-col gap-3">
<div class="s" :class="{ on: $clicks === 0 }"><span class="i-ph-train-bold"></span><div><b>Diest → Aarschot</b>No reception. I want a small, fast model on my laptop</div></div>
<div class="s" :class="{ on: $clicks === 1 }"><span class="i-ph-chat-circle-dots-bold"></span><div><b>LM Studio + Qwen</b>A 9B model, 6 GB, chatting offline</div></div>
<div class="s" :class="{ on: $clicks >= 2 }"><span class="i-ph-plugs-connected-bold"></span><div><b>It has a server</b>Speaking the Anthropic API</div></div>
</div>
<div class="stage">
<div v-click.hide="1" class="pn"><img src="/img/story-no-connection.png" alt="Connection lost: check your internet connection" style="width: 82%" /></div>
<div v-click="1" class="pn"><div v-click.hide="2" class="pn-in"><img src="/img/story-lmstudio-models.png" alt="LM Studio model picker with Qwen3.5 9B" /></div></div>
<div v-click="2" class="pn"><div class="flex flex-col gap-3 items-center"><img src="/img/story-lmstudio-server.png" alt="LM Studio local server running at 127.0.0.1:1234" style="width: 88%" /><img src="/img/story-lmstudio-endpoints.png" alt="Supported endpoints: Anthropic-compatible POST /v1/messages" style="width: 88%" /></div></div>
</div>
</div>

<style>
.st .s { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.6rem 0.9rem; border-radius: 10px; border: 1px solid var(--dm-card-border); background: var(--dm-card); font-size: 1rem; line-height: 1.3; color: var(--dm-muted); opacity: 0.55; transition: opacity 0.2s; }
.st .s.on { opacity: 1; border-color: var(--dm-purple); }
.st .s b { display: block; font-size: 1.15rem; color: var(--dm-navy); }
.st .s [class^="i-ph"] { flex: none; font-size: 1.6rem; color: var(--dm-purple); margin-top: 0.1rem; }
.st .stage { display: grid; height: 22rem; }
.st .pn { grid-area: 1 / 1; display: flex; align-items: center; justify-content: center; }
.st .pn-in { display: flex; align-items: center; justify-content: center; }
.st img { max-width: 100%; max-height: 21rem; border-radius: 10px; box-shadow: 0 6px 24px rgba(8, 6, 53, 0.14); }
</style>

<!--
I take the train between Diest and Aarschot. Lovely ride, terrible reception: this is the screen I see most. So I wanted a model on my own laptop. Click 1: I installed LM Studio and downloaded Qwen 3.5 with 9 billion parameters, about 6 GB, and chatted with it, fully offline, answers in a second or two. Click 2: LM Studio also runs a local server, on 127.0.0.1:1234. And look at the supported endpoints: Anthropic-compatible, POST /v1/messages. That's the same endpoint Claude Code talks to. That gave me an idea.
-->

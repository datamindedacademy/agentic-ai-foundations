---
tag: From LLM to agent
outline: 26
timeline: chatgpt
---



# From LLM to chatbot

<div class="cb mt-1">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>What is a data product?</div></div></div><div class="dir">→</div><div>

```json {3-4}
{ "model": "gpt-4.1-mini",
  "messages": [
    { "role": "system", "content": "You are a helpful assistant." },
    { "role": "user", "content": "What is a data product?" } ] }
```

</div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>A dataset with a clear owner.</div></div></div><div class="dir">←</div><div>

```json {1-2}
{ "role": "assistant",
  "content": "A dataset with a clear owner and documentation.",
  "usage": { "prompt_tokens": 18 } }
```

</div></div>
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>Give an example.</div></div></div><div class="dir">→</div><div>

```json {2-5}
{ "model": "gpt-4.1-mini", "messages": [
  { "role": "system", "content": "You are a helpful assistant." },
  { "role": "user", "content": "What is a data product?" },
  { "role": "assistant", "content": "A dataset with a clear owner and documentation." },
  { "role": "user", "content": "Give an example." } ] }
```

</div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>An orders table, owned by sales.</div></div></div><div class="dir">←</div><div>

```json {1-2}
{ "role": "assistant",
  "content": "An orders table, owned by the sales team.",
  "usage": { "prompt_tokens": 47 } }
```

</div></div>
</div>

<div v-click class="app mt-6">
<div class="node"><img src="/avatars/person-6.png" alt="Sofie"><b>Sofie</b></div>
<div class="arr">⇄</div>
<div class="node appn"><span class="i-ph-app-window-bold ico"></span><div><b>The application</b><br><span class="dm-muted">keeps the history, builds the request</span></div></div>
<div class="arr">⇄</div>
<div class="node"><span class="i-ph-brain-bold ico"></span><div><b>LLM API</b><br><span class="dm-muted">stateless</span></div></div>
</div>

<style>
.app { display: flex; align-items: center; justify-content: center; gap: 0.6rem; }
.app .node { display: flex; align-items: center; gap: 0.4rem; padding: 0.35rem 0.7rem; border-radius: 10px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.7rem; line-height: 1.25; }
.app .node img { width: 1.4rem; height: 1.4rem; border-radius: 999px; }
.app .node .ico { font-size: 1.3rem; color: var(--dm-purple); }
.app .appn { background: var(--dm-navy); color: #fff; border: none; }
.app .appn .ico { color: #cacdf9; }
.app .appn .dm-muted { color: #cacdf9; }
.app .arr { font-size: 1.2rem; color: var(--dm-purple); font-weight: 700; }
.cb { display: flex; flex-direction: column; gap: 0.35rem; }
.cb .row { display: grid; grid-template-columns: 11rem 1.4rem minmax(0, 1fr); gap: 0.5rem; align-items: center; }
.cb .dir { text-align: center; color: var(--dm-muted); font-weight: 700; }
.cb .bub { display: flex; gap: 0.4rem; align-items: flex-start; font-size: 0.7rem; line-height: 1.3; padding: 0.3rem 0.5rem; border-radius: 10px; }
.cb .bub img { width: 1.2rem; height: 1.2rem; border-radius: 999px; flex-shrink: 0; }
.cb .bub .who { font-size: 0.7rem; color: var(--dm-muted); }
.cb .bub.user { background: var(--dm-purple); color: #fff; }
.cb .bub.user .who { color: #e5e6ff; }
.cb .bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); }
.cb .bub.step { background: #fff; border: 1px dashed var(--dm-card-border); }
.cb .bub .ico { font-size: 1.1rem; color: var(--dm-purple); flex-shrink: 0; }
.cb .slidev-code-wrapper, .cb .slidev-code { margin: 0 !important; }
.cb .slidev-code { font-size: 0.7rem !important; line-height: 1.3 !important; padding: 0.3rem 0.6rem !important; }
</style>

<!--
The model has no memory. Every API call stands on its own (see calling an LLM). A chatbot creates the illusion of a conversation by keeping the history itself and sending all of it with every new question.
Turn 1: Sofie asks what a data product is. The application sends one request with two messages: the system prompt with the instructions and her question. The response is one assistant message. The model can answer this from what it learned in pre-training.
Turn 2: she asks "Give an example for a webshop." On its own that question means nothing: an example of what? So the application sends the system prompt, her first question, the first answer and the new question. Only the last message is new; the rest is resent.
Watch the prompt tokens: 18 in the first call, 47 in the second. Every turn the list gets longer, so long conversations get slower and more expensive (input tokens, see the costs slide), and when the list no longer fits in the context window (the maximum amount of text the model can read in one call) the chatbot starts to forget the start of the conversation.
This works because the question only needs general knowledge. As soon as Sofie asks about her own company's data, such as last quarter's revenue, the model cannot know the answer. That needs tools, the next slides.
The token counts and the answers are illustrative.
Last click: zoom out. Sofie never talks to the model directly. Between her and the LLM API sits the application. It keeps the history, builds the request with all messages and calls the model. That is the part we are building in this session.
-->

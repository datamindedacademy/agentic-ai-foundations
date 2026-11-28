---
tag: The LLM
outline: 23
timeline: chatgpt
concepts: ['Prompt']
---



# Calling an LLM

<div class="cb api-call mt-2">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>Write a one-line slogan for a bakery.</div></div></div><div class="dir">→</div><div>

```json
// POST https://api.openai.com/v1/chat/completions
{ "model": "gpt-4.1-mini",
  "messages": [
    { "role": "user", "content": "Write a one-line slogan for a bakery." }
  ],
  "temperature": 0.9,
  "max_completion_tokens": 30,
  "stop": ["\n"],
  "n": 3,
  "stream": false }
```

</div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>Fresh from our oven to your table.</div></div></div><div class="dir">←</div><div>

```json
// Response (first of three answers)
{ "choices": [{
    "message": { "content": "Fresh from our oven to your table." },
    "finish_reason": "stop" }, ...],
  "usage": { "prompt_tokens": 15, "completion_tokens": 27 } }
```

</div></div>
</div>

<style>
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
Behind every AI application sits an HTTP call to a model API. The format OpenAI introduced with its Chat Completions API has become the de facto standard: Mistral, DeepSeek, Google Gemini, Ollama, vLLM and most cloud platforms accept the same request. Switching models often means changing only the URL and the model name.
VERIFY: list of OpenAI-compatible providers.
The model is still the same token generator: it takes the input text and predicts the next token, again and again. The parameters steer how it picks those tokens and when it stops.
Walk through the request:
- model: which model generates. Bigger models are smarter, smaller ones faster and cheaper.
- messages: the input text, the prompt.
- temperature: how much randomness goes into picking the next token. 0 almost always picks the most likely token, which suits facts and extraction. Higher values give more varied, creative text.
- max_completion_tokens: the maximum number of tokens to generate, a cap on cost and latency. For reasoning models the cap includes the thinking tokens.
- stop: text that ends the generation as soon as it appears, for example a newline.
- n: generate several answers for the same input, for example three slogans to choose from.
- stream: send the tokens as soon as they are generated, so the user sees the answer appear.
The response holds the generated text, a finish_reason (stop when the model ended by itself, length when it hit max_completion_tokens) and the usage: how many tokens went in and came out. That usage is the bill (see the costs slide).
-->

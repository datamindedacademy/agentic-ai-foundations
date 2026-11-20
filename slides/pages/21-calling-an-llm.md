---
tag: The LLM
outline: 21
timeline: chatgpt
---


# Calling an LLM

<div class="grid grid-cols-2 gap-6 mt-1 api-call">
<div>

<div v-click="1">

```json
// POST https://api.openai.com/v1/chat/completions
{
  "model": "gpt-4.1-mini",
  "messages": [
    { "role": "user",
      "content": "Write a one-line slogan for a bakery." }
  ],
  "temperature": 0.9,
  "max_completion_tokens": 30,
  "stop": ["\n"],
  "n": 3,
  "stream": false
}
```

</div>

<div v-click="2">

```json
// Response (first of three answers)
{ "choices": [{
    "message": { "content": "Fresh from our oven to your table." },
    "finish_reason": "stop" }, ...],
  "usage": { "prompt_tokens": 15, "completion_tokens": 27 } }
```

</div>

</div>
<div v-click="3" class="dm-compare dm-compare-sm">

| Parameter | What it does |
|---|---|
| **model** | Which model generates |
| **messages** | The input text, the prompt |
| **temperature** | Randomness in picking the next token: 0 for facts, higher for creative text |
| **max_completion_tokens** | Maximum number of tokens to generate |
| **stop** | Text that ends the generation |
| **n** | Several answers for the same input |
| **stream** | Send tokens as soon as they are generated |

</div>
</div>

<style>
.api-call .slidev-code { font-size: 0.6rem !important; line-height: 1.3 !important; }
.slidev-layout .api-call .dm-compare table { font-size: 0.6rem; width: 100%; }
.slidev-layout .api-call .dm-compare th, .slidev-layout .api-call .dm-compare td { padding: 0.2rem 0.5rem; line-height: 1.3; }
.slidev-layout .api-call .dm-compare td:first-child { width: 7.5rem; white-space: nowrap; }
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

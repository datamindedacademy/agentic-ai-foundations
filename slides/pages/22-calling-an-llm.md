---
tag: The LLM
outline: 22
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
  "reasoning_effort": "low",   // reasoning models only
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
{ "choices": [{ "message": { "content": "Fresh from our oven to your table." },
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
| **reasoning_effort** | How long a reasoning model thinks before it answers: none to max |
| **max_completion_tokens** | Maximum number of tokens to generate |
| **stop** | Text that ends the generation |
| **n** | Several answers for the same input |
| **stream** | Send tokens as soon as they are generated |

</div>
</div>

<style>
.api-call .slidev-code { font-size: 0.6rem !important; line-height: 1.3 !important; }
.api-call .dm-compare td:first-child { width: 9.5rem; }
</style>

<!--
Behind every AI application sits an HTTP call to a model API. The format OpenAI introduced with its Chat Completions API has become the de facto standard: Mistral, DeepSeek, Google Gemini, Ollama, vLLM and most cloud platforms accept the same request. Switching models often means changing only the URL and the model name.
VERIFY: list of OpenAI-compatible providers.
The model is still the same token generator: it takes the input text and predicts the next token, again and again. The parameters steer how it picks those tokens and when it stops.
Walk through the request:
- model: which model generates. Bigger models are smarter, smaller ones faster and cheaper.
- messages: the input text, the prompt.
- temperature: how much randomness goes into picking the next token. 0 almost always picks the most likely token, which suits facts and extraction. Higher values give more varied, creative text.
- reasoning_effort: reasoning models first generate hidden thinking tokens before the answer. This parameter sets how much: none, minimal, low, medium, high, xhigh or max. More effort gives better answers on hard problems, but is slower and more expensive, because the thinking tokens are billed as output. The response reports them as reasoning_tokens in the usage. Not every model supports every value, and models that do not reason reject the parameter. Anthropic and Google offer the same control under other names (extended thinking, thinking budget).
- max_completion_tokens: the maximum number of tokens to generate, a cap on cost and latency. For reasoning models the cap includes the thinking tokens.
- stop: text that ends the generation as soon as it appears, for example a newline.
- n: generate several answers for the same input, for example three slogans to choose from.
- stream: send the tokens as soon as they are generated, so the user sees the answer appear.
The response holds the generated text, a finish_reason (stop when the model ended by itself, length when it hit max_completion_tokens) and the usage: how many tokens went in and came out. That usage is the bill (slide 29).
VERIFY: reasoning models do not accept every parameter: temperature is often fixed. The reasoning_effort values come from the OpenAI Python SDK (types/shared/reasoning_effort.py), October 2026. Check the Anthropic and Google names.
-->

---
tag: The LLM
outline: 29
timeline: models
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-6">

| Term | Definition |
|---|---|
| **Token** | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens. |
| **Context window** | The maximum number of tokens a model can handle in one call: instructions, input and answer together. |
| **Frontier model** | One of the most capable models of the moment, such as GPT, Claude or Gemini. Closed, only available through an API. |
| **Open weights model** | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure. |
| **SLM** | Small language model: small enough to run on a laptop, phone or edge device. |

</div>

<style>
.vocab-table td:first-child { width: 13rem; white-space: nowrap; }
</style>

<!--
A recap of the terms from the last slides, before moving from the model to the systems built around it.
Token: the unit the model reads and writes. In English a token is about three quarters of a word; Dutch and code take more tokens per word. Context windows, usage and prices are all counted in tokens.
Context window: the maximum number of tokens a model can handle in one call, the instructions, the input and the generated answer together. Today that ranges from about 16K for small models to a million tokens or more for frontier models.
Frontier model: one of the most capable models of the moment, from labs like OpenAI, Anthropic and Google. The weights stay closed, so the model is only available through the provider's API or a cloud platform.
Open weights model: the trained parameters are published, so the model can be downloaded and run on own infrastructure, for example to keep data inside the EU. Examples: Llama, Mistral, DeepSeek, gpt-oss.
SLM (small language model): a model small enough to run on a laptop, phone or edge device. Examples: Gemma, Phi.
-->

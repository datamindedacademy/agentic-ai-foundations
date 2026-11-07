---
tag: The LLM
outline: 19
timeline: gpt3
---


# Training LLMs

<div v-click="1" class="flex flex-col items-center">
<img src="/img/llm-pretraining.png" class="h-44" alt="Chunk of the internet, ~10TB of text, then 6,000 GPUs for 12 days, ~$2M, then a ~140GB parameters.zip file">
<div class="text-xs dm-muted mt-1">Training task: guess the next word. Numbers for Llama 2 70B</div>
</div>

<div v-click="2" class="grid grid-cols-3 gap-5 mt-3">
<Card icon="i-ph-snowflake-bold" title="Frozen">Knowledge stops at the training cut-off.</Card>
<Card icon="i-ph-buildings-bold" title="Generic">No access to the company's own data.</Card>
<Card icon="i-ph-text-aa-bold" title="Text only">Produces text, takes no action.</Card>
</div>

<!--
Pre-training is a guessing game. Hide the next word of a text, let the model guess it, and nudge its parameters when it is wrong, like the perceptron nudged its weights. Repeat that over a chunk of the internet, trillions of times. For Llama 2 70B: about 10TB of text (millions of books), 6,000 GPUs for 12 days, about $2M and 1e24 FLOPS, resulting in a parameters file of about 140GB. That file is the model itself, not a copy of the text.
After pre-training, the model is fine-tuned with human feedback (RLHF) to become a helpful assistant: people rank its answers, and the model is rewarded for the answers they prefer.
The result is powerful but far from perfect:
- Frozen: the model only knows what was in the training data, up to a cut-off date.
- Generic: it doesn't have the company's own data.
- Text only: it produces text, it doesn't DO anything.
The rest of the session shows how agents work around these limits: RAG (look up the right passages first, paste them into the prompt, and let the model answer from them) and tools for fresh and own data, tools for actions.
-->

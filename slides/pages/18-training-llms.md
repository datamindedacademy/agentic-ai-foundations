---
tag: The LLM
outline: 18
timeline: gpt3
---


# Training LLMs

<div v-click="1" class="flex flex-col items-center">
<img src="/img/llm-pretraining.png" class="h-44" alt="Chunk of the internet, ~10TB of text, then 6,000 GPUs for 12 days, ~$2M, then a ~140GB parameters.zip file">
<div class="text-xs dm-muted mt-1">Numbers for Llama 2 70B</div>
</div>

<div v-click="2" class="grid grid-cols-3 gap-5 mt-3">
<Card icon="i-ph-snowflake-bold" title="Frozen">Knowledge stops at the training cut-off.</Card>
<Card icon="i-ph-buildings-bold" title="Generic">No access to the company's own data.</Card>
<Card icon="i-ph-text-aa-bold" title="Text only">Produces text, takes no action.</Card>
</div>

<!--
Pre-training compresses a chunk of the internet into the parameters. For Llama 2 70B: about 10TB of text, 6,000 GPUs for 12 days, about $2M and 1e24 FLOPS, resulting in a parameters file of about 140GB.
After pre-training, the model is fine-tuned with human feedback (RLHF) to become a helpful assistant.
The result is powerful but far from perfect:
- Frozen: the model only knows what was in the training data, up to a cut-off date.
- Generic: it doesn't have the company's own data.
- Text only: it produces text, it doesn't DO anything.
The rest of the session shows how agents work around these limits: RAG and tools for fresh and own data, tools for actions.
-->

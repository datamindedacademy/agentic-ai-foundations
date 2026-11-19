---
tag: Context
source: 'Chart: Du et al. (2025), via Anthropic, <a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Effective context engineering for AI agents</a>'
outline: 16
---

# More context is not better context

<div class="grid mt-2" style="grid-template-columns: 27rem 1fr; gap: 2rem; align-items: center">
<img src="/img/attention-llm.png" class="w-full" alt="Chart: model performance drops as the context length grows from 0 to 128K tokens; the optimal range is the first few thousand tokens">
<div class="flex flex-col gap-4">
<p>The longer the input, the worse the model uses it, even far below the limit.</p>
<div class="callout">So a harness should send <strong>only what's needed</strong> for the next step.</div>
</div>
</div>

<!--
Performance drops as the context grows, with an optimal range at the start. Related: "lost in the middle" (Liu et al., 2023): facts in the middle of a long prompt get used worst. Every turn resends the whole history, so a long agent session slowly makes the model worse, not just slower and more expensive. That's why compaction exists (an extra exercise).
-->

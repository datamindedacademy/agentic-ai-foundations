---
tag: The LLM
outline: 23
source: 'Miller (1956), Cowan (2001). Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval (<a href="https://arxiv.org/abs/2510.05381">arXiv:2510.05381</a>). <a href="https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_628#slide=id.g3db9eacba3a_0_628">PXL deck, slide 40</a>'
---


# An LLM's attention degrades as its context grows

<div class="grid grid-cols-2 gap-8 mt-2 items-center">
<img v-click="1" src="/img/attention-human.png" class="w-full max-h-76 object-contain" alt="Human working memory: performance drops after 3 to 4 items">
<img v-click="2" src="/img/attention-llm.png" class="w-full max-h-76 object-contain" alt="LLM context degradation: performance drops as context length grows">
</div>

<!--
LLMs can't focus on everything at once. They have limited attention, like humans have limited working memory.
Humans: performance stays high up to about 3-4 items in working memory, then drops fast (Miller, 1956; Cowan, 2001).
LLMs: performance drops by 13.9% to 85% as the context grows, even when the right information is retrieved perfectly. The optimal range sits well below the maximum context window.
Consequence: more context is not always better. This is why choosing what goes into the context, context engineering, matters.
VERIFY: Du et al. paper year. The chart says 2024, the arXiv number points to October 2025.
-->

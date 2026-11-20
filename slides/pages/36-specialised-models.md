---
tag: Timeline
outline: 36
timeline: agents
---

# Specialised models handle images, sound and decisions

<div class="grid grid-cols-4 gap-4 mt-6">
<div v-click="1" class="mc">
<div class="ic"><span class="i-ph-image-bold"></span></div>
<div class="tt">Images and video</div>
<div class="io">text to image or video</div>
<div class="exs"><span class="ex"><img src="/img/logos/openai.svg" alt="GPT Image logo">GPT Image</span><span class="ex"><img src="/img/logos/gemini.svg" alt="Veo logo">Veo</span></div>
<div class="nt">&nbsp;</div>
</div>
<div v-click="2" class="mc">
<div class="ic"><span class="i-ph-microphone-bold"></span></div>
<div class="tt">Speech</div>
<div class="io">audio to text and back</div>
<div class="exs"><span class="ex"><img src="/img/logos/openai.svg" alt="Whisper logo">Whisper</span><span class="ex"><img src="/img/logos/elevenlabs.svg" alt="ElevenLabs logo">ElevenLabs</span></div>
<div class="nt">&nbsp;</div>
</div>
<div v-click="3" class="mc">
<div class="ic"><span class="i-ph-dots-nine-bold"></span></div>
<div class="tt">Embeddings</div>
<div class="io">text to vector</div>
<div class="exs"><span class="ex"><img src="/img/logos/openai.svg" alt="text-embedding-3 logo">text-embedding-3</span><span class="ex"><img src="/img/logos/gemini.svg" alt="Gemini Embedding logo">Gemini Embedding</span></div>
<div class="nt">powers search and RAG</div>
</div>
<div v-click="4" class="mc">
<div class="ic"><span class="i-ph-lightning-bold"></span></div>
<div class="tt">System 1 decisions</div>
<div class="io">text to decision</div>
<div class="exs"><span class="ex">Jev</span></div>
<div class="nt">routing, moderation, triage</div>
</div>
</div>

<style>
.mc { display: flex; flex-direction: column; padding: 1rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 14px; min-height: 18rem; }
.mc .ic { width: 2.6rem; height: 2.6rem; border-radius: 12px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; }
.mc .tt { margin-top: 0.7rem; font-weight: 700; font-size: 0.95rem; color: var(--dm-navy); line-height: 1.2; }
.mc .io { margin-top: 0.3rem; font-size: 0.72rem; color: var(--dm-muted); }
.mc .exs { margin-top: 0.9rem; display: flex; flex-direction: column; gap: 0.4rem; }
.mc .ex { display: flex; align-items: center; gap: 0.4rem; padding: 0.25rem 0.5rem; background: #fff; border-radius: 8px; font-size: 0.72rem; font-weight: 600; color: var(--dm-navy); }
.mc .ex img { width: 1.05rem; height: 1.05rem; }
.mc .nt { margin-top: auto; padding-top: 0.7rem; font-size: 0.72rem; font-weight: 700; color: var(--dm-purple); }
</style>

<!--
Not every model generates text. From 2021 the same recipe, large models trained on huge data, is applied to other kinds of data: DALL-E (2021) for images, Whisper (2022) for speech, and later video models such as Sora and Veo. They are used the same way: an API call with an input and a few parameters.
Images and video: describe the result in text and the model creates it. Diffusion models start from noise and remove it step by step until the picture matches the description.
Speech: speech to text (Whisper, open weight, runs locally), text to speech and realtime voice models that listen and talk at the same time, without converting to text first.
Embeddings: a model that turns text into a vector that captures its meaning, the same vectors as in the LLM architecture. They generate nothing, but they power search by meaning and RAG (retrieval augmented generation: look up passages first, give them to the model) later in this session.
System 1 decisions: the newest category. Jev from TypeSafe AI (launched 15 September 2026) never writes text. It returns a typed decision, a choice, a score or a probability, for the many quick calls around an LLM: routing, moderation, triage. The name comes from Kahneman's fast, intuitive System 1. TypeSafe's claims on speed and cost are vendor figures.
Frontier LLMs increasingly do several of these in one model (multimodal). Specialised models are still often better or cheaper for one task.
VERIFY: the model names, they change every few months, and the DALL-E and Whisper years.
VERIFY: provider pages of the listed models.
Sources: https://digitalstrategy-ai.com/2026/09/18/jev-system-one-model and https://www.dsebastien.net/jev-and-system-one-models-a-semantic-if-statement-for-your-code/ (secondary sources).
-->

---
tag: The LLM
outline: 27
---


# Specialised models

<table class="models mt-2">
<thead><tr><th>Type</th><th>Input → output</th><th>Examples</th><th>Used for</th></tr></thead>
<tbody>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-image-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Image generation</span></div></td><td><span class="whitespace-nowrap">Text → image</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">GPT Image</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Nano Banana</span></td><td>Marketing visuals, mock-ups</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-video-camera-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Video generation</span></div></td><td><span class="whitespace-nowrap">Text or image → video</span></td><td><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Veo</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Sora</span></td><td>Short clips, product demos</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-microphone-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Speech to text</span></div></td><td><span class="whitespace-nowrap">Audio → text</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Whisper</span><span class="chip"><img src="/img/logos/elevenlabs.svg" alt="ElevenLabs logo">Scribe</span></td><td>Meeting notes, subtitles</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-speaker-high-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Text to speech</span></div></td><td><span class="whitespace-nowrap">Text → audio</span></td><td><span class="chip"><img src="/img/logos/elevenlabs.svg" alt="ElevenLabs logo">ElevenLabs</span><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">OpenAI TTS</span></td><td>Voice-overs, read-aloud</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-waveform-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Realtime voice</span></div></td><td><span class="whitespace-nowrap">Audio ↔ audio</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">Realtime</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Gemini Live</span></td><td>Voice assistants, call centres</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-dots-nine-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">Embeddings</span></div></td><td><span class="whitespace-nowrap">Text → vector</span></td><td><span class="chip"><img src="/img/logos/openai.svg" alt="OpenAI logo">text-embedding-3</span><span class="chip"><img src="/img/logos/gemini.svg" alt="Google logo">Gemini Embedding</span></td><td>Search by meaning, RAG</td></tr>
<tr><td><div class="flex items-center gap-2"><div class="i-ph-lightning-bold ico shrink-0"></div><span class="font-bold whitespace-nowrap">System 1 decisions</span></div></td><td><span class="whitespace-nowrap">Text → decision</span></td><td><span class="chip">Jev (TypeSafe AI)</span></td><td>Routing, moderation, triage</td></tr>
</tbody>
</table>

<style>
.models { width: 100%; font-size: 0.7rem; border-collapse: collapse; }
.models th { text-align: left; font-weight: 700; padding: 0.3rem 0.6rem; }
.models td { padding: 0.3rem 0.6rem; border-bottom: 1px solid var(--dm-card-border); vertical-align: middle; }
.models .pill { display: inline-block; padding: 0.05rem 0.55rem; border-radius: 999px; font-size: 0.62rem; font-weight: 700; white-space: nowrap; }
.models .pill.open { background: var(--dm-navy); color: #fff; }
.models .pill.full { background: var(--dm-purple); color: #fff; }
.models .chip { display: inline-flex; align-items: center; gap: 0.3rem; margin: 0.1rem 0.9rem 0.1rem 0; white-space: nowrap; }
.models .chip img { height: 1.05rem; width: 1.05rem; }
.models .ico { font-size: 1.15rem; color: var(--dm-purple); }
</style>

<!--
Not every model generates text. Specialised models work with images, video and sound, and they are used the same way: an API call with an input and a few parameters.
Image generation: describe an image in text and the model creates it. Diffusion models start from noise and remove it step by step until the image matches the description. FLUX from the German lab Black Forest Labs has open weights.
Video generation: the same idea over time. Veo and Sora create short clips with sound from a text prompt or a start image.
Speech to text and text to speech: transcribing meetings and calls, or reading text aloud in a natural voice. Whisper is open weight and runs locally.
Realtime voice models listen and talk at the same time, without first converting to text, so a conversation feels natural.
Embedding models turn text into a vector that captures its meaning, the same vectors as on slide 20. They do not generate anything, but they power search by meaning and RAG (later in this session).
System 1 decision models: the newest category. Jev from TypeSafe AI (launched 15 September 2026, founded by former OpenAI researchers) never writes text. It returns a typed decision: a choice, a score or a probability. The name comes from Kahneman's System 1, fast and intuitive thinking, as opposed to the slow System 2 thinking of reasoning models (slide 24). It is meant for the many quick calls around an LLM: routing a request, moderating content, triaging a ticket. TypeSafe claims it is up to 193 times faster and 445 times cheaper than frontier LLMs, but those figures come from the vendor's own tests.
The frontier LLMs increasingly do several of these in one model (multimodal): Gemini reads video, GPT generates images. Specialised models are still often better or cheaper for one task.
VERIFY: the model names, they change every few months. Jev's speed and cost claims are the vendor's own figures.
-->

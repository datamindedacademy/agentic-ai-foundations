---
tag: History
outline: 21
timeline: chatgpt
---


# The new kid on the block

<div class="grid grid-cols-5 gap-8 mt-3 items-start">
<div class="col-span-2">
<div v-click="1" class="launch">
<div class="flex items-center gap-3 mb-2"><img src="/img/logos/openai.svg" class="h-9" alt="OpenAI logo"><span class="text-xl font-bold" style="color: var(--dm-navy)">ChatGPT</span><span class="date">30 Nov 2022</span></div>
The same kind of model as before, fine-tuned to follow instructions, in a simple chat window. Free for everyone.
</div>
<div v-click="2" class="users">
<div class="ttl">Time to 100 million users</div>
<div class="r"><span class="nm"><img src="/img/logos/openai.svg" alt="OpenAI logo">ChatGPT</span><div class="bar"><div class="fill" style="width: 6.7%"></div></div><span class="mo">2 months</span></div>
<div class="r"><span class="nm"><img src="/img/logos/tiktok.svg" alt="TikTok logo">TikTok</span><div class="bar"><div class="fill" style="width: 30%"></div></div><span class="mo">9 months</span></div>
<div class="r"><span class="nm"><img src="/img/logos/instagram.svg" alt="Instagram logo">Instagram</span><div class="bar"><div class="fill" style="width: 100%"></div></div><span class="mo">30 months</span></div>
</div>
</div>
<img v-click="3" src="/img/ai-labs-vs-software.jpg" class="col-span-3 w-full rounded-xl shadow-lg" alt="OpenAI, Anthropic and Gemini robots wave from behind a wall while panicking software companies crowd together on the other side">
</div>

<style>
.launch { padding: 0.9rem 1.1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-left: 4px solid var(--dm-purple); border-radius: 12px; font-size: 0.82rem; line-height: 1.45; }
.launch .date { margin-left: auto; padding: 0.1rem 0.6rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.62rem; font-weight: 700; white-space: nowrap; }
.users { margin-top: 1rem; padding: 0.9rem 1.1rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 12px; box-shadow: 0 4px 14px rgba(8, 6, 53, 0.06); }
.users .ttl { font-weight: 700; color: var(--dm-navy); font-size: 0.85rem; margin-bottom: 0.7rem; }
.users .r { display: grid; grid-template-columns: 6.6rem 1fr 4.2rem; align-items: center; gap: 0.6rem; margin-bottom: 0.6rem; font-size: 0.75rem; }
.users .r:last-child { margin-bottom: 0; }
.users .nm { display: flex; align-items: center; gap: 0.4rem; font-weight: 700; color: var(--dm-navy); }
.users .nm img { width: 1.2rem; height: 1.2rem; }
.users .bar { height: 1.1rem; background: #f5f4fe; border-radius: 6px; overflow: hidden; }
.users .fill { height: 100%; border-radius: 6px; background: var(--dm-purple); min-width: 0.5rem; }
.users .mo { white-space: nowrap; color: var(--dm-muted); }
</style>

<!--
On 30 November 2022 OpenAI released ChatGPT: the same kind of model, fine-tuned to follow instructions and wrapped in a simple chat interface. Anyone could try it for free.
It reached an estimated 100 million users in two months. For comparison, TikTok took about nine months and Instagram about two and a half years.
TODO: Placeholder slide. Complete the content and turn the title into an action title.
VERIFY: user numbers and comparison (Reuters / UBS, February 2023).
The breakthrough was as much the interface as the model: a chat window made AI accessible to everyone.
-->

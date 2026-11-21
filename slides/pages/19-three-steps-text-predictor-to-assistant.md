---
tag: The LLM
outline: 19
timeline: gpt3
source: 'Ouyang et al., <a href="https://arxiv.org/abs/2203.02155">Training language models to follow instructions (InstructGPT)</a>, 2022'
---

# Three steps turn a text predictor into an assistant

<div class="steps19 mt-2">
<div v-click="1" class="st">
<div class="hd"><span class="num">1</span> Pre-training</div>
<div class="lbl">Learns from</div>
<div class="val t"><span class="i-ph-globe-bold ic"></span> A chunk of the internet: ~10TB of text, about 10 million books</div>
<div class="lbl pr">Problem</div>
<div class="val t pr"><span class="i-ph-warning-bold ic"></span> It continues text instead of answering, and copies toxic or false web text</div>
<div class="q">What is the capital of France?</div>
<div class="a base">"What is the capital of Germany? What is the capital of Spain?"</div>
</div>
<div v-click="2" class="st">
<div class="hd"><span class="num">2</span> Supervised fine-tuning</div>
<div class="lbl">Learns from</div>
<div class="val t"><span class="i-ph-pencil-line-bold ic"></span> Ideal answers, written by human contractors</div>
<div class="lbl pr">Problem</div>
<div class="val t pr"><span class="i-ph-warning-bold ic"></span> Answers are costly to write, so there are few. It only imitates them</div>
<div class="q">What is the capital of France?</div>
<div class="a">"Paris."</div>
</div>
<div v-click="3" class="st">
<div class="hd"><span class="num">3</span> RLHF</div>
<div class="lbl">Learns from</div>
<div class="val t"><span class="i-ph-thumbs-up-bold ic"></span> People ranking its answers. A reward model learns their taste</div>
<div class="lbl ok">Result</div>
<div class="val t ok"><span class="i-ph-handshake-bold ic"></span> A helpful, honest and polite assistant, trained on what people prefer</div>
<div class="q">What is the capital of France?</div>
<div class="a">"Paris, the capital of France. Want to know more about the city?"</div>
</div>
</div>

<div v-click="4" class="band19">~99% of the compute goes into step 1 (Llama 2 70B: 6,000 GPUs, 12 days, ~$2M). Steps 2 and 3 take days.</div>

<style>
.steps19 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
.steps19 .st { padding: 0.6rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.74rem; line-height: 1.3; position: relative; }
.steps19 .st:not(:last-child)::after { content: '→'; position: absolute; right: -0.95rem; top: 1.1rem; font-weight: 700; color: var(--dm-purple); }
.steps19 .hd { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 0.95rem; color: var(--dm-navy); margin-bottom: 0.5rem; }
.steps19 .num { display: inline-flex; width: 1.4rem; height: 1.4rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.78rem; }
.steps19 .lbl { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-muted); margin: 0.25rem 0 0.05rem; }
.steps19 .val { display: flex; gap: 0.4rem; align-items: flex-start; min-height: 2.4rem; color: var(--dm-navy); }
.steps19 .val.t { min-height: 2.5rem; }
.steps19 .lbl.pr, .steps19 .lbl.ok { color: #c0392b; }
.steps19 .lbl.ok { color: #1e8e5a; }
.steps19 .val.pr .ic { color: #c0392b; }
.steps19 .val.ok .ic { color: #1e8e5a; }
.steps19 .ic { font-size: 1.1rem; color: var(--dm-purple); flex: none; margin-top: 0.05rem; }
.steps19 .q { margin-top: 0.4rem; padding: 0.3rem 0.6rem; border-radius: 8px 8px 8px 2px; background: var(--dm-purple); color: #fff; font-size: 0.7rem; font-weight: 700; }
.steps19 .a { margin-top: 0.3rem; padding: 0.35rem 0.6rem; border-radius: 8px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.7rem; min-height: 2.4rem; color: var(--dm-navy); }
.steps19 .a.base { color: var(--dm-muted); font-style: italic; }
.band19 { margin: 0.5rem 4.5rem 0 0; padding: 0.4rem 1rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 0.8rem; text-align: center; }
</style>

<!--
The recipe is the one OpenAI described for InstructGPT in 2022, and the basis for ChatGPT. Each step fixes a problem of the step before.
Step 1, pre-training: hide the next word of a text, let the model guess it, and nudge its parameters when it is wrong, like the perceptron nudged its weights. The text is its own label, so nobody has to annotate anything and it scales to a chunk of the internet: for Llama 2 70B about 10TB of text. One book is roughly 1MB of plain text, so that is on the order of 10 million books, far more than anyone reads in a lifetime. It took 6,000 GPUs for 12 days, about $2M. The problem: the result is a base model that continues text. Ask it what the capital of France is and it may continue with more quiz questions. It also repeats what is on the internet, including toxic and false text.
Step 2, supervised fine-tuning (SFT): this fixes the first problem by showing the model what a good answer looks like. People write ideal answers to example prompts and the model is trained on these pairs, with the same next-word objective. Who does that? For InstructGPT, contractors selected and trained for the job wrote the examples. Today companies hire annotators and domain experts, often through data vendors. The problem: good answers are slow and expensive to write, so there are few, and the model only imitates them. It has no sense of better or worse, only of what the examples look like.
Step 3, RLHF (reinforcement learning from human feedback): this fixes the second problem. Ranking is much easier than writing: it is faster to say which of four answers is best than to write a perfect one. So the model writes several answers to a prompt and people rank them. A reward model learns their taste, and then scores far more answers than people ever could. The model is trained with reinforcement learning, the same idea as AlphaGo with the reward model as the score, to write answers people prefer. InstructGPT used about 33,000 ranked prompts for the reward model. A small model after these steps was preferred over a 100 times larger one without them.
Steps 2 and 3 are cheap compared to step 1: days on a few GPUs instead of months on thousands. This is how GPT-3 became ChatGPT.
VERIFY: 33k reward model prompts and the 100 times smaller model are from the InstructGPT paper; about 99% of the compute is from notes on Karpathy's State of GPT; the Llama 2 70B numbers are from Karpathy's intro talk; the 10 million books is our estimate at about 1MB of text per book.
References: Ouyang et al. (2022), InstructGPT (https://arxiv.org/abs/2203.02155). Intro to Large Language Models (https://www.youtube.com/watch?v=zjkBMFhNj_g), Andrej Karpathy. State of GPT (https://www.youtube.com/watch?v=bZQun8Y4L2A), Andrej Karpathy
-->

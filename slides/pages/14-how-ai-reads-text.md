---
tag: Timeline
outline: 14
timeline: boom
source: 'Tokenizer to try: <a href="https://platform.openai.com/tokenizer">OpenAI Tokenizer</a>'
---

# How AI reads text: from words to numbers

<div class="grid grid-cols-3 gap-4 mt-3 items-stretch">
<div v-click="1" class="pn">
<div class="hd"><span class="num">1</span> Tokens</div>
<div class="tk-lbl">Words</div>
<div class="toks"><div><span class="t">Dataminded</span></div><div><span class="t">teaches</span></div><div><span class="t">AI</span></div></div>
<div class="tk-arr"><svg viewBox="0 0 20 24" style="width: 0.9rem; height: 1.1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="2" x2="10" y2="19"/><path d="M4 13 L10 21 L16 13"/></g></svg><span>split into tokens</span></div>
<div class="tk-lbl">Tokens</div>
<div class="toks"><div><span class="t sp">Data</span></div><div><span class="t sp">minded</span></div><div><span class="t">teaches</span></div><div><span class="t">AI</span></div></div>
<div class="txt"><b>A token is a piece of text, not always a word.</b></div>
</div>
<div v-click="2" class="pn">
<div class="hd"><span class="num">2</span> Embeddings</div>
<div class="vecs">
<div><b>Data</b> <span>[ 0.12, −0.47, 0.30, 0.65, … ]</span></div>
<div><b>minded</b> <span>[ −0.08, 0.22, −0.51, 0.04, … ]</span></div>
<div><b>teaches</b> <span>[ 0.21, −0.64, 0.08, 0.77, … ]</span></div>
<div><b>AI</b> <span>[ −0.55, 0.31, 0.92, −0.20, … ]</span></div>
</div>
<div class="txt"><b>Each token becomes a list of numbers.</b></div>
</div>
<div v-click="3" class="pn">
<div class="hd"><span class="num">3</span> Meaning becomes position</div>
<svg viewBox="0 0 240 130" class="w-full">
  <ellipse cx="62" cy="62" rx="48" ry="36" style="fill: #e5e6ff; stroke: #543edc; stroke-dasharray: 4 3"/>
  <ellipse cx="180" cy="92" rx="46" ry="26" style="fill: #e5e6ff; stroke: #543edc; stroke-dasharray: 4 3"/>
  <g style="fill: #543edc"><circle cx="48" cy="50" r="4"/><circle cx="78" cy="62" r="4"/><circle cx="52" cy="78" r="4"/><circle cx="165" cy="86" r="4"/><circle cx="196" cy="98" r="4"/><circle cx="205" cy="22" r="4" style="fill: #080635"/></g>
  <g style="fill: #080635; font-size: 10px; font-weight: 700"><text x="48" y="43" text-anchor="middle">teaches</text><text x="70" y="78">explains</text><text x="38" y="94" text-anchor="middle">trains</text><text x="165" y="78" text-anchor="middle">AI</text><text x="190" y="126" text-anchor="middle">machine learning</text><text x="205" y="14" text-anchor="middle">banana</text></g>
</svg>
<div class="txt"><b>Similar meaning, similar numbers.</b></div>
</div>
</div>

<div v-click="4" class="how"><span class="i-ph-books-bold ic"></span><span><b>The numbers come from training</b> (word2vec, 2013): <span class="eq">king − man + woman ≈ queen</span></span></div>

<style>
.pn { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.5rem; font-size: 0.78rem; }
.pn .num { display: inline-flex; width: 1.2rem; height: 1.2rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.7rem; }
.toks { display: flex; gap: 0.25rem; margin-bottom: 0.5rem; }
.toks > div { display: flex; flex-direction: column; align-items: center; flex: 1; }
.toks .t { width: 100%; text-align: center; padding: 0.2rem 0; border-radius: 6px; background: #fff; border: 1px solid var(--dm-card-border); font-weight: 700; font-size: 0.66rem; }
.toks .sp { background: #eceafd; border-color: var(--dm-purple); color: var(--dm-purple); }
.tk-lbl { font-size: 0.55rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-muted); margin-bottom: 0.15rem; }
.tk-arr { display: flex; align-items: center; gap: 0.4rem; margin: 0.1rem 0 0.2rem 1rem; font-size: 0.58rem; color: var(--dm-muted); }
.toks .id { font-family: monospace; font-size: 0.55rem; color: var(--dm-purple); margin-top: 0.15rem; }
.toks.split { margin-top: 0.2rem; justify-content: center; align-items: center; }
.toks.split > div { flex: none; }
.toks.split .t { padding: 0.2rem 0.7rem; background: #eceafd; border-color: var(--dm-purple); color: var(--dm-purple); }
.toks .pl { font-weight: 700; color: var(--dm-muted); }
.vecs { display: flex; flex-direction: column; gap: 0.2rem; margin-bottom: 0.5rem; }
.vecs > div { padding: 0.25rem 0.4rem; border-radius: 6px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.58rem; white-space: nowrap; }
.vecs span { font-family: monospace; color: var(--dm-purple); }
.pn .txt { font-size: 0.62rem; line-height: 1.4; }
.how { display: flex; align-items: center; gap: 0.6rem; margin-top: 0.8rem; padding: 0.5rem 0.9rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; }
.how .ic { font-size: 1.5rem; flex: none; color: #cacdf9; }
.how .eq { display: inline-block; padding: 0 0.5rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; white-space: nowrap; }
</style>

<!--
A network cannot read letters, only numbers. So text goes through two steps before any model sees it.
Step 1, tokens: the text is split into tokens. A token is a piece of text, and that is not always a word. Common words such as "the" or "cat" are one token, rare or long words are split into pieces. In English a token is about three quarters of a word, so 1,000 tokens is roughly 750 words. Every token has a fixed ID in the model's vocabulary of about 200,000 tokens. Models, prices and context windows all count tokens, not words. In the example sentence "Dataminded teaches AI", the common words "teaches" and "AI" are one token each and the unusual word "Dataminded" is cut into pieces, shown as "Data" + "minded" (in purple). This split is simplified for the slide: a real tokenizer such as OpenAI's o200k cuts "Dataminded" into "Dat" + "am" + "inded". Try your own words in the OpenAI tokenizer. Try your own words in the OpenAI tokenizer.
Step 2, embeddings: each token ID is looked up in a table and replaced by a vector, a list of hundreds or thousands of numbers. Every token gets its own vector, also the pieces "Data" and "minded". The numbers on the slide are illustrative.
Step 3, meaning becomes position: the numbers are chosen so that tokens with a similar meaning get similar vectors. Picture the vectors as points on a map: "teaches", "explains" and "trains" sit close together, "AI" and "machine learning" sit in another corner, and "banana" is far from all of them. The map is a conceptual 2D sketch.
Where do the numbers come from? From training. word2vec, from Google in 2013 (Mikolov and colleagues), learns them by reading lots of text: words used in similar contexts get similar numbers. The famous example: take the numbers of "king", subtract those of "man" and add those of "woman", and the closest word is "queen". Meaning becomes something a computer can calculate with.
These embeddings are the input of every model that follows: the RNN on the next slide, the transformer and today's LLMs.
References: Mikolov et al. (2013) (https://aclanthology.org/N13-1090.pdf), word2vec. Tokenizer to try: OpenAI Tokenizer (https://platform.openai.com/tokenizer)
-->

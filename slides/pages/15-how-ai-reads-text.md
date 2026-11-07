---
tag: Timeline
outline: 15
timeline: boom
source: '<a href="https://aclanthology.org/N13-1090.pdf">Mikolov et al. (2013)</a>, word2vec. Token IDs: <a href="https://platform.openai.com/tokenizer">OpenAI Tokenizer</a> (o200k)'
---

# How AI reads text: from words to numbers

<div class="grid grid-cols-3 gap-4 mt-3 items-stretch">
<div v-click="1" class="pn">
<div class="hd"><span class="num">1</span> Tokens</div>
<div class="toks"><div><span class="t">The</span><span class="id">976</span></div><div><span class="t">cat</span><span class="id">9059</span></div><div><span class="t">sat</span><span class="id">10139</span></div><div><span class="t">on</span><span class="id">402</span></div><div><span class="t">a</span><span class="id">261</span></div></div>
<div class="toks split"><div><span class="t">token</span></div><div class="pl">+</div><div><span class="t">ization</span></div></div>
<div class="txt"><b>A token is a piece of text, not always a word.</b></div>
</div>
<div v-click="2" class="pn">
<div class="hd"><span class="num">2</span> Embeddings</div>
<div class="vecs">
<div><b>cat</b> <span>[ 0.21, −0.64, 0.08, 0.77, … ]</span></div>
<div><b>dog</b> <span>[ 0.19, −0.58, 0.11, 0.73, … ]</span></div>
<div><b>spreadsheet</b> <span>[ −0.55, 0.31, 0.92, −0.20, … ]</span></div>
</div>
<div class="txt"><b>Each token becomes a list of numbers.</b></div>
</div>
<div v-click="3" class="pn">
<div class="hd"><span class="num">3</span> Meaning becomes position</div>
<svg viewBox="0 0 240 130" class="w-full">
  <ellipse cx="62" cy="62" rx="48" ry="36" style="fill: #e5e6ff; stroke: #543edc; stroke-dasharray: 4 3"/>
  <ellipse cx="180" cy="92" rx="46" ry="26" style="fill: #e5e6ff; stroke: #543edc; stroke-dasharray: 4 3"/>
  <g style="fill: #543edc"><circle cx="48" cy="50" r="4"/><circle cx="78" cy="62" r="4"/><circle cx="52" cy="78" r="4"/><circle cx="165" cy="86" r="4"/><circle cx="196" cy="98" r="4"/><circle cx="205" cy="22" r="4" style="fill: #080635"/></g>
  <g style="fill: #080635; font-size: 10px; font-weight: 700"><text x="48" y="43" text-anchor="middle">cat</text><text x="88" y="56">dog</text><text x="52" y="94" text-anchor="middle">kitten</text><text x="165" y="78" text-anchor="middle">car</text><text x="198" y="116" text-anchor="middle">truck</text><text x="205" y="14" text-anchor="middle">spreadsheet</text></g>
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
.toks .id { font-family: monospace; font-size: 0.55rem; color: var(--dm-purple); margin-top: 0.15rem; }
.toks.split { margin-top: 0.2rem; justify-content: center; align-items: center; }
.toks.split > div { flex: none; }
.toks.split .t { padding: 0.2rem 0.7rem; background: #eceafd; border-color: var(--dm-purple); color: var(--dm-purple); }
.toks .pl { font-weight: 700; color: var(--dm-muted); }
.vecs { display: flex; flex-direction: column; gap: 0.3rem; margin-bottom: 0.5rem; }
.vecs > div { padding: 0.25rem 0.4rem; border-radius: 6px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.58rem; white-space: nowrap; }
.vecs span { font-family: monospace; color: var(--dm-purple); }
.pn .txt { font-size: 0.62rem; line-height: 1.4; }
.how { display: flex; align-items: center; gap: 0.6rem; margin-top: 0.8rem; padding: 0.5rem 0.9rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; }
.how .ic { font-size: 1.5rem; flex: none; color: #cacdf9; }
.how .eq { display: inline-block; padding: 0 0.5rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; white-space: nowrap; }
</style>

<!--
A network cannot read letters, only numbers. So text goes through two steps before any model sees it.
Step 1, tokens: the text is split into tokens. A token is a piece of text, and that is not always a word. Common words such as "the" or "cat" are one token, rare or long words are split into pieces. In English a token is about three quarters of a word, so 1,000 tokens is roughly 750 words. Every token has a fixed ID in the model's vocabulary of about 200,000 tokens. Models, prices and context windows all count tokens, not words. The IDs on the slide are real (OpenAI o200k tokenizer). The split of "tokenization" into "token" + "ization" is an illustration of how a rare or long word is cut into pieces; the exact split depends on the tokenizer. Try your own words in the OpenAI tokenizer.
Step 2, embeddings: each token ID is looked up in a table and replaced by a vector, a list of hundreds or thousands of numbers. The numbers on the slide are illustrative.
Step 3, meaning becomes position: the numbers are chosen so that tokens with a similar meaning get similar vectors. Picture the vectors as points on a map: cat, dog and kitten sit close together, car and truck sit in another corner, and spreadsheet is far from all of them.
Where do the numbers come from? From training. word2vec, from Google in 2013 (Mikolov and colleagues), learns them by reading lots of text: words used in similar contexts get similar numbers. The famous example: take the numbers of "king", subtract those of "man" and add those of "woman", and the closest word is "queen". Meaning becomes something a computer can calculate with.
These embeddings are the input of every model that follows: the RNN on the next slide, the transformer and today's LLMs.
-->

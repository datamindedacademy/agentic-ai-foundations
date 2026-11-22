---
tag: Build our own
outline: 80
review: keep
reviewNote: "Moved to the extras"
---

# An LLM only guesses the next token

<svg viewBox="0 0 900 300" class="w-full mt-2" style="max-height: 18rem">
<defs>
<marker id="ah25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker>
<marker id="ah25c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #fc6b51"/></marker>
</defs>
<rect x="2" y="50" width="290" height="130" rx="12" style="fill: #f5f4fe; stroke: #e5e6ff; stroke-width: 1.5"/>
<text x="22" y="86" style="font-size: 17px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">1. The text so far, as tokens</text>
<g style="font-size: 17px; fill: #080635; font-family: DM Sans, sans-serif">
<rect x="22" y="112" width="48" height="34" rx="8" style="fill: #cacdf9"/><text x="46" y="134" text-anchor="middle">The</text>
<rect x="76" y="112" width="44" height="34" rx="8" style="fill: #cacdf9"/><text x="98" y="134" text-anchor="middle">cat</text>
<rect x="126" y="112" width="44" height="34" rx="8" style="fill: #cacdf9"/><text x="148" y="134" text-anchor="middle">sat</text>
<rect x="176" y="112" width="38" height="34" rx="8" style="fill: #cacdf9"/><text x="195" y="134" text-anchor="middle">on</text>
<rect x="220" y="112" width="48" height="34" rx="8" style="fill: #cacdf9"/><text x="244" y="134" text-anchor="middle">the</text>
</g>
<path d="M292,115 L333,115" style="stroke: #080635; stroke-width: 1.8" marker-end="url(#ah25)"/>
<rect x="336" y="65" width="170" height="100" rx="12" style="fill: #080635"/>
<text x="421" y="112" text-anchor="middle" style="font-size: 30px; font-weight: 700; fill: #fff; font-family: El Messiri, serif">LLM</text>
<text x="421" y="142" text-anchor="middle" style="font-size: 16px; fill: #cacdf9; font-family: DM Sans, sans-serif">2. reads them all</text>
<path d="M506,115 L547,115" style="stroke: #080635; stroke-width: 1.8" marker-end="url(#ah25)"/>
<rect x="550" y="20" width="348" height="190" rx="12" style="fill: #f5f4fe; stroke: #e5e6ff; stroke-width: 1.5"/>
<text x="570" y="54" style="font-size: 17px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">3. A probability per next token</text>
<g style="font-size: 16px; fill: #080635; font-family: DM Sans, sans-serif">
<text x="570" y="88" style="font-weight: 700">mat</text><rect x="630" y="74" width="190" height="20" rx="5" style="fill: #543edc"/><text x="830" y="88" style="font-weight: 700">62%</text>
<text x="570" y="122">floor</text><rect x="630" y="108" width="55" height="20" rx="5" style="fill: #cacdf9"/><text x="695" y="122">18%</text>
<text x="570" y="156">sofa</text><rect x="630" y="142" width="28" height="20" rx="5" style="fill: #cacdf9"/><text x="668" y="156">9%</text>
<text x="570" y="190">…</text><rect x="630" y="176" width="34" height="20" rx="5" style="fill: #e5e6ff"/><text x="674" y="190">11%</text>
</g>
<path d="M724,210 L724,250 L147,250 L147,184" style="fill: none; stroke: #fc6b51; stroke-width: 2" marker-end="url(#ah25c)"/>
<text x="436" y="276" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #fc6b51; font-family: DM Sans, sans-serif">4. Pick one (“mat”), add it to the text, run again. One token per pass.</text>
</svg>

<p class="dm-muted mt-2">Chat, tool calls and thinking are all just more tokens from this loop. A harness only decides which tokens go in.</p>
<p class="temp"><span class="i-ph-thermometer-simple-bold"></span>Temperature sets how adventurous the pick is: low always takes “mat”, higher sometimes “sofa”.</p>

<style>
.temp { display: flex; align-items: center; gap: 0.4rem; font-size: 0.95rem; color: var(--dm-muted); margin-top: 0.2rem !important; }
.temp [class^="i-ph"] { color: var(--dm-purple); font-size: 1.15rem; flex: none; }
</style>

<!--
The one picture to keep in mind for everything today. The model sees the text as tokens, does one pass over all of them, and returns a probability for every possible next token. The harness (or the inference server) picks one, appends it, and runs the model again. That's why output tokens are slower and pricier than input tokens, and why a long history makes every pass more expensive. Numbers on the slide are illustrative. The pick is where temperature comes in: at 0 it always takes the top token, higher temperatures flatten the odds so "sofa" gets a chance. It also explains the train: before the first output token, the model has to read every input token.
-->

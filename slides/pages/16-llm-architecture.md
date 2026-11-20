---
tag: The LLM
outline: 16
timeline: transformer
---


# LLM architecture

<div class="mt-2">
<svg viewBox="0 0 900 350" class="w-full" style="max-height: 21rem">
<defs><marker id="arr16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--dm-muted)"/></marker></defs>
<g v-click="1">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="55" y="18" text-anchor="middle">Tokens</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="55" y="36" text-anchor="middle">“The cat sat on a”</text>
<rect x="10" y="63" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="79" text-anchor="middle">The</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="92" text-anchor="middle">976</text>
<rect x="10" y="111" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="127" text-anchor="middle">␣cat</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="140" text-anchor="middle">9059</text>
<rect x="10" y="159" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="175" text-anchor="middle">␣sat</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="188" text-anchor="middle">10139</text>
<rect x="10" y="207" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="223" text-anchor="middle">␣on</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="236" text-anchor="middle">402</text>
<rect x="10" y="255" width="90" height="34" rx="7" fill="var(--dm-lavender)"/>
<text style="font-size: 14px; font-family: monospace; fill: var(--dm-navy)" x="55" y="271" text-anchor="middle">␣a</text>
<text style="font-size: 9.5px; fill: var(--dm-muted)" x="55" y="284" text-anchor="middle">261</text>
</g>
<g v-click="2">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="190" y="18" text-anchor="middle">Embeddings</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="190" y="36" text-anchor="middle">a vector per token</text>
<line x1="104" y1="80" x2="124" y2="80" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.5"/>
<rect x="145" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="160" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="175" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="190" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="73" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="84">…</text>
<line x1="256" y1="80" x2="346" y2="80" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="128" x2="124" y2="128" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.5"/>
<rect x="145" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="160" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="190" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="205" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="220" y="121" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="132">…</text>
<line x1="256" y1="128" x2="346" y2="128" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="176" x2="124" y2="176" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="145" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="160" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="169" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="180">…</text>
<line x1="256" y1="176" x2="346" y2="176" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="224" x2="124" y2="224" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="145" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="160" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="205" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="220" y="217" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="228">…</text>
<line x1="256" y1="224" x2="346" y2="224" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<line x1="104" y1="272" x2="124" y2="272" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<rect x="130" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="145" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.7"/>
<rect x="160" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="175" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<rect x="190" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.15"/>
<rect x="205" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.9"/>
<rect x="220" y="265" width="13" height="14" rx="2" fill="var(--dm-purple)" fill-opacity="0.3"/>
<text style="font-size: 13px; fill: var(--dm-muted)" x="238" y="276">…</text>
<line x1="256" y1="272" x2="346" y2="272" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
</g>
<g v-click="3">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="475" y="18" text-anchor="middle">Neural network (transformer)</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="475" y="36" text-anchor="middle">billions of parameters</text>
<line x1="360" y1="80" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="80" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="128" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="176" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="224" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="360" y1="272" x2="450" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="70" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="112" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="154" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="196" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="238" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="70" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="112" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="154" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="196" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="238" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="450" y1="280" x2="540" y2="280" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="70" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="112" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="154" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="196" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="238" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="72" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="114" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="156" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="198" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="240" stroke="var(--dm-card-border)" stroke-width="1"/>
<line x1="540" y1="280" x2="620" y2="282" stroke="var(--dm-card-border)" stroke-width="1"/>
<circle cx="360" cy="80" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="128" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="176" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="224" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="360" cy="272" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="70" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="112" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="154" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="196" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="238" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="450" cy="280" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="70" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="112" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="154" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="196" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="238" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="540" cy="280" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="72" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="114" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="156" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="198" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="240" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="282" r="9" fill="#fff" stroke="var(--dm-purple)" stroke-width="2.5"/>
<circle cx="620" cy="72" r="9" fill="var(--dm-purple)"/>
</g>
<g v-click="4">
<text style="font-size: 15px; font-weight: 700; fill: var(--dm-navy)" x="770" y="18" text-anchor="middle">Next token</text>
<text style="font-size: 11px; fill: var(--dm-muted)" x="770" y="36" text-anchor="middle">probability per token</text>
<line x1="632" y1="72" x2="652" y2="72" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 700; font-family: monospace; fill: var(--dm-navy)" x="705" y="77" text-anchor="end">sofa</text>
<rect x="712" y="62" width="148" height="20" rx="4" fill="var(--dm-purple)"/>
<text style="font-size: 12px; font-weight: 700; fill: var(--dm-navy)" x="866" y="77">41%</text>
<line x1="632" y1="114" x2="652" y2="114" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="119" text-anchor="end">floor</text>
<rect x="712" y="104" width="65" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="783" y="119">18%</text>
<line x1="632" y1="156" x2="652" y2="156" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="161" text-anchor="end">chair</text>
<rect x="712" y="146" width="43" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="761" y="161">12%</text>
<line x1="632" y1="198" x2="652" y2="198" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="203" text-anchor="end">bed</text>
<rect x="712" y="188" width="32" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="750" y="203">9%</text>
<line x1="632" y1="240" x2="652" y2="240" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="245" text-anchor="end">table</text>
<rect x="712" y="230" width="25" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="743" y="245">7%</text>
<line x1="632" y1="282" x2="652" y2="282" stroke="var(--dm-muted)" stroke-width="1.5" marker-end="url(#arr16)"/>
<text style="font-size: 14px; font-weight: 400; font-family: monospace; fill: var(--dm-navy)" x="705" y="287" text-anchor="end">other</text>
<rect x="712" y="272" width="47" height="20" rx="4" fill="var(--dm-card-border)"/>
<text style="font-size: 12px; font-weight: 400; fill: var(--dm-muted)" x="765" y="287">13%</text>
</g>
<g v-click="5">
<path d="M 770 300 L 770 334 L 55 334 L 55 296" fill="none" stroke="var(--dm-purple)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arr16)"/>
<rect x="300" y="324" width="330" height="20" fill="#fff"/>
<text style="font-size: 12.5px; font-weight: 700; fill: var(--dm-purple)" x="465" y="339" text-anchor="middle">add “sofa” to the text and predict the next token</text>
</g>
</svg>
</div>

<!--
The transformer is the engine, but an LLM is more than the engine. This slide shows the whole path from text to the next token.
A neural network only works with numbers, so the text goes through a few steps before the model can predict anything.
Tokens: the text is split into tokens, pieces of words. "The cat sat on a" becomes five tokens, each with a fixed ID from the model's vocabulary of about 200,000 tokens. Common words are one token, rare words are split into several pieces. In English a token is about three quarters of a word. The ␣ marks the space that belongs to the token.
Embeddings: each token ID is looked up in a table and replaced by a vector, a list of thousands of numbers. Tokens with a similar meaning get similar vectors: "cat" sits close to "dog" and far from "spreadsheet". These vectors are learned during training.
Neural network: the transformer mixes the vectors with attention, so each token carries its context ("bank" next to "river" or next to "account"). The network itself is nothing more than billions of numbers, the parameters. Together they fit in one file.
Output: for every token in the vocabulary, the model gives a probability that it comes next. "sofa" is the most likely, but "floor", "chair" and "bed" also get a share.
The model picks one token, usually one of the most likely ones (the temperature decides how adventurous it is), adds it to the text and starts again. A whole answer is generated token by token.
The token IDs are real (OpenAI's o200k tokenizer). The vector values and the probabilities are illustrative.
-->

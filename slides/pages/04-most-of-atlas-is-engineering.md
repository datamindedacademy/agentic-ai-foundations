---
tag: Dataminded examples
outline: 4
---


# Most of Atlas is engineering and user feedback

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div v-click="1" class="req">
<div class="pill"><span class="i-ph-magnifying-glass-bold ico"></span><div><b>Users</b> easily find relevant information</div></div>
<div class="pill"><span class="i-ph-lock-key-bold ico"></span><div><b>The organisation</b> keeps information as closed as necessary, as open as possible</div></div>
</div>

<div v-click="2" class="diag">
<svg viewBox="0 0 940 150" class="w-full">
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" style="fill: none; stroke: #080635; stroke-width: 1.6"/></marker>
</defs>
<circle cx="26" cy="46" r="15" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
<path d="M4,92 C4,56 48,56 48,92" style="fill: none; stroke: #080635; stroke-width: 2"/>
<text x="26" y="118" text-anchor="middle" class="t sm">Researcher</text>
<path d="M60,52 L84,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="88" y="32" width="92" height="40" rx="9" class="eng"/><text x="134" y="56" text-anchor="middle" class="t">Teams chat</text>
<path d="M184,52 L208,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="212" y="32" width="92" height="40" rx="9" class="eng"/><text x="258" y="49" text-anchor="middle" class="t">Gateway</text><text x="258" y="63" text-anchor="middle" class="t sm">+ firewall</text>
<path d="M308,52 L332,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="336" y="22" width="120" height="60" rx="12" style="fill: #543EDC; stroke: #543EDC; stroke-width: 2"/><text x="396" y="49" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Agent</text><text x="396" y="66" text-anchor="middle" style="font-size: 10px; fill: #fff; font-family: DM Sans, sans-serif">LLM, skills, instructions</text>
<path d="M460,52 L484,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-start="url(#ah)" marker-end="url(#ah)"/>
<rect x="488" y="32" width="104" height="40" rx="9" class="eng"/><text x="540" y="56" text-anchor="middle" class="t">Retrieval tools</text>
<path d="M540,76 L540,96" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-start="url(#ah)" marker-end="url(#ah)"/>
<rect x="488" y="100" width="104" height="40" rx="9" class="eng"/><text x="540" y="117" text-anchor="middle" class="t">Document</text><text x="540" y="131" text-anchor="middle" class="t sm">access check</text>
<path d="M596,52 L620,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="624" y="32" width="104" height="40" rx="9" class="eng"/><text x="676" y="56" text-anchor="middle" class="t">Search indexes</text>
<path d="M776,52 L732,52" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah)"/>
<rect x="780" y="32" width="156" height="40" rx="9" class="eng"/><text x="858" y="49" text-anchor="middle" class="t">Ingested data</text><text x="858" y="63" text-anchor="middle" class="t sm">slides, publications, HR</text>
<rect x="640" y="104" width="12" height="12" rx="3" style="fill: #543EDC"/><text x="658" y="114" class="t sm">The agent</text>
<rect x="740" y="104" width="12" height="12" rx="3" style="fill: #fff; stroke: #080635; stroke-width: 1.6"/><text x="758" y="114" class="t sm">Engineering around it</text>
</svg>
</div>

<div class="grid mt-7" style="grid-template-columns: 1fr 1.9fr; gap: 1rem">
<div v-click="3" class="big">
<div class="num">80%</div>
<div class="lbl">of the work is engineering: scalable, secure, connected to data, observable</div>
</div>
<div v-click="3" class="loop">
<div class="step"><div class="when">January session</div><div class="quote">“This is worse than it was in the PoC”</div></div>
<span class="i-ph-arrow-right-bold arr"></span>
<div class="step"><div class="when"><span class="i-ph-arrows-clockwise-bold"></span> Improve</div><div class="quote">Add HR data, better retrieval and agent</div></div>
<span class="i-ph-arrow-right-bold arr"></span>
<div class="step"><div class="when">March session</div><div class="quote">“I’m pleasantly surprised”</div></div>
</div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
.req { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 0.8rem; }
.pill { display: flex; align-items: center; gap: 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.5rem 0.9rem; font-size: 0.72rem; line-height: 1.3; color: var(--dm-navy); }
.pill .ico { flex: none; width: 2rem; height: 2rem; padding: 0.4rem; box-sizing: border-box; border-radius: 999px; background: var(--dm-purple); color: #fff; }
.diag { margin-top: 1.3rem; }
.diag .t { font-size: 11px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif; }
.diag .t.sm { font-size: 9.5px; font-weight: 400; fill: #4b4b6b; }
.diag .eng { fill: #fff; stroke: #080635; stroke-width: 1.8; }
.big { background: var(--dm-navy); color: #fff; border-radius: 12px; padding: 0.6rem 0.9rem; display: flex; align-items: center; gap: 0.8rem; }
.big .num { font-size: 2.4rem; font-weight: 800; line-height: 1; color: #fff; }
.big .lbl { font-size: 0.62rem; line-height: 1.35; }
.loop { display: flex; align-items: stretch; gap: 0.4rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.5rem 0.7rem; }
.loop .step { flex: 1; font-size: 0.62rem; line-height: 1.3; color: var(--dm-navy); }
.loop .when { font-weight: 700; color: var(--dm-purple); margin-bottom: 0.15rem; }
.loop .quote { color: var(--dm-navy); }
.loop .arr { align-self: center; color: var(--dm-purple); font-size: 1.1rem; }
</style>

<!--
Atlas is an AI assistant we built for a research organisation, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. the organisation wants information to stay as closed as necessary and as open as possible.
The solution looks simple on paper. A researcher asks a question in Microsoft Teams. The request passes a gateway with a firewall and reaches the agent. The agent calls retrieval tools, which first check whether the user may see a document and then search indexes that are filled from PTW slides, publications and HR data.
The agent is the purple box, one box in the picture. Here we use the word loosely: the purple box is the LLM with its instructions and skills. Later we split the agent into the LLM and the harness around it. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering.
The second half of the work is users. Two test sessions shaped the product. In January the first session ended with "This is worse than it was in the PoC". We added HR data and improved retrieval and the agent. In March a user said "I'm pleasantly surprised". A plan for testing and a structured way to collect feedback matter as much as the model.
VERIFY: that we may show the architecture in a training. The diagram is simplified from the full architecture slide.
References: Atlas case study, Dataminded (internal deck): requirements, architecture and feedback slides
-->

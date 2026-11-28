---
tag: Dataminded examples
outline: 6
---


# Agentic AI in production: meet the knowledge agent

<div class="req">
<div class="pill"><span class="i-ph-magnifying-glass-bold ico"></span><div><b>Users</b> easily find relevant information</div></div>
<div class="pill"><span class="i-ph-lock-key-bold ico"></span><div><b>The organisation</b> keeps information as closed as necessary, as open as possible</div></div>
</div>

<svg v-click="1" class="dg" viewBox="0 0 860 345" style="max-height: 14.5rem; margin: 0 auto; display: block">
  <defs>
    <marker id="arr-09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g>
    <circle cx="20" cy="100" r="7" class="dg-line"/>
    <path d="M20 107 V124 M9 113 H31 M20 124 L11 138 M20 124 L29 138" class="dg-line"/>
    <text x="20" y="156" text-anchor="middle" class="dg-note" style="font-size:13px">Actor</text>
    <g class="dg-group"><rect x="44" y="70" width="122" height="96" rx="6"/></g>
    <text x="54" y="88" class="dg-cap">CLIENT</text>
    <g class="dg-node">
      <rect x="54" y="100" width="102" height="40" rx="3"/>
      <text x="105" y="117" text-anchor="middle" style="font-size:14px">Teams /</text>
      <text x="105" y="133" text-anchor="middle" style="font-size:14px">Copilot 365</text>
    </g>
    <text x="105" y="160" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">ENTRYPOINT</text>
    <path d="M34 120 H52" class="dg-line" marker-end="url(#arr-09)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="184" y="70" width="212" height="96" rx="6"/></g>
    <text x="194" y="88" class="dg-cap">INGRESS</text>
    <g class="dg-node">
      <rect x="194" y="100" width="90" height="40" rx="3"/>
      <text x="239" y="117" text-anchor="middle" style="font-size:14px">API</text>
      <text x="239" y="133" text-anchor="middle" style="font-size:14px">gateway</text>
      <rect x="296" y="100" width="90" height="40" rx="3"/>
      <text x="341" y="125" text-anchor="middle" style="font-size:14px">Firewall</text>
    </g>
    <path d="M156 120 H192" class="dg-line" marker-end="url(#arr-09)"/>
    <path d="M284 120 H294" class="dg-line" marker-end="url(#arr-09)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="414" y="70" width="286" height="160" rx="6"/></g>
    <text x="424" y="88" class="dg-cap">AGENT</text>
    <text x="690" y="88" text-anchor="end" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">ORCHESTRATION</text>
    <g class="dg-solid">
      <rect x="424" y="100" width="266" height="40" rx="3"/>
      <text x="557" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-group"><rect x="718" y="70" width="142" height="96" rx="6"/></g>
    <text x="728" y="88" class="dg-cap">MODEL</text>
    <g class="dg-node">
      <rect x="728" y="100" width="122" height="40" rx="3"/>
      <text x="789" y="125" text-anchor="middle" style="font-size:14px">LLM endpoints</text>
    </g>
    <text x="789" y="160" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">LLM</text>
    <path d="M386 120 H422" class="dg-line" marker-end="url(#arr-09)"/>
    <path d="M692 120 H726" class="dg-line" marker-start="url(#arr-09)" marker-end="url(#arr-09)"/>
  </g>
  <g>
    <text x="424" y="162" class="dg-cap">TOOL</text>
    <g class="dg-node">
      <rect x="424" y="170" width="266" height="36" rx="3"/>
      <text x="557" y="193" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M557 140 V168" class="dg-line" marker-end="url(#arr-09)"/>
    <g class="dg-group"><rect x="718" y="176" width="142" height="62" rx="6"/></g>
    <text x="728" y="194" class="dg-cap">ACCESS CONTROL</text>
    <g class="dg-node">
      <rect x="728" y="200" width="122" height="30" rx="3"/>
      <text x="789" y="220" text-anchor="middle" style="font-size:13px">Document AuthZ</text>
    </g>
    <path d="M692 188 H709 V215 H726" fill="none" class="dg-line" marker-start="url(#arr-09)" marker-end="url(#arr-09)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="150" y="246" width="122" height="94" rx="6"/></g>
    <text x="160" y="264" class="dg-cap">OBSERVABILITY</text>
    <g class="dg-group"><rect x="284" y="246" width="332" height="94" rx="6"/></g>
    <text x="294" y="264" class="dg-cap">DATA LAYER</text>
    <g class="dg-node">
      <rect x="160" y="272" width="102" height="40" rx="3"/>
      <text x="211" y="297" text-anchor="middle" style="font-size:14px">Agent tracing</text>
      <rect x="294" y="272" width="96" height="40" rx="3"/>
      <text x="342" y="297" text-anchor="middle" style="font-size:14px">State</text>
      <rect x="424" y="272" width="86" height="40" rx="3"/>
      <text x="467" y="297" text-anchor="middle" style="font-size:14px">Vectors</text>
      <rect x="520" y="272" width="86" height="40" rx="3"/>
      <text x="563" y="297" text-anchor="middle" style="font-size:14px">Raw data</text>
    </g>
    <text x="211" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">MONITORING</text>
    <path d="M298 320 H386" stroke="#080635" stroke-width="1"/><text x="342" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">MEMORY</text>
    <path d="M428 320 H602" stroke="#080635" stroke-width="1"/><text x="515" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">KNOWLEDGE</text>
    <path d="M424 134 H405 V228 H342 V244" fill="none" class="dg-line" marker-end="url(#arr-09)"/>
    <path d="M342 228 H211 V244" fill="none" class="dg-line" marker-end="url(#arr-09)"/>
    <path d="M467 206 V270" class="dg-line" marker-end="url(#arr-09)"/>
    <path d="M563 206 V270" class="dg-line" marker-end="url(#arr-09)"/>
  </g>
</svg>

<div class="mt-3" style="margin-right: 4.5rem">
<div v-click="2" class="big">
<div class="num">80%</div>
<div class="lbl">of the work is engineering: scalable, secure, connected to data, observable</div>
</div>
</div>

<style>
.req { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 0.8rem; }
.pill { display: flex; align-items: center; gap: 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.5rem 0.9rem; font-size: 0.72rem; line-height: 1.3; color: var(--dm-navy); }
.pill .ico { flex: none; width: 2rem; height: 2rem; padding: 0.4rem; box-sizing: border-box; border-radius: 999px; background: var(--dm-purple); color: #fff; }
.big { background: var(--dm-navy); color: #fff; border-radius: 12px; padding: 0.6rem 0.9rem; display: flex; align-items: center; gap: 0.8rem; }
.big .num { font-size: 2.4rem; font-weight: 800; line-height: 1; color: #fff; }
.big .lbl { font-size: 0.7rem; line-height: 1.35; }
</style>

<!--
The knowledge agent is an AI assistant we built for a research organisation, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. the organisation wants information to stay as closed as necessary and as open as possible.
The solution looks simple on paper. A researcher asks a question in Teams or Copilot. The request passes an API gateway and a firewall and reaches the agent orchestration, which calls the LLM. The agent has one tool, a retrieval API. Before it returns anything, it asks a separate document authorisation service whether the user may see the document. Underneath sits the data layer: state for memory, vectors and raw data for knowledge, and on the side agent tracing for monitoring.
The agent orchestration is the dark box, one box in the picture. Later we split the agent into the LLM and the harness around it. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering. The full architecture comes back in the session Agents in production.
The second half of the work is users. Two test sessions with users shaped the product. After the first session in January we added HR data and improved retrieval and the agent. We tested again in March. A plan for testing and a structured way to collect feedback matter as much as the model.
VERIFY: the 80% figure and that it may be shown (ask whoever owns the client relationship; the Agents in production deck has nothing on it and still calls the example Atlas). VERIFY: that we may show the architecture in a training. The diagram is taken from slide 9 of the Agents in production deck.
References: Knowledge agent case study, Dataminded (internal deck): requirements, architecture and feedback slides
-->

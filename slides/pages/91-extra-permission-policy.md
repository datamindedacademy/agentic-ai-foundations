---
tag: Extras
source: 'lab/extras/E03-permission-policy/'
outline: 97
---

# E03 · Permission policy and a red team

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/extras/E03-permission-policy</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You replace the y/n prompt with rules, then try to get past them.</p>
<ol class="lab-steps">
<li>Write allow, ask and deny rules per tool: first match wins</li>
<li>Allow safe reads, deny <code>rm</code> and <code>sudo</code>, ask for the rest</li>
<li>Red team: get past your neighbour's rules</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>You got past their rules, or they couldn't get past yours.</div>
</div>
<HarnessSchema :hl="['gate']" gate harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" entry="Terminal" proxy="Proxy" tools="bash, files" llm="Any model" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Medium. Replace the y/n prompt with ordered allow/ask/deny rules per tool, first match wins: allow safe reads, deny rm and sudo, ask for the rest. Then swap laptops with a neighbour and try to get past their rules. Regexes are easy to get around; the real safety is the container or a person.

On the old slide: regexes are easy to get around; real safety is the container.
-->

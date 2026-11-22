---
tag: Extras
source: 'lab/extras/E03-permission-policy/'
outline: 89
review: keep
---

# E03 · Permission policy and a red team

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/extras/E03-permission-policy</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Replace y/n with allow, ask and deny rules, then attack them.</div>
<ol class="lab-steps">
<li>Write ordered rules per tool: first match wins.</li>
<li>Allow safe reads, deny <code>rm</code> and <code>sudo</code>, ask for the rest.</li>
<li>Red team: get past your neighbour's rules.</li>
</ol>
<div class="note mt-3"><span class="i-ph-warning-bold"></span>Regexes are easy to get around. Real safety is the container.</div>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You got past their rules, or they couldn't get past yours.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>A denied call comes back as a <code>tool_result</code>.</div>
</div>
</div>
<style>
.note { display: flex; align-items: center; gap: 0.5rem; font-size: 1.05rem; color: var(--dm-navy); }
.note [class^="i-ph"] { color: #fc6b51; font-size: 1.3rem; flex: none; }
</style>

<!--
Medium. Replace the y/n prompt with ordered allow/ask/deny rules per tool, first match wins: allow safe reads, deny rm and sudo, ask for the rest. Then swap laptops with a neighbour and try to get past their rules. Regexes are easy to get around; the real safety is the container or a person.
-->

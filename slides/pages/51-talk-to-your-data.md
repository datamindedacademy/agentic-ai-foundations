---
tag: Talk to your data
outline: 51
---


# Talk to your data

<div class="grid grid-cols-2 gap-8 mt-2 items-start">
<div v-click="1">
<Chat>
<ChatMsg from="user" avatar="/avatars/person-6.png" name="Sofie">What was net revenue per region last quarter, compared to target?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Data assistant">Q3 net revenue: Benelux €4.2M (103% of target), DACH €3.1M (94%), France €2.4M (88%). Source: finance KPIs, refreshed today at 06:00.</ChatMsg>
<ChatMsg from="user" avatar="/avatars/person-6.png" name="Sofie">Why is France below target?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Data assistant">France had 12% fewer orders in August while the average order value stayed flat. The drop sits in the Lyon and Marseille stores. Shall I break it down per store?</ChatMsg>
</Chat>
</div>
<div class="flex flex-col gap-3">
<div v-click="2" class="cap2">Three difficulties</div>
<div v-click="2" class="df"><div class="hd"><span class="ib"><span class="i-ph-question-bold"></span></span><b>Entity ambiguity</b><span class="i-ph-warning-bold wn"></span></div>Which "revenue": gross, net or booked?</div>
<div v-click="3" class="df"><div class="hd"><span class="ib"><span class="i-ph-clock-counter-clockwise-bold"></span></span><b>Data staleness</b><span class="i-ph-warning-bold wn"></span></div>The table was last refreshed 2 months ago.</div>
<div v-click="4" class="df"><div class="hd"><span class="ib"><span class="i-ph-table-bold"></span></span><b>Retrieval failure</b><span class="i-ph-warning-bold wn"></span></div>5,000 tables, and the agent picks the wrong one.</div>
</div>
</div>


<style>
.df { padding: 0.7rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.8rem; color: var(--dm-muted); }
.df .hd { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem; color: var(--dm-navy); font-size: 1rem; }
.df .ib { width: 2rem; height: 2rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1rem; }
.df .wn { margin-left: auto; color: var(--dm-purple); font-size: 1.2rem; }
.cap2 { font-size: 0.65rem; font-weight: 700; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.05em; }
</style>
<!--
Left, the dream: Sofie, a sales manager, asks a data assistant about net revenue per region and a follow-up about France (taken over from the Talk to your data module, the numbers are illustrative). Right, three things that go wrong behind such an answer.
Coding has tests as guardrails. Analytics often has a single correct answer from a single correct source, and no automatic way to prove an answer is right.
Three typical failures: entity ambiguity (which "revenue"?), stale data, and retrieval failure (the agent picks the wrong table).
One wrong number and business users stop trusting the tool.
The "Talk to your data" module of the AI Academy goes deep into this.
-->

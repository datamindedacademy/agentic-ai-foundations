---
tag: Talk to your data
outline: 42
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
<div v-click="2" class="cap2">Different roles</div>
<div v-click="2" class="df"><div class="hd"><span class="ib"><span class="i-ph-user-bold"></span></span><b>Data consumer</b></div>Asks business questions in plain language, without filing a BI ticket.</div>
<div v-click="3" class="df"><div class="hd"><span class="ib"><span class="i-ph-wrench-bold"></span></span><b>Data engineer</b></div>Explores unfamiliar data and checks pipeline health, without reading schemas or logs.</div>
<div v-click="4" class="df"><div class="hd"><span class="ib"><span class="i-ph-chart-line-up-bold"></span></span><b>Data owner</b></div>Sees who uses the data product and which questions are asked most, and plans the roadmap.</div>
<div v-click="5" class="seeses"><span class="i-ph-arrow-right-bold"></span> See the session Talk to your data</div>
</div>
</div>


<style>
.df { padding: 0.7rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.8rem; color: var(--dm-muted); }
.df .hd { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.3rem; color: var(--dm-navy); font-size: 1rem; }
.df .ib { width: 2rem; height: 2rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1rem; }
.seeses { font-size: 0.7rem; font-weight: 700; color: var(--dm-purple); display: flex; align-items: center; gap: 0.3rem; }
.cap2 { font-size: 0.65rem; font-weight: 700; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.05em; }
</style>
<!--
Left, the dream: Sofie, a sales manager, asks a data assistant about net revenue per region and a follow-up about France (taken over from the Talk to your data module, the numbers are illustrative). Right, the different roles around such an answer.
Coding has tests as guardrails. Analytics often has a single correct answer from a single correct source, and no automatic way to prove an answer is right.
Talking to your data involves different roles. The data consumer, Sofie here, asks business questions in plain language instead of filing a BI ticket. The data engineer explores unfamiliar input data and checks the health of pipelines and tests, without reading schemas or orchestrator logs. The data owner owns the data product, sees who uses it and which questions are asked most, and uses that for the roadmap.
The session Talk to your data, later this week, goes deep into this: the roles are the section "The dream" of that module, and the difficulties (entity ambiguity, stale data, retrieval failure) are its section on reality.
-->

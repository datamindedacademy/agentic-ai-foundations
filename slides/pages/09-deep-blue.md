---
tag: Timeline
outline: 9
timeline: deepblue
source: '<a href="https://www.ibm.com/history/deep-blue">IBM: Deep Blue</a>, <a href="https://en.wikipedia.org/wiki/Deep_Blue_(chess_computer)">Deep Blue</a> (Wikipedia). Images: Kasparov vs Deep Blue (<a href="https://www.britannica.com/topic/Deep-Blue">Britannica</a>), Deep Blue (James the photographer, CC BY 2.0)'
---

# Deep Blue beat Kasparov with search and hand-written rules

<div class="grid gap-5 mt-3 items-start" style="grid-template-columns: 0.95fr 1.05fr">
<div class="flex flex-col gap-2">
<img src="/img/kasparov-deep-blue.jpg" class="w-full rounded-lg" alt="Kasparov at the board during the 1997 rematch against Deep Blue">
<div class="flex gap-2 items-center"><img src="/img/deep-blue.jpg" class="rounded-lg object-cover" style="width: 5.5rem; height: 4.5rem; object-position: top" alt="The Deep Blue computer"><div class="text-xs dm-muted">Kasparov in the 1997 rematch. Deep Blue (small photo), IBM's chess computer, lost to him in 1996 (2-4) and won in 1997 (3.5-2.5).</div></div>
</div>
<div class="flex flex-col gap-3">
<div v-click="1" class="pn"><div class="hd"><span class="i-ph-tree-structure-bold ico"></span> It searched</div>It looked at about 200 million positions per second, usually 6 to 8 moves ahead and in critical lines 20 or more.</div>
<div v-click="2" class="pn"><div class="hd"><span class="i-ph-list-checks-bold ico"></span> It followed rules written by people</div>An evaluation function with thousands of features, tuned together with chess grandmasters, scored every position. An opening book and endgame databases covered the rest.</div>
<div v-click="3" class="pn"><div class="hd"><span class="i-ph-cpu-bold ico"></span> It ran on special hardware</div>30 processors and 480 custom chess chips in an IBM supercomputer, built for one job.</div>
<div v-click="4" class="pn navy">It did not learn the game and could only play chess.</div>
</div>
</div>

<style>
.pn { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.25rem; font-size: 0.78rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1.1rem; }
.pn.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
</style>

<!--
1997: IBM's Deep Blue beats world chess champion Garry Kasparov, the first time a computer wins a match against a reigning world champion under tournament conditions. A year earlier, in 1996, Kasparov had still won 4-2.
How did it work? First, search. Deep Blue looked at about 200 million positions per second, usually six to eight moves ahead and in critical lines twenty or more.
Second, rules written by people. To judge a position it used an evaluation function with thousands of features, such as material, king safety and pawn structure, tuned together with chess grandmasters. An opening book and endgame databases covered the start and the end of the game.
Third, special hardware: 30 processors and 480 custom chess chips in an IBM supercomputer, built for this one job.
It did not learn the game: every rule came from people. It could only play chess. This is symbolic AI at its peak, and the limit is clear: the world has too many cases to write a rule for each one.
VERIFY: the figures on search depth, the number of features, the processors and chess chips, and the match scores against the IBM history page.
-->

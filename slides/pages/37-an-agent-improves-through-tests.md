---
tag: From LLM to agent
outline: 37
timeline: agents
source: 'Dataminded deck "AI Roadshow 2026 (KBC)", slides 49 to 74 (internal); Anthropic, Demystifying evals for AI agents'
---


# An agent improves through tests and user feedback

<div class="gl">We test ourselves</div>
<div class="grid grid-cols-3 gap-4">
<div v-click="1" class="st">
<div class="hd"><span class="nb">1</span>Test the sub steps</div>
<div class="vis"><div class="ranks"><i>1</i><i class="hit">2</i><i>3</i><i>4</i><i>5</i></div><div class="sc">expected chunk at rank 2 = score 0.5</div></div>
<div class="tx">Score retrieval alone, without the agent.</div>
</div>
<div v-click="2" class="st">
<div class="hd"><span class="nb">2</span>Set up ground truth</div>
<div class="vis"><div class="flow"><b>chunk #412</b><span class="i-ph-arrow-right-bold"></span><b>question</b></div><div class="sc">the chunk is the expected answer</div></div>
<div class="tx">Generate questions from the sources.</div>
</div>
<div v-click="3" class="st">
<div class="hd"><span class="nb">3</span>Do regression testing</div>
<div class="vis"><table class="reg"><tr><th></th><th>v13</th><th>v14</th></tr><tr><td>Q1</td><td class="ok">✓</td><td class="ok">✓</td></tr><tr><td>Q2</td><td class="no">✗</td><td class="ok">✓</td></tr><tr><td>Q3</td><td class="ok">✓</td><td class="no">✗</td></tr></table><div class="sc">Q3 is a regression</div></div>
<div class="tx">Pin agent and sources, re-run every question.</div>
</div>
</div>

<div class="gl mt-5">We test with users</div>
<div class="grid grid-cols-2 gap-4">
<div v-click="4" class="st">
<div class="hd"><span class="nb">4</span>Hold feedback sessions</div>
<div class="tx2"><span class="i-ph-user-circle-bold ico"></span><div>Only the researcher who asked can tell if the answer is right.</div></div>
</div>
<div v-click="5" class="st">
<div class="hd"><span class="nb">5</span>Collect feedback and improve</div>
<div class="tx2"><span class="i-ph-arrows-clockwise-bold ico"></span><div>Unhappy answer, trace, fix, re-run the tests. Each verdict adds ground truth.</div></div>
</div>
</div>

<div v-click="5" class="back"><span class="i-ph-arrow-u-down-left-bold ico"></span>Repeat: every verdict makes the next round of tests better<span class="i-ph-arrow-u-down-left-bold ico"></span></div>

<style>
.gl { font-size: 0.62rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--dm-purple); margin: 0.5rem 0 0.3rem; }
.st { background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; padding: 0.55rem 0.8rem; color: var(--dm-navy); }
.st .hd { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 0.78rem; }
.st .nb { flex: none; width: 1.4rem; height: 1.4rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: inline-flex; align-items: center; justify-content: center; font-size: 0.7rem; }
.st .vis { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; height: 5.6rem; justify-content: center; }
.st .tx { font-size: 0.62rem; color: var(--dm-muted); text-align: center; }
.st .sc { font-size: 0.58rem; color: var(--dm-muted); }
.ranks { display: flex; gap: 0.25rem; }
.ranks i { font-style: normal; width: 1.5rem; height: 1.5rem; border: 1.5px solid var(--dm-navy); border-radius: 6px; background: #fff; display: flex; align-items: center; justify-content: center; font-size: 0.65rem; font-weight: 700; }
.ranks i.hit { background: var(--dm-purple); border-color: var(--dm-purple); color: #fff; }
.flow { display: flex; align-items: center; gap: 0.4rem; color: var(--dm-purple); }
.flow b { color: var(--dm-navy); background: #fff; border: 1.5px solid var(--dm-navy); border-radius: 6px; padding: 0.15rem 0.5rem; font-size: 0.65rem; }
.reg { border-collapse: collapse; font-size: 0.62rem; }
.reg th, .reg td { padding: 0 0.6rem; text-align: center; border: 0; background: none; line-height: 1.2; color: var(--dm-navy); }
.reg th { font-weight: 700; color: var(--dm-purple); }
.back { display: flex; align-items: center; justify-content: center; gap: 0.5rem; margin-top: 0.9rem; font-size: 0.66rem; font-weight: 700; color: var(--dm-purple); }
.back .ico { font-size: 1.1rem; }
.reg .ok { color: #1a8f4a; font-weight: 700; }
.reg .no { color: #d6336c; font-weight: 700; }
.st .tx2 { display: flex; align-items: center; gap: 0.6rem; font-size: 0.66rem; line-height: 1.35; margin-top: 0.3rem; }
.st .tx2 .ico { flex: none; font-size: 1.7rem; color: var(--dm-purple); }
</style>

<!--
An agent is never finished. Prompts, skills, tools and sources keep changing, so we keep measuring. You cannot improve what you cannot measure, and you cannot fix what you do not know is broken. The traces we log for every run, in a tool such as Phoenix, are the raw material for all five steps.
Step 1, test the sub steps. A good end result is the product of many steps, so test them one by one. Start with retrieval, without the agent: give the search tool a question and check whether the right chunk (one passage cut from a document) comes back. If the expected chunk is at rank 2, the reciprocal rank is 0.5. Errors compound: 95% per step over 10 steps gives about 60% end-to-end success.
Step 2, set up ground truth. Few real questions come with an answer. So we generate questions from the source chunks, in the style of the real questions, and the chunk a question came from is the expected answer. Later the verdicts of users add ground truth that we cannot write ourselves.
Step 3, do regression testing. Pin the agent (a git commit: prompt, model, tools, skills) and the sources (a snapshot). Then re-run every logged question on both versions, several times, because the agent is non-deterministic. Something users were happy with that now fails is a regression, and nothing ships with one.
Step 4, feedback sessions with users. A benchmark question has one expected chunk, but a researcher's question can span many papers. Only the researcher who asked can tell whether the answer is right. Plan the structure, the audience, the iteration and the timing before the first session, and expect that users do not always agree.
Step 5, collect feedback and use it to improve. Every unhappy answer goes through the same loop: find the reason in the trace, build the fix, re-run the regression tests on the same snapshot. If something breaks, go back to the fix. Each verdict also joins the ground truth, so the next round of tests is better.
VERIFY: All of this slide is new and comes from the roadshow deck. Check the story and the numbers (rank 2 gives 0.5, 95% per step over 10 steps gives 60%), and check whether the examples may be reused outside that engagement. The working name Logging no longer fits: the slide is about evaluation, tracing is only one input.
-->

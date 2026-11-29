---
outline: 104
tag: Extras
source: 'lab/extras/E07-save-history/'
---

# E07 · Remember across restarts

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/extras/E07-save-history</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You make J5 remember your name after a restart.</p>
<ol class="lab-steps">
<li>Save <code>history</code> to <code>.j5/history.json</code> after every turn</li>
<li>Load it when J5 starts, and add <code>/clear</code></li>
<li>Open the file: what is in there besides your messages?</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>J5 knows your name after a restart.</div>
</div>
<HarnessSchema :hl="['memory']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="history.json" entry="Terminal" proxy="Proxy" tools="bash, files" llm="Any model" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Easy, about 20 minutes. The point: memory is a list, so making it survive a restart is just saving that list. The catch in step 2: response.content holds SDK objects (TextBlock, ThinkingBlock), which json can't write; block.model_dump(exclude_none=True) turns them into dicts. Saving the history saves the conversation, not tokens: the first call after a restart resends everything. And the file holds everything, thinking and tool output included, which is why .j5/ is git-ignored. Claude Code does the same with claude --resume.
-->

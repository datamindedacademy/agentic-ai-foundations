---
outline: 96
tag: Extras
source: 'lab/extras/E07-save-history/'
review: new
reviewNote: "New extra: history that survives a restart"
---

# E07 · Remember across restarts

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/extras/E07-save-history</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>J5 remembers your name after a restart.</div>
<ol class="lab-steps">
<li>Tell J5 your name, restart it, ask again. It forgot.</li>
<li>Save <code>history</code> to <code>.j5/history.json</code> after every turn. Why does <code>json.dumps</code> fail?</li>
<li>Load the file when J5 starts. Add <code>/clear</code>.</li>
<li>Open the file: what is in there besides your messages?</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>J5 knows your name after a restart.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The first call after a restart resends the old turns.</div>
</div>
</div>

<!--
Easy, about 20 minutes. The point: memory is a list, so making it survive a restart is just saving that list. The catch in step 2: response.content holds SDK objects (TextBlock, ThinkingBlock), which json can't write; block.model_dump(exclude_none=True) turns them into dicts. Saving the history saves the conversation, not tokens: the first call after a restart resends everything. And the file holds everything, thinking and tool output included, which is why .j5/ is git-ignored. Claude Code does the same with claude --resume.
-->

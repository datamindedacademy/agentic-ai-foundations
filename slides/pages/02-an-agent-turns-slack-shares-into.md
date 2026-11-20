---
tag: Dataminded examples
outline: 2
---


# An agent turns Slack shares into curated knowledge

<div class="grid mt-2 items-start" style="grid-template-columns: 1.2fr 9rem 1fr; gap: 1rem">
<div v-click="1">
<img src="/img/slack-shares.png" class="w-full rounded-lg shadow-lg" alt="Slack: Kris Peeters shares a talk by Kent Beck, Jelle De Vleminck replies in the thread with notes">
<div class="cap4"><b>1. Slack</b> Colleagues share talks and articles and discuss them in threads.</div>
</div>
<div v-click="2" class="mid pn3">
<div class="bot"><span class="i-ph-robot-bold"></span></div>
<b>Agent</b>
<ul><li>Reads shared links</li><li>Summarises the content</li><li>Adds a type and tags</li><li>Publishes a card</li></ul>
<span class="i-ph-arrow-right-bold arr"></span>
</div>
<div v-click="3">
<img src="/img/knowledge-hub-external.png" class="rounded-lg shadow-lg" style="max-height: 21.5rem; margin: 0 auto; display: block" alt="Knowledge Hub, External Content page: cards with title, short summary, tags, replies and reactions">
<div class="cap4"><b>2. Knowledge Hub</b> One card per share: summary, tags and the discussion count.</div>
</div>
</div>

<style>
.cap4 { font-size: 0.64rem; line-height: 1.35; color: var(--dm-muted); margin-top: 0.4rem; }
.cap4 b { color: var(--dm-navy); margin-right: 0.3rem; }
.mid { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 0.35rem; margin-top: 0;
}
.pn3 { padding: 0.9rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.7rem; color: var(--dm-navy); }
.mid .bot { width: 2.6rem; height: 2.6rem; border-radius: 999px; background: var(--dm-purple); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; }
.mid ul { list-style: none; padding: 0; font-size: 0.6rem; line-height: 1.35; color: var(--dm-muted); display: flex; flex-direction: column; gap: 0.2rem; }
.mid .arr { color: var(--dm-purple); font-size: 1.4rem; margin-top: 0.2rem; }
</style>

<!--
A word on 'agent' here: this one sits at the simple end. The steps are mostly fixed and the LLM does the reading and judging inside them. Later in the session we see agents that choose their own steps.
At Dataminded colleagues share talks, articles and tools in Slack all day. The post by Kris Peeters on a talk by Kent Beck is a typical case: a link, a short comment, a thread with seven replies, and Jelle De Vleminck adding his notes from the talk. In a busy channel such a post scrolls out of sight within days.
The agent turns this stream into a curated library. It reads the channel for shared links, opens each link and reads the content, writes a short summary, gives the post a type, such as Tool or Learning, adds tags for themes and technologies, and publishes a card on the External Content page of our Knowledge Hub. Each card shows the source and the date, the title, the summary, how many replies and reactions the post got and who shared it, so the discussion stays attached. The page has search and filters.
This is a good job for an agent. The work is reading and judging: what is this, who is it for, which two sentences matter. It repeats for every post, and a mistake is cheap to fix, because a card can be edited or removed. The same profile appeared on the business process slides.
The building blocks are the ones in this module: tools to read Slack and fetch pages, instructions on what a good summary and a good set of tags look like, and a person who can correct a card.
VERIFY: how the agent runs (schedule, tools, who reviews) and which types and tags it assigns. The screenshots show internal content and colleagues by name.
References: Dataminded Slack and Knowledge Hub (internal): External Content page
-->

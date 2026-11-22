---
tag: Build our own
outline: 78
source: '<a href="https://docs.claude.com/en/docs/agent-sdk/overview">Claude Agent SDK</a> · <a href="https://openai.github.io/openai-agents-python/">OpenAI Agents SDK</a> · <a href="https://langchain-ai.github.io/langgraph/">LangGraph</a>'
review: new
reviewNote: "Reworked: boxes per level; moved to the end, after Should you build your own?"
---

# Which framework? First pick your level

<div class="lv5">
<div v-for="(l, i) in [
  { n: 1, name: 'HTTP API', get: 'The model', write: 'Everything, in JSON', ex: 'Messages API, Chat Completions', when: 'You want to see the wire', badge: 'what the proxy shows' },
  { n: 2, name: 'Model SDKs', get: 'A typed client', write: 'The loop, the tools, the context', ex: 'anthropic, openai', when: 'You want full control', badge: 'today: J5', today: true },
  { n: 3, name: 'Agent frameworks', get: 'The loop, any model', write: 'Agents, tools, the flow', ex: 'LangGraph, Pydantic AI, Google ADK', when: 'You want structure, not lock-in' },
  { n: 4, name: 'Vendor agent SDKs', get: 'A vendor\'s whole agent', write: 'Instructions, extra tools', ex: 'Claude Agent SDK, OpenAI Agents SDK', when: 'You want Claude Code inside your app' },
  { n: 5, name: 'Agent products', get: 'Everything, with a UI', write: 'Prompts, skills, MCP config', ex: 'Claude Code, Codex, Cursor', when: 'You want to get work done' },
]" :key="l.n" class="box" :class="{ today: l.today }">
<div v-if="l.badge" class="badge" :class="{ light: !l.today }">{{ l.badge }}</div>
<div class="top"><span class="n">{{ l.n }}</span>{{ l.name }}</div>
<div class="k">You get</div><div class="v">{{ l.get }}</div>
<div class="k">You write</div><div class="v">{{ l.write }}</div>
<div class="ex">{{ l.ex }}</div>
<div class="when">{{ l.when }}</div>
</div>
</div>
<div class="axis"><span>more control</span><div class="line"></div><span>more out of the box</span></div>

<style>
.lv5 { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 0.6rem; margin-top: 1.4rem; }
.lv5 .box { position: relative; display: flex; flex-direction: column; padding: 0.7rem 0.75rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; }
.lv5 .top { display: flex; align-items: center; gap: 0.45rem; font-size: 1.05rem; font-weight: 700; line-height: 1.2; color: var(--dm-navy); min-height: 2.6rem; }
.lv5 .n { flex: none; width: 1.5rem; height: 1.5rem; border-radius: 50%; background: var(--dm-purple); color: #fff; font-size: 0.85rem; display: flex; align-items: center; justify-content: center; }
.lv5 .k { margin-top: 0.45rem; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-purple); }
.lv5 .v { font-size: 0.95rem; line-height: 1.3; color: var(--dm-navy); }
.lv5 .ex { margin-top: 0.5rem; font-size: 0.85rem; line-height: 1.3; color: var(--dm-muted); }
.lv5 .when { margin-top: auto; padding-top: 0.5rem; font-size: 0.9rem; font-weight: 700; line-height: 1.25; color: var(--dm-purple); }
.lv5 .today { background: var(--dm-navy); border-color: var(--dm-navy); }
.lv5 .today .top, .lv5 .today .v { color: #fff; }
.lv5 .today .k, .lv5 .today .when { color: var(--dm-lavender); }
.lv5 .today .ex { color: #c9c8e8; }
.lv5 .today .n { background: #fff; color: var(--dm-navy); }
.lv5 .badge { position: absolute; top: -0.75rem; right: 0.5rem; padding: 0.05rem 0.5rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.8rem; font-weight: 700; white-space: nowrap; }
.lv5 .badge.light { background: #fff; color: var(--dm-purple); border: 1px solid var(--dm-purple); }
.axis { display: flex; align-items: center; gap: 0.6rem; margin-top: 0.7rem; font-size: 0.85rem; color: var(--dm-muted); }
.axis .line { flex: 1; height: 2px; background: linear-gradient(90deg, var(--dm-purple), var(--dm-lavender)); }
</style>

<!--
One box per level, from the most control (left) to the most out of the box (right). Per box: what you get, what you still write yourself, and when you'd pick it.

The first question is always which framework to use. There are five levels, and each one hides more of the harness. At the bottom is the plain HTTP API: JSON in, JSON out. One step up are the model SDKs from Anthropic and OpenAI: a typed client for that same API, nothing more. Then the agent frameworks that work with any model: LangGraph, Pydantic AI, CrewAI, Microsoft Agent Framework, Google's ADK. They give you the loop, but you still define the agents, the tools and the flow. Then the vendor agent SDKs, the Claude Agent SDK and the OpenAI Agents SDK: the vendor's own agent as a library, with the loop, built-in tools and context handling (for the Claude Agent SDK: the harness of Claude Code). You add instructions and extra tools. At the top, finished agent products such as Claude Code and Codex, where you only configure prompts, skills and MCP servers.

Today we stay at level 2: J5 uses the Anthropic Python SDK and writes the loop itself. The proxy shows level 1, the raw HTTP that every level above ends up sending. Once you've seen those two, every level above is easier to judge, because you know what it does for you and what it hides.

Hosted agent platforms (Claude Managed Agents, OpenAI AgentKit, AWS Bedrock AgentCore) run a level 3 or 4 agent on someone else's servers. OpenRouter is not a level: it's a gateway that serves many models behind one API.

VERIFY: Check the product names and the examples per level before presenting; the framework landscape moves fast.
-->

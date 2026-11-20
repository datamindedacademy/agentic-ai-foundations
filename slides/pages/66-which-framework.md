---
tag: Build our own
outline: 66
source: '<a href="https://docs.claude.com/en/docs/agent-sdk/overview">Claude Agent SDK</a> · <a href="https://openai.github.io/openai-agents-python/">OpenAI Agents SDK</a> · <a href="https://langchain-ai.github.io/langgraph/">LangGraph</a>'
---

# Which framework? First pick your level

<div class="flex gap-4 mt-3">
<div class="side">
<span>more hidden</span>
<svg viewBox="0 0 20 200" preserveAspectRatio="none" style="width:0.9rem;flex:1"><line x1="10" y1="8" x2="10" y2="192" style="stroke:var(--dm-purple);stroke-width:2"/><path d="M4 16 L10 4 L16 16" style="fill:none;stroke:var(--dm-purple);stroke-width:2"/><path d="M4 184 L10 196 L16 184" style="fill:none;stroke:var(--dm-purple);stroke-width:2"/></svg>
<span>more control</span>
</div>
<div class="ladder flex-1">
<div class="row"><div class="n">5</div><div class="lv">Agent products</div><div class="ex">Claude Code, Codex, Cursor</div><div class="yw">prompts, skills, MCP config</div></div>
<div class="row"><div class="n">4</div><div class="lv">Agent frameworks <span class="dm-muted">(any model)</span></div><div class="ex">LangGraph, Pydantic AI, CrewAI, Microsoft Agent Framework, Google ADK</div><div class="yw">agents, graphs, tools</div></div>
<div class="row"><div class="n">3</div><div class="lv">Vendor agent SDKs</div><div class="ex">Claude Agent SDK, OpenAI Agents SDK</div><div class="yw">tools and instructions</div></div>
<div class="row today"><div class="n">2</div><div class="lv">Model SDKs</div><div class="ex"><code>anthropic</code>, <code>openai</code> (Python, TypeScript)</div><div class="yw">the loop, the tools, the context</div><div class="badge">today: J5</div></div>
<div class="row"><div class="n">1</div><div class="lv">HTTP API</div><div class="ex">Messages API, Responses API, Chat Completions</div><div class="yw">everything, in JSON</div><div class="badge light">what the proxy shows</div></div>
<div class="head"><div></div><div></div><div></div><div>you write</div></div>
</div>
</div>

<style>
.side { display: flex; flex-direction: column; align-items: center; gap: 0.3rem; font-size: 0.85rem; color: var(--dm-muted); white-space: nowrap; }
.ladder { display: flex; flex-direction: column; gap: 0.35rem; }
.ladder .row, .ladder .head { display: grid; grid-template-columns: 1.8rem 11.5rem 1fr 11rem; align-items: center; gap: 0.7rem; position: relative; }
.ladder .row { padding: 0.45rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.95rem; line-height: 1.3; }
.ladder .head { order: -1; font-size: 0.85rem; font-weight: 700; color: var(--dm-purple); text-transform: uppercase; letter-spacing: 0.05em; padding: 0 0.8rem; }
.ladder .n { width: 1.5rem; height: 1.5rem; border-radius: 50%; background: var(--dm-purple); color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.ladder .lv { font-weight: 700; color: var(--dm-navy); }
.ladder .yw { color: var(--dm-navy); }
.ladder .row.today { background: var(--dm-navy); border-color: var(--dm-navy); }
.ladder .row.today .lv, .ladder .row.today .ex, .ladder .row.today .yw { color: #fff; }
.ladder .row.today .n { background: #fff; color: var(--dm-navy); }
.ladder .row.today code { color: #fff; background: rgba(255,255,255,0.15); }
.ladder .badge { position: absolute; right: -0.4rem; top: -0.75rem; padding: 0.05rem 0.5rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.85rem; font-weight: 700; }
.ladder .badge.light { background: #fff; color: var(--dm-purple); border: 1px solid var(--dm-purple); }
</style>

<!--
The first question is always which framework to use. There are five levels, and each one hides more of the harness. At the bottom is the plain HTTP API: JSON in, JSON out. One step up are the model SDKs from Anthropic and OpenAI: a typed client for that same API, nothing more. Then the vendor agent SDKs, the Claude Agent SDK and the OpenAI Agents SDK, where the loop, the tool calls and the context handling are built in. Then the agent frameworks that work with any model: LangGraph, Pydantic AI, CrewAI, Microsoft Agent Framework, Google's ADK. At the top, finished agent products such as Claude Code and Codex, where you only configure prompts, skills and MCP servers.

Today we stay at level 2: J5 uses the Anthropic Python SDK and writes the loop itself. The proxy shows level 1, the raw HTTP that every level above ends up sending. Once you've seen those two, every level above is easier to judge, because you know what it does for you and what it hides.

Hosted agent platforms (Claude Managed Agents, OpenAI AgentKit, AWS Bedrock AgentCore) run a level 3 or 4 agent on someone else's servers. OpenRouter is not a level: it's a gateway that serves many models behind one API.

VERIFY: Check the product names and the examples per level before presenting; the framework landscape moves fast.
-->

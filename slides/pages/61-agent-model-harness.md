---
tag: Build our own
outline: 61
---

# Agent = <span class="dm-accent">model</span> + harness

<div class="grid mt-2" style="grid-template-columns: 1fr 20rem; gap: 2rem; align-items: center">
<div>
<p class="mb-3" style="font-size: 1.05rem">The model only decides what to do next. The harness runs the loop, executes the tools and decides what goes into the context.</p>
<div class="dm-compare bp">

| | |
|---|---|
| **LLM** | decides the next step |
| **Prompt** | system prompt, reminders, history |
| **MCP** | tools from other servers |
| **Skills** | instructions loaded when needed |
| **Agent** | subagents, each with its own context |

</div>
</div>
<div class="todo-img" style="height: 18rem"><b>TODO: image</b>Backpack illustration from the meetup deck: an agent as a backpack holding LLM, Prompt, MCP, Skills and Agent</div>
</div>

<style>
.bp thead { display: none; }
.bp td:first-child { width: 6.5rem; }
.bp table { font-size: 1rem; }
.bp td { padding: 0.35rem 0.8rem; }
</style>

<!--
This is the thesis of the session. The model is a stateless function: text in, text out. Everything that feels "agentic" (memory, tools, planning) is the harness. The model is only one item in the bag; the prompt, the tools (MCP), skills and subagents are all things the harness packs and sends along. We just saw what Claude Code packs. Now we pack our own bag, one item at a time.

TODO: Image missing: the backpack illustration from the meetup deck. Add it to public/img/ and replace the placeholder.
-->

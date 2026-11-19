# Build your own harness: slide outline

> This outline and the deck generated from it were created with the help of AI (Claude).

Same process as the foundations deck (see `../../slides/outline.md`): change the content here first, then convert it into `slides.md` (one `##` here = one slide there, same order, same number), then render and review.

Ported from Jonny's "Build your own harness" Hack & Beers deck. `[added]` Reworked around Jonny's own storyline: a train ride with no signal, a local model in LM Studio, Claude Code pointed at it, and a 3-minute wait for "hi". The deck then opens that "hi" with a proxy, explains context, and builds J5 step by step, with a lab after each step. Text ported as is carries no marker; new or rewritten text is marked `[added]`. The labs run on OpenRouter through the proxy (`proxy/start.sh`, `ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api`); the LM Studio part is told with screenshots, not demoed.

This deck uses the Dataminded theme of the foundations deck (`theme: ../../slides/theme`), with the same fields and conventions (see `.claude/skills/academy-slides/SKILL.md`): **Section** goes to `tag:`, **Linked content** to `source:` (the footer line bottom-left). `style.css` adds a navy `Card` variant, the navy `callout`, the `todo-img` box and the shared `lab` slide layout. Missing images are drawn as a dashed `TODO: image` box.

Four acts: the story (1–8), what's in a "hi" (9–15), context (16–18), build our own (19–34), then the close (35–37), extras (38–42) and the labs reference (43). Every lab slide has the same shape: goal, numbered steps, "done when", and what to look for in the proxy. Lab folders: `harness-lab/1-setup-check` to `6-stretch`.

---

## 1. Build your own harness

- **Type**: Cover
- **Title**: Build your own harness
- **Narrative**:
  - `[added]` Welcome. Today we open the black box of an agent, then build our own. It starts with a train ride. Laptops open, with a Codespace or a local clone of this repo; we set it up together in the first lab. No laptop? Pair up: half the fun is watching the traffic together.
- **Visual**: Dataminded cover, top-right label "AI Academy". Subtitle "Jonny Daenen · Dataminded", no date or venue. Small disclaimer bottom-right: "This deck was created with the help of AI (Claude)."

---

## 2. Once upon a time

- **Section**: The story
- **Title**: Once upon a time, on a train…
- **Narrative**:
  - `[added]` I take the train between Diest and Aarschot. Lovely ride, terrible cell reception: every few minutes the signal drops. So I wanted a model that runs on my own laptop, no network needed.
- **Visual**: `[added]` Left: a large image placeholder, the train between Diest and Aarschot, with a no-signal icon on top. Right: three short lines: "Diest → Aarschot", "Low cell reception", "Can I run a model on my laptop?"
- **TODO**: Image missing: a photo of the train (Diest–Aarschot line), with a no-signal icon. Add it to `public/img/` and replace the placeholder.

---

## 3. LM Studio

- **Section**: The story
- **Title**: LM Studio, Qwen, and a chat
- **Narrative**:
  - `[added]` I installed LM Studio, downloaded Qwen 3.5 with 9 billion parameters (qwen/qwen3.5-9b, about 6 GB) and chatted with it. Fully offline, and it answers in a second or two. So far, so good.
- **Visual**: `[added]` Left: screenshot placeholder of the LM Studio chat with qwen/qwen3.5-9b. Right: three steps: 1 Install LM Studio, 2 Download `qwen/qwen3.5-9b`, 3 Chat, offline.
- **Linked content**: lmstudio.ai
- **TODO**: Image missing: LM Studio chat screenshot with qwen/qwen3.5-9b loaded.

---

## 4. A local server

- **Section**: The story
- **Title**: Developer mode has a server
- **Narrative**:
  - `[added]` In developer mode LM Studio starts a local server on port 1234. And that server speaks the Anthropic API: the same POST /v1/messages that Claude Code uses. That gave me an idea.
- **Visual**: `[added]` Left: screenshot placeholder of LM Studio's developer tab with the server running on 127.0.0.1:1234. Right: a navy callout "It speaks the Anthropic API: `POST /v1/messages`" and a muted line "Same endpoint Claude Code talks to."
- **Linked content**: LM Studio docs: Anthropic-compatible endpoint
- **TODO**: Image missing: LM Studio developer-mode screenshot with the server running. `[verify]` the LM Studio docs page name for the Anthropic-compatible endpoint.

---

## 5. Claude Code on Qwen

- **Section**: The story
- **Title**: So I pointed Claude Code at it
- **Narrative**:
  - `[added]` Claude Code reads its API address from ANTHROPIC_BASE_URL. Point it at LM Studio and pass the local model name. Two extra settings make it work: CLAUDE_CODE_MAX_CONTEXT_TOKENS must match the context length you loaded the model with (Claude Code doesn't know this model and would assume 200k), and `-mid_conv_system` stops Claude Code from sending a system message mid-conversation, which LM Studio refuses with a 400. Then: say "hi".
- **Visual**: `[added]` Top: the command in a large navy code block, one variable per line: `ANTHROPIC_BASE_URL=http://127.0.0.1:1234`, `ANTHROPIC_AUTH_TOKEN=local`, `CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536`, `CLAUDE_CODE_MODEL_CAPABILITIES=-mid_conv_system`, `claude --model qwen/qwen3.5-9b`. Below: a flow of four boxes: Terminal (you type "hi") → Claude Code (the harness) → LM Studio :1234 (local API) → Qwen 3.5 9B (on the laptop).
- **Linked content**: From the meetup talk runbook (ai-meetup-harness-workshop/talk-runbook.md)

---

## 6. The wait

- **Section**: The story
- **Type**: Statement
- **Title**: 3 minutes 22 seconds for "hi"
- **Narrative**:
  - `[added]` And then I waited. Over three minutes for an answer to "hi" (3m22s in rehearsal). The same model answered in two seconds in the chat window. Same laptop, same model, same word. So what is Claude Code sending? Let the room guess before the next slide.
- **Visual**: `[added]` Statement slide, "3 minutes 22 seconds" in purple. Below: "Same model answered in 2 seconds in the LM Studio chat." Small image placeholder: the terminal still waiting.
- **TODO**: Image missing: screenshot of the terminal waiting 3+ minutes for "hi".

---

## 7. The proxy

- **Section**: The story
- **Title**: So I put a proxy in the middle
- **Narrative**:
  - `[added]` To see why, I pointed Claude Code back at Anthropic, with a proxy in between that records every call. Build the picture one box per click: you type in a terminal, the harness turns it into an HTTP call, the proxy shows every call, the model answers. Reverse mode means the agent thinks the proxy IS the API, so no certificate install on anyone's laptop. Open the call viewer on http://127.0.0.1:8082 (keep "follow newest" ticked) and type "hi!": the call appears while the model is still thinking.
  - For the Claude Code demo, start the proxy with `UPSTREAM=https://api.anthropic.com` (see `docs/talk-runbook.md`). Don't open request headers in mitmweb (:8081): it shows your login token. In the labs the same proxy sits in front of OpenRouter.
- **Visual**: Four boxes left to right, one per click: navy "Terminal" (you type) → "Harness" (Claude Code, runs the tools) → navy "Proxy :8080" (live call viewer :8082) → "Model" (Anthropic API). Then a navy code block: `UPSTREAM=https://api.anthropic.com proxy/start.sh` in terminal 1, `ANTHROPIC_BASE_URL=http://127.0.0.1:8080 claude` in terminal 2.
- **Linked content**: Reverse mode: no certificates · proxy/README.md · docs/talk-runbook.md

---

## 8. Lab 1

- **Section**: Lab
- **Title**: Lab 1 · Setup check
- **Narrative**:
  - `[added]` Ten minutes. Nobody moves on until everyone sees their own "hi" in the viewer. Walk around: the usual problems are a missing `/api` in the base URL, a key pasted with a trailing space, or the proxy not running.
- **Visual**: `[added]` Lab slide: label "10 min · solo", folder `1-setup-check`. Goal: "Your own model call, visible in the proxy." Steps: 1 Open the Codespace, or clone the repo and run `uv sync`. 2 `cp .env.example .env`: your OpenRouter key and `MODEL_ID=qwen/qwen3.5-9b`. 3 Terminal 1: `proxy/start.sh`. 4 Terminal 2: run `agent/mini/j5_00_vanilla.py` and type "hi". Done when: your "hi" and the answer show in the viewer. In the proxy: open http://127.0.0.1:8082, one POST /v1/messages per turn.
- **Linked content**: harness-lab/1-setup-check/README.md

---

## 9. What's in a "hi!": the request

- **Section**: What's in a "hi"
- **Title**: POST /v1/messages, abridged
- **Narrative**:
  - Point at the shape: system is a list of text blocks, tools is a list of definitions (shown by name only), and messages has ONE user turn that holds four system-reminders before the "hi!". The cache_control marker on the last block tells the API it may cache everything up to there. Open the real file or the call viewer to show the full size.
- **Visual**: Left: the JSON of Claude Code's first request, abridged (model, three system blocks with their sizes, tool names, four system-reminders, the "hi!" with cache_control, max_tokens, stream). Right: four legend items with coloured bars: system (27k characters of rules and style), tools (9 definitions, 34k characters), reminders (added to your message by the harness), you (3 characters).
- **Linked content**: Source: proxy/captures/02_first_turn.json, shortened · the full file is in the repo

---

## 10. What's in a "hi!"

- **Section**: What's in a "hi"
- **Title**: 65,741 characters sent. You typed 3.
- **Narrative**:
  - Walk the room through the JSON live if the demo works; otherwise open proxy/captures/02_first_turn.json. Point out: tools are the biggest chunk, not the system prompt. The system-reminders are written by the harness but sent as if the user said them. 65,741 characters is roughly 16k tokens.
- **Visual**: One stacked bar (navy tools, purple system, coral reminders, a green sliver for you), with four legend columns: 52% · tools (9 tool definitions with long descriptions), 42% · system (the system prompt: rules, style, memory), 6% · reminders (injected into your message: skills, date, IDE), 0.005% · you ("hi!").
- **Linked content**: Source: proxy/captures/02_first_turn.json (Claude Code 2.1, April 2026) · ~4 characters per token

---

## 11. System-reminders

- **Section**: What's in a "hi"
- **Title**: Your "hi" arrives with company
- **Narrative**:
  - `[added]` Your message is not sent alone. Before your "hi!", Claude Code puts four `<system-reminder>` blocks in the same user turn: the deferred tools (tool names it can load later, MCP tools land here too), the list of skills with their descriptions, the line you had selected in VS Code, and the date. Memory (your CLAUDE.md files) is added the same way when you have one. The model can't tell who wrote what: to the model, all of it is "the user".
- **Visual**: `[added]` Left: the user turn as a stack of five blocks, four coral "system-reminder" blocks and one green "hi!" block at the bottom. Right: five rows with icon, name and what it carries: Deferred tools (tool names to load on demand, MCP tools too), Skills (every skill with its description), Your selection in VS Code ("The user selected the lines 72 to 72 from plan.md"), The date ("Today's date is 2026-04-06"), Memory (your CLAUDE.md, when you have one).
- **Linked content**: Source: proxy/captures/02_first_turn.json, messages[0].content
- **TODO**: `[verify]` That CLAUDE.md memory arrives as a system-reminder in the current Claude Code version; the capture has no CLAUDE.md.

---

## 12. The system prompt

- **Section**: What's in a "hi"
- **Title**: Things you find in the system prompt
- **Narrative**:
  - `[added]` 27,000 characters of instructions. Read a few lines out loud. The first system block is a billing header, not an instruction. The tone rules ("only use emojis if the user explicitly requests it") explain why Claude Code never uses emojis. There are safety rules, a list of risky actions to confirm first (rm -rf, force-push, git reset --hard), and a whole section on how its file-based memory works. Every one of these lines is read again on every turn.
- **Visual**: `[added]` Four quote cards in a 2×2 grid, each with a short quote in mono and a one-line comment: 1 "x-anthropic-billing-header: cc_version=2.1.92" (the first block is a billing header); 2 "Only use emojis if the user explicitly requests it." (style is in the prompt, not in the model); 3 "rm -rf, … force-pushing, git reset --hard" (a list of actions to confirm first); 4 "# auto memory · You have a persistent, file-based memory system" (memory is a prompt section plus files).
- **Linked content**: Source: proxy/captures/02_first_turn.json, system[0] to system[3]

---

## 13. Also in the traffic

- **Section**: What's in a "hi"
- **Title**: What you don't see in the UI
- **Narrative**:
  - Each card maps to a capture file. 01: model claude-haiku-4-5, tiny prompt, no tools. 02: open 03_tool_call.json and scroll: you'll see "hi", "hello", "tst" and the ls tool call all resent. 03: search for cache_control.
- **Visual**: Three numbered cards. 01 A side call to a small model: before your answer, Claude Code asks Haiku to write a 3–7 word title for the session. 02 The whole history, every time: the model is stateless. Five turns in, all 11 messages plus every tool result go out again. 03 Cache markers: cache_control tells the API to reuse the stable prefix, so those 16k tokens aren't paid in full on every turn.
- **Linked content**: Sources: proxy/captures/01_session_title.json · 03_tool_call.json · 02_first_turn.json

---

## 14. ~16,000 tokens before "hi"

- **Section**: What's in a "hi"
- **Type**: Statement
- **Title**: ~16,000 tokens before "hi"
- **Narrative**:
  - `[added]` This is the answer to the 3-minute wait. Before the model can write a single word, it has to read everything: the system prompt, every tool definition, the reminders. About 16k tokens. A frontier model on a datacenter GPU, with prompt caching, reads that in a blink. A 9B model on a laptop reads it slowly, and all of it comes before the first output token: that was the 3 minutes. In the LM Studio chat, "hi" was a dozen tokens.
- **Visual**: Statement slide, "before "hi"" in purple. `[added]` Below: "A 9B model on a laptop has to read all of it before it writes a word. That was the 3 minutes."

---

## 15. Lab 2

- **Section**: Lab
- **Title**: Lab 2 · Inspect traffic
- **Narrative**:
  - `[added]` Fifteen minutes, in pairs. Anyone with Claude Code can run it through the proxy; everyone else uses the samples in proxy/captures/. The hidden call is the fun one: 01_session_title.json goes to a small Haiku model with a tiny prompt, just to name the session. The token prediction prepares Act 3: the first turn is ~16k, and every next turn is that plus the whole history.
- **Visual**: `[added]` Lab slide: label "15 min · pairs", folder `2-inspect-traffic`. Goal: "Name every part of Claude Code's request." Steps: 1 Run Claude Code through the proxy, or open the samples in `proxy/captures/`. 2 In `02_first_turn.json`, mark system, tools, system-reminders and your own text. Who wrote each reminder? 3 Find `cache_control`: what does it tell the API? 4 Find the hidden call in `01_session_title.json`: which model, and why? 5 Predict `input_tokens` for turns 1, 2 and 3, then check. Done when: your pair can name every part of the request. In the proxy: the size bar, the Tools fold-out and `usage`.
- **Linked content**: harness-lab/2-inspect-traffic/README.md

---

## 16. How big is the context?

- **Section**: Context
- **Title**: Context window ≈ five Harry Potter books
- **Narrative**:
  - Segment widths are proportional to tokens (words × 1.33): book 1 ≈ 102k, 2 ≈ 113k, 3 ≈ 143k, 4 ≈ 254k, 5 ≈ 342k → books 1–5 ≈ 954k tokens, just under 1M; book 6 crosses the line. The green sliver at the far left of book 1 is our captured "hi!" request, drawn to the same scale. Claude Code's "hi!" is ≈ 16k tokens, a sixth of book 1, before you've said anything. On a small model with a 32k–128k window, that's a big part of the space. 1M tokens ≈ 4 MB of plain text. Frontier models (Anthropic, Google, OpenAI) are around 1M tokens; smaller models usually 32k–200k.
- **Visual**: The seven books as a bar, width = tokens, books 1–5 purple, 6–7 light; a green marker "our "hi!": 16k tokens" and a coral line "cut-off: 1 million tokens". Three cards: 1 token ≈ 4 characters ≈ ¾ word; frontier models, 2026 ≈ 1M tokens ≈ 4 MB; navy card Claude Code's "hi!" ≈ 16k tokens, ⅙ of book 1. Below: "Books 1 to 5 fit, 6 and 7 don't. Smaller models often stop at 32k–128k: one book at most."
- **Linked content**: Context sizes: whatllm.org (July 2026) · token rule of thumb: OpenAI · from the PGAI Technology Architect deck

---

## 17. Size vs performance

- **Section**: Context
- **Title**: More context is not better context
- **Narrative**:
  - Performance drops as the context grows, with an optimal range at the start. Related: "lost in the middle" (Liu et al., 2023): facts in the middle of a long prompt get used worst. Every turn resends the whole history, so a long agent session slowly makes the model worse, not just slower and more expensive. `[added]` That's why compaction exists (lab 6).
- **Visual**: Left: the chart (performance vs context length, 0 to 128K tokens). Right: "The longer the input, the worse the model uses it, even far below the limit." and a navy callout "So a harness should send **only what's needed** for the next step."
- **Linked content**: Chart: Du et al. (2025), via Anthropic, "Effective context engineering for AI agents". Image: `public/img/attention-llm.png` (the same chart as the foundations deck)

---

## 18. Context engineering

- **Section**: Context
- **Title**: From prompt engineering to context engineering
- **Narrative**:
  - Image from Anthropic, "Effective context engineering for AI agents" (Sept 2025). Left: one turn, everything in one prompt. Right: an agent loop where, at every step, a curation step chooses which docs, tools and memory go in. That curation step is the harness. Claude Code's 16k-token "hi!" is its answer to that question; `[added]` our own agent (next) makes a very different, much smaller choice.
- **Visual**: Left: Anthropic's prompt vs context engineering diagram. Right: "Prompt engineering: write a good prompt, paste in what you have." and a navy callout "Context engineering: at every step of the loop, choose what goes in: docs, tools, memory, results."
- **Linked content**: anthropic.com/engineering/effective-context-engineering-for-ai-agents. Image: `public/img/prompt-vs-context-engineering.png` (from the foundations deck)

---

## 19. Build our own

- **Section**: Build our own
- **Type**: Statement
- **Title**: Solution: let's build our own agent
- **Narrative**:
  - `[added]` If Claude Code packs 16k tokens before "hi", and we want something a laptop model can handle, there's one way to find out what you really need: build the agent yourself, starting from nothing, and add only what you need.
- **Visual**: `[added]` Statement slide with a big 🦸‍♂️ emoji above the title, "our own agent" in purple. Below: "Start from an empty file. Add only what you need."

---

## 20. Agent = model + harness

- **Section**: Build our own
- **Title**: Agent = model + harness
- **Narrative**:
  - This is the thesis of the session. The model is a stateless function: text in, text out. Everything that feels "agentic" (memory, tools, planning) is the harness. The model is only one item in the bag; the prompt, the tools (MCP), skills and subagents are all things the harness packs and sends along. `[added]` We just saw what Claude Code packs. Now we pack our own bag, one item at a time.
- **Visual**: `[added]` Merged with the backpack slide. Left: lead "The model only decides what to do next. The harness runs the loop, executes the tools and decides what goes into the context." and a ruled list: LLM (decides the next step), Prompt (system prompt, reminders, history), MCP (tools from other servers), Skills (instructions loaded when needed), Agent (subagents, each with its own context). Right: the backpack picture on a white card.
- **TODO**: Image missing: the backpack illustration (an agent as a backpack holding LLM, Prompt, MCP, Skills and Agent) from the meetup deck. Add it to `public/img/` and replace the placeholder.

---

## 21. What an LLM does

- **Section**: Build our own
- **Title**: An LLM only guesses the next token
- **Narrative**:
  - The one picture to keep in mind for everything today. The model sees the text as tokens, does one pass over all of them, and returns a probability for every possible next token. The harness (or the inference server) picks one, appends it, and runs the model again. That's why output tokens are slower and pricier than input tokens, and why a long history makes every pass more expensive. Numbers on the slide are illustrative. `[added]` It also explains the train: before the first output token, the model has to read every input token.
- **Visual**: Diagram: "1. The text so far, as tokens" (The cat sat on the) → navy "LLM, 2. reads them all" → "3. A probability for every next token" with bars (mat 62% in purple, floor 18%, sofa 9%, … 11%); a coral arrow back: "4. Pick one ("mat"), add it to the text, run again. One token per pass." Caption: "Chat, tool calls and thinking are all just more tokens from this loop. A harness only decides which tokens go in."

---

## 22. An API around the LLM

- **Section**: Build our own
- **Title**: An API wraps the LLM
- **Narrative**:
  - `[added]` Nobody calls the model directly. A server wraps it in an HTTP API: JSON in, JSON out. LM Studio, OpenRouter and Anthropic all offer the same Messages API, which is why we could swap them under Claude Code. Walk the fields: model, system, messages (the whole conversation, every time), tools (what the model may ask for), max_tokens. Back come content (text, thinking or tool_use blocks), stop_reason (end_turn, or tool_use when it wants a tool) and usage (the tokens you pay for). That's the whole contract our agent needs.
- **Visual**: `[added]` Left: diagram of the model inside an HTTP API: an outer box "HTTP API · POST /v1/messages" around a navy "LLM" box, with "JSON in" arrow on the left and "JSON out" arrow on the right, and three server names below (LM Studio, OpenRouter, Anthropic). Right: the Messages API spec in two short code blocks: Request (`model`, `system`, `messages[]`, `tools[]`, `max_tokens`) and Response (`content[]`, `stop_reason`, `usage`), each field with a short comment.
- **Linked content**: docs.claude.com: Messages API

---

## 23. Which framework?

- **Section**: Build our own
- **Title**: Which framework? First pick your level
- **Narrative**:
  - `[added]` The first question is always which framework to use. There are five levels, and each one hides more of the harness. At the bottom is the plain HTTP API: JSON in, JSON out. One step up are the model SDKs from Anthropic and OpenAI: a typed client for that same API, nothing more. Then the vendor agent SDKs, the Claude Agent SDK and the OpenAI Agents SDK, where the loop, the tool calls and the context handling are built in. Then the agent frameworks that work with any model: LangGraph, Pydantic AI, CrewAI, Microsoft Agent Framework, Google's ADK. At the top, finished agent products such as Claude Code and Codex, where you only configure prompts, skills and MCP servers.
  - `[added]` Today we stay at level 2: J5 uses the Anthropic Python SDK and writes the loop itself. The proxy shows level 1, the raw HTTP that every level above ends up sending. Once you've seen those two, every level above is easier to judge, because you know what it does for you and what it hides.
  - `[added]` Hosted agent platforms (Claude Managed Agents, OpenAI AgentKit, AWS Bedrock AgentCore) run a level 3 or 4 agent on someone else's servers. OpenRouter is not a level: it's a gateway that serves many models behind one API.
- **Visual**: `[added]` A ladder of five rows, highest abstraction on top. Per row: number, level name, examples, and "you write" (what is left to you). 5 Agent products: Claude Code, Codex, Cursor; you write prompts, skills, MCP config. 4 Agent frameworks (any model): LangGraph, Pydantic AI, CrewAI, Microsoft Agent Framework, Google ADK; you write agents, graphs, tools. 3 Vendor agent SDKs: Claude Agent SDK, OpenAI Agents SDK; you write tools and instructions. 2 Model SDKs: anthropic, openai (Python, TypeScript); you write the loop, the tools, the context. 1 HTTP API: Messages API, Responses API, Chat Completions; you write everything, in JSON. Row 2 is navy with a badge "today: J5"; row 1 has a badge "what the proxy shows". An arrow along the side: "more hidden" up, "more control" down.
- **Linked content**: [Claude Agent SDK](https://docs.claude.com/en/docs/agent-sdk/overview), [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/), [LangGraph](https://langchain-ai.github.io/langgraph/)
- **TODO**: `[verify]` Check the product names and the examples per level before presenting; the framework landscape moves fast.

---

## 24. J5

- **Section**: Build our own
- **Title**: Introducing J5: Jonny's agent
- **Narrative**:
  - `[added]` J5 is the agent we build today, in three steps, one file per step. Each step comes in two versions: mini is just the loop (18, 47 and 92 lines: read it on screen), maxi is the same loop plus logging, token counts and cost. Start in mini; open maxi when you want to see the numbers.
- **Visual**: `[added]` Three cards with an icon and the file name in purple mono: j5_00_vanilla.py, Chat loop (no tools; sends the whole history each turn); j5_01_bash.py, + a bash tool (one bash tool, a y/n prompt, and repeat until stop_reason isn't tool_use); j5_02_tools.py, + a tool table (read, write and edit file tools, kept inside the working folder). Below: two pills, "mini: just the loop" and "maxi: + logging, tokens and cost".
- **Linked content**: agent/mini/ · agent/maxi/ · based on shareAI-lab/learn-claude-code (MIT)

---

## 25. The agent loop

- **Section**: Build our own
- **Title**: The flow we're going to build
- **Narrative**:
  - This is the whole agent. Walk it once with an example: "how many Python files are here?" → the model answers with a tool_use block (stop_reason = tool_use) → the harness runs ls → appends a tool_result → sends everything again → the model now answers with text (stop_reason = end_turn) → done. `[added]` Step 1 builds the purple part, steps 2 to 4 add the orange part.
- **Visual**: Flow diagram: "You type a message" (navy pill) → "Send the whole history + system prompt + tools" → "Model answers" → navy diamond "Asks for a tool?". Yes (coral, `tool_use`) → "Run the tools, add the results to the history" → back to "Send". No (`end_turn`) → purple pill "Show the answer, wait for you". Caption: "The orange path is the agent part: the model keeps asking for tools until it has an answer. Without tools, it's a plain chat loop."

---

## 26. Step 1: a chat loop

- **Section**: Build our own
- **Title**: Step 1: a simple chat loop
- **Narrative**:
  - Live-code this from an empty file, about 10 lines. Load MODEL from .env (os.environ["MODEL_ID"] after load_dotenv()). Key insight: memory is just the list you resend. `[added]` Why the for-loop at the end: qwen3.5-9b on OpenRouter answers with a thinking block before the text block, so r.content[0].text crashes. Show a thinking block in the call viewer: the model "thinks out loud" and it all goes back into the history.
- **Visual**: The Python chat loop as one full-width code block in large type, long lines unwrapped (readable from the back of the room). `[added]` Below, one muted line: "Memory is just the list you resend."
- **Linked content**: Same loop: agent/mini/j5_00_vanilla.py · with logging and tokens: agent/maxi/j5_00_vanilla.py

---

## 27. Run it

- **Section**: Build our own
- **Title**: Run it through the proxy
- **Narrative**:
  - `[added]` Same proxy as the story, now in front of OpenRouter. .env already points ANTHROPIC_BASE_URL at http://127.0.0.1:8080/api, so J5 talks to the proxy without knowing it. Type "hi", then open the viewer: one POST per turn, the messages list grows by two each turn, and usage shows the input tokens. Compare with what Claude Code sent.
- **Visual**: `[added]` Top: the small flow Terminal → J5 → Proxy :8080 (viewer :8082) → OpenRouter (qwen/qwen3.5-9b). Middle: a navy code block with the two commands: `proxy/start.sh` (terminal 1) and `uv run --project agent python agent/mini/j5_00_vanilla.py` (terminal 2). Bottom: three items "In the viewer": One POST per turn; `messages` grows by two; `usage.input_tokens` climbs.
- **Linked content**: docs/talk-runbook.md · .env: ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api

---

## 28. J5's "hi" vs Claude Code's

- **Section**: Build our own
- **Title**: J5's "hi" vs Claude Code's "hi"
- **Narrative**:
  - `[added]` The message spec in practice. J5's whole first request fits on a slide: model, a one-sentence system prompt, one message, max_tokens. About 150 characters, against 65,741 for Claude Code. Same API, same "hi". One more difference you'll see in the viewer: J5 doesn't stream. It sends one request and gets the full JSON back when the model is done. Claude Code sets "stream": true and gets server-sent events, so text appears token by token. Streaming changes how fast it feels, not how much the model has to read.
- **Visual**: `[added]` Left: J5's full request as JSON (model, system "You are J5, a coding agent. Be brief.", messages with "hi", max_tokens). Right: two size bars: J5 148 characters (a sliver) and Claude Code 65,741 characters (full width). Below, two rows: J5 "stream: off · one response, full JSON"; Claude Code "stream: true · server-sent events, token by token".
- **Linked content**: agent/mini/j5_00_vanilla.py · proxy/captures/02_first_turn.json

---

## 29. Lab 3

- **Section**: Lab
- **Title**: Lab 3 · Chat loop
- **Narrative**:
  - `[added]` Fifteen minutes. The point: memory is the list you resend, and every turn costs more than the one before. The maxi question is a nice surprise: maxi makes several requests per turn, because calculate_tokens() sits inside log.debug(...) and runs even when debug is off. Don't spoil it: ask the room to count requests.
- **Visual**: `[added]` Lab slide: label "15 min · solo", folder `3-chat-loop`. Goal: "See that memory is the list you resend." Steps: 1 Have a three-turn conversation: tell it your name, then ask for it back. 2 Comment out the append of the assistant answer. What does it forget? 3 Note `input_tokens` for turns 1, 2 and 3. 4 (maxi) Why does one turn make several requests? Done when: you can explain why turn 3 costs more than turn 1. In the proxy: `messages` grows by two each turn.
- **Linked content**: harness-lab/3-chat-loop/README.md

---

## 30. Step 2: a tool call

- **Section**: Build our own
- **Title**: Step 2: add a tool call
- **Narrative**:
  - TOOLS is one dict: name "bash", a description, and an input_schema with a required "command" string. Test prompt: "how many Python files are in this repo, and which is the longest?" Then count the model calls in the proxy for that one question. `[added]` Small models are flaky at tool calls: if qwen refuses, switch MODEL_ID to anthropic/claude-haiku-5.5. The right column pairs the two halves: the tool_use block the model returns and the tool_result the harness sends back carry the same id; the id and the result "7" are illustrative.
- **Visual**: Left: the tool loop in a code block, large type. Right: the two-step exchange, top to bottom, with the shared `tool_use_id` highlighted in both: step 1 "The model asks" (it can only return a tool_use block): the response with `stop_reason: tool_use` and a `tool_use` block (`id: toolu_01`, name bash, command `ls *.py | wc -l`); between the steps "You run it"; step 2 "Loop until done" (results go back as a user turn): the next request's user turn with a `tool_result` block, `tool_use_id: toolu_01`, content "7". The id and the result are illustrative.
- **Linked content**: agent/mini/j5_01_bash.py · with logging: agent/maxi/j5_01_bash.py

---

## 31. Step 3: permission

- **Section**: Build our own
- **Title**: Step 3: ask before you run
- **Narrative**:
  - `[added]` The model only asks; your code runs it, on your machine. So j5_01 asks y/n before every bash command, and a "no" goes back to the model as the tool result, so it can try something else. maxi also has a substring blocklist (rm -rf, sudo, shutdown…). Ask the room to beat it: `rm -r -f`, `find . -delete`, or a Python one-liner all pass. A blocklist catches typos, not intent. Real harnesses use allow rules per tool, a sandbox, or a person.
- **Visual**: `[added]` Left: `run_bash` from j5_01 in a code block, the y/n lines highlighted. Right: a card "Why not a blocklist?" with maxi's list `["rm -rf", "sudo", "shutdown", …]` and three commands that pass it (`rm -r -f .`, `find . -delete`, `python -c "import shutil; …"`). Navy callout: "A "no" is a tool result too: the model reads it and tries something else."
- **Linked content**: agent/mini/j5_01_bash.py · agent/maxi/j5_01_bash.py (the blocklist)

---

## 32. Step 4: more tools

- **Section**: Build our own
- **Title**: Step 4: a table of tools
- **Narrative**:
  - `[added]` One bash tool can do everything, which is exactly the problem. j5_02 adds read_file, write_file and edit_file. Two pieces: TOOLS is what the model sees (name, description, schema), TOOL_HANDLERS maps each name to a Python function. The model's input becomes the function's keyword arguments, and errors go back to the model as text. safe_path keeps file tools inside the working folder. Note that bash can still read ../.env: lab 4 lets you try.
- **Visual**: `[added]` Left: code block with `TOOL_HANDLERS = {"bash": …, "read_file": …, "write_file": …, "edit_file": …}` and `run_tool(block)` calling `TOOL_HANDLERS[block.name](**block.input)`. Right: code block with `safe_path(p)` (resolve, refuse if outside WORKDIR), and two small cards: TOOLS (what the model sees: name, description, schema) and TOOL_HANDLERS (what your code runs).
- **Linked content**: agent/mini/j5_02_tools.py · based on learn-claude-code s02

---

## 33. Lab 4

- **Section**: Lab
- **Title**: Lab 4 · Add a tool, then break it
- **Narrative**:
  - `[added]` Twenty-five minutes, the main lab. First make it work: a fake get_weather(city) that returns a fixed string is enough. Count the calls for the umbrella question in the proxy (usually two: one tool_use, one answer). Then break it, and watch how the model reacts to each failure. Most interesting: the lying tool (does the model believe it?) and ../.env (read_file refuses, but does the model reach for bash?).
- **Visual**: `[added]` Lab slide: label "25 min · solo", folder `4-add-a-tool`. Goal: "Add a tool, then see how the loop fails." Steps: 1 Copy `agent/mini/j5_02_tools.py` to `4-add-a-tool/my_agent.py`. 2 Add a fake `get_weather(city)` to TOOLS and TOOL_HANDLERS. 3 Ask "Do I need an umbrella in Ghent?" and count the calls. 4 Break it three ways: a wrong `tool_use_id`, a tool that lies, read `../.env` via bash after read_file refuses, a tool that always says "try again", or answer n. Done when: you've seen three different failures. In the proxy: the tool_use / tool_result pairs and the error texts.
- **Linked content**: harness-lab/4-add-a-tool/README.md

---

## 34. Lab 5

- **Section**: Lab
- **Title**: Lab 5 · Tool descriptions
- **Narrative**:
  - `[added]` Fifteen minutes. The model picks tools by their descriptions, so descriptions are code. Score five questions with vague descriptions, then rewrite only the descriptions and score again. Expected answers: umbrella in Ghent now → get_weather; rain in Leuven this weekend → get_forecast; what's in README.md → read_file, not bash cat; weather in Ghent and Brussels → get_weather twice; capital of Belgium → no tool. Stretch: try other MODEL_IDs; the weak models show the difference best.
- **Visual**: `[added]` Lab slide: label "15 min · solo", folder `5-tool-descriptions`. Goal: "Make the model pick the right tool, without changing code." Steps: 1 Run `starter.py`: `get_weather` and an overlapping `get_forecast(city, days)`, both described as "Gets weather." 2 Score five questions (table on the right: Umbrella in Ghent now? → get_weather; Rain in Leuven this weekend? → get_forecast; What's in README.md? → read_file; Weather in Ghent and Brussels? → get_weather ×2; Capital of Belgium? → no tool). 3 Rewrite only the descriptions. 4 Score again. Stretch: other MODEL_IDs. Done when: the score went up without changing code. In the proxy: the `tools` list the model sees.
- **Linked content**: harness-lab/5-tool-descriptions/README.md

---

## 35. Takeaways

- **Section**: Wrap-up
- **Title**: Three answers
- **Narrative**:
  - `[added]` Back to the train. 01: it was slow because Claude Code sends about 16k tokens before "hi", and a 9B laptop model has to read all of it first. 02: what goes over the wire is everything, every turn: system prompt, tool definitions, reminders and the whole history; 94% of a "hi" was the harness's own. 03: your own agent is a short loop; everything else (permissions, tool tables, context) builds on it. Then the stretch lab and the closing slide.
- **Visual**: `[added]` Three numbered cards, the question as card title and the answer in purple, the third card navy:
  - 01 · Why was it slow? ~16k tokens before "hi". A 9B laptop model reads all of it before it writes a word.
  - 02 · What goes over the wire? Everything, every turn. System prompt, tools, reminders and the whole history: 94% of a "hi" was the harness's own.
  - 03 · How do you build your own? A short loop. Call the model, run the tools it asks for, send the results back. Everything else builds on that.
- **Linked content**: The proxy, J5 and all labs: harness-lab/ in github.com/datamindedacademy/agentic-ai-foundations

---

## 36. Lab 6 and take-home

- **Section**: Lab
- **Title**: Lab 6 · Stretch, and go further
- **Narrative**:
  - `[added]` Pick one from the menu, or bring your own idea. Every coding agent (Claude Code, Codex, Cursor's agent) is a loop, tools, permissions and context management, plus product polish. Pitch a personal project: an agent over your own notes, your calendar, or your data warehouse. For at home: learn-claude-code has 17 lessons that go further (subagents, todo lists, skills, MCP).
- **Visual**: `[added]` Lab slide header: label "open · solo or pairs", folder `6-stretch`. Four cards in a 2×2 grid: Your own data (a `query_sql` tool over DuckDB), Context budget (a `/compact` command that summarises the history), Permission policy (rules instead of y/n: allow, ask, deny per tool), Jev router (a decision model picks the tool, see the extras). Below, one take-home line: "At home: learn-claude-code, 17 lessons: subagents, todo lists, skills, MCP."
- **Linked content**: harness-lab/6-stretch/README.md · github.com/shareAI-lab/learn-claude-code (17 lessons)

---

## 37. Thank you

- **Type**: End
- **Title**: Thank you! Go build one.
- **Narrative**:
  - `[added]` Thank everyone who demoed. Remind people the repo stays up and the labs work at home with any OpenRouter key, or with LM Studio on a train; the workshop keys stop working after the session. Then the feedback form.
- **Visual**: End slide. White mono pill: "agentic-ai-foundations/harness-lab". Line: "Thanks for hacking along · Jonny Daenen · Dataminded".
- **TODO**: Add the feedback link (Menti or form) for the Academy session.

---

## 38. Extra: pick a model

- **Section**: Extras
- **Title**: One key, five models
- **Narrative**:
  - `[added]` Five minutes, and nobody codes until everyone has a model answering. Quick check: run j5_00 and say hi. Each workshop key has a small budget, only works with the five workshop models, and is switched off after the session. Proxy: proxy/start.sh points at https://openrouter.ai, and ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api (note the /api). Bonus for the curious: typesafe/jev-1.14, a decision model that picks a tool instead of writing text (later in the extras).
- **Visual**: `[added]` Left: the three `.env` lines in a navy code block (ANTHROPIC_BASE_URL with /api, ANTHROPIC_API_KEY, MODEL_ID). Right: a table of the five workshop models with why to pick them: qwen/qwen3.5-9b (default, small and cheap), anthropic/claude-haiku-5.5 (compare with a Claude model), google/gemma-4-26b-a4b-it (a mid-size open model), mistralai/ministral-3b-2512 (a weak model: watch it get tool calls wrong), deepseek/deepseek-v4.1-flash (a strong open-weights model).
- **Linked content**: `[added]` cp .env.example .env · docs/openrouter.md

---

## 39. Extra: workshop keys

- **Section**: Extras
- **Title**: Rules for the workshop keys
- **Narrative**:
  - `[added]` Hand out a card to everyone. Rule 4 is the real lesson: a remote model means your prompt leaves your laptop. If a key leaks (e.g. pushed to GitHub): uv run tools/openrouter_keys.py list to find it, then disable it in the OpenRouter dashboard; out of credit: hand out a spare card. Guardrails already block other models and cap every key at a small budget.
- **Visual**: Left: the key card picture, tilted. Right: five numbered rules: 1 One card, one person (don't share, post or commit the key: no repos, Slack or screenshots). 2 Workshop exercises only (no bulk scripts or load tests, and don't try to get around the limits). 3 Play by the providers' rules (OpenRouter's terms and the model makers' usage policies apply: nothing illegal, harmful or abusive, no jailbreaks). 4 Someone else's servers (no company code, personal data or secrets in your prompts). 5 `[added]` A small budget, switched off after the session (lost the card, key leaked or out of credit? Tell us).
- **Linked content**: `[added]` Keys work only with the workshop models (docs/openrouter.md) · switched off after the session · the card shown is an example
- **TODO**: Image missing: the workshop key card (QR code, the three .env lines, an example key, Dataminded logo). Make an Academy version of the card and replace the placeholder. Confirm the budget per key for the Academy (the meetup used $1).

---

## 40. Extra: what Jev is

- **Section**: Extras
- **Title**: A model that picks instead of writes
- **Narrative**:
  - Jev is TypeSafe's "System One" model: a structured decision model, not a text model. Sending it to /v1/messages gives a clear error pointing to /api/alpha/decisions. The example was tested on a workshop key: read_file at 98%, about $0.000014. Other question types: "noul" (yes/no), "score" (pick on a scale). For the labs: a two-model harness where Jev routes (which tool? done yet?) and qwen or Haiku writes the text. `[added]` It's one of the lab 6 options, not part of the core labs.
- **Visual**: Left: the curl call to openrouter.ai/api/alpha/decisions asking which tool to call for "What is in README.md?", and the result line (→ "choice": "read_file" · bash 0.01 · read_file 0.98 · answer 0.01). Right: three bar items: It doesn't chat (it answers typed questions: yes/no, pick one, a score, with a probability per option), Its own endpoint (not the Messages API, so J5 can't use it as is), Challenge (let Jev pick the tool, and a bigger model write the answer).
- **Linked content**: `[added]` Works with your workshop key · $0.04 per million input tokens · typesafe/jev-1.14 on OpenRouter
- **TODO**: `[verify]` The meetup pointed to "docs/remote-model.md → Optional: typesafe/jev-1.14"; docs/openrouter.md in this repo has no Jev section yet.

---

## 41. Extra: Jev, how it works

- **Section**: Extras
- **Title**: Jev: questions in, probabilities out
- **Narrative**:
  - `[added]` Same idea as the LLM slide (21), but you choose the options. You send one state (the situation: the conversation so far, as text) and one or more typed questions. The possible answers live in the questions, not in the state: a choice question lists its options in criteria (here yes_no and open), a noul question is always yes/no. Types: choice (pick one of your options), noul (yes/no, returns the probability of yes) and score. Jev returns a probability per option, plus a confidence for choices, and no text. All questions in one call share the same state, so asking two costs barely more than one. Measured: about 370 input tokens per call (the questions carry overhead), about $0.000015. Real output for "Is 91 a prime number?": route yes_no 1.00, answer 0.05 = "no".
- **Visual**: Diagram: "state" card (User: Is 91 a prime number?) and "questions" card (route · choice: yes_no / open; answer · noul: yes / no) → navy "Jev, one call, all questions" → "answers" card with bars (route: yes_no 1.00, open 0.00; answer: yes 0.05). Caption: "No text comes back: a number per option, ready for an if."

---

## 42. Extra: Jev, one real call

- **Section**: Extras
- **Title**: One real Jev call, as JSON
- **Narrative**:
  - `[added]` A real request, with the instructions shortened to fit the slide, and the response it got. Two questions about one state in one call. The route question is a choice: its criteria are the options Jev may pick, each with a short description that tells Jev what the option means. The answer question is a noul: Jev returns the probability that the answer is yes. A router would then check: route yes_no with confidence ≥ 0.8, and the answer at least 0.8 one way or the other (0.05 → 95% sure of no) → phrase it; otherwise → the agent loop.
- **Visual**: Two code blocks side by side: Request (POST /api/alpha/decisions, model typesafe/jev-1.14, state, questions route and answer) and Response (≈ $0.000015: answers with probabilities and confidence, usage 364 in / 50 out). Caption: "state = the situation · criteria = the options you allow · noul = probability of yes: 0.05 → "no", 95% sure".
- **TODO**: The meetup's `j5_03_jev.py` router is not in `harness-lab/agent/`. Port it for lab 6, or leave the router as a build-it-yourself option?

---

## 43. The labs

- **Section**: Reference
- **Title**: Six labs, one idea each
- **Narrative**:
  - `[added]` Reference slide at the end of the deck, for people continuing at home. 1 to 5 follow the talk, one lab per step; 6 is the open menu. Everyone works at their own pace. Stuck? The solution to each step is the matching file in agent/mini/ and agent/maxi/.
- **Visual**: `[added]` Six rows with the lab number, name, what you learn and the time; lab 4 highlighted in navy: 1 Setup check (your own call, visible in the proxy; 10 min), 2 Inspect traffic (every part of Claude Code's request; 15 min), 3 Chat loop (memory is the list you resend; 15 min), 4 Add a tool, then break it (the tool loop and how it fails; 25 min), 5 Tool descriptions (descriptions decide which tool gets picked; 15 min), 6 Stretch (your own data, compaction, permissions, a router; open). Below, how to start: "Everything is in harness-lab/ in github.com/datamindedacademy/agentic-ai-foundations" and a code block with the two terminals: `proxy/start.sh` and `uv run --project agent python agent/mini/j5_00_vanilla.py`.
- **Linked content**: Repo: github.com/datamindedacademy/agentic-ai-foundations · J5 and the labs build on github.com/shareAI-lab/learn-claude-code (MIT)

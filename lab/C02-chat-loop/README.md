# C02: The model has no memory (10 min, easy)

## Goal

See that the model has no memory: the harness keeps the history and resends all of it on every turn.

## Steps

1. Proxy running in terminal 1, viewer open at <http://127.0.0.1:8082>. Open [`starter.py`](starter.py) in your editor: the chat-only J5 (v0), about 20 lines, with a TODO for step 4.
2. Run it and have a three-turn conversation:
   ```bash
   uv run --project agent python C02-chat-loop/starter.py
   ```
   1. `Hi, my name is <your name>.`
   2. `What is the capital of Belgium?`
   3. `What is my name?`
3. Fill in the table from `usage` in the viewer. Turn 1 should look like your `hi` from C01.

   | Turn | input_tokens | output_tokens |
   |---|---|---|
   | 1 | | |
   | 2 | | |
   | 3 | | |
4. **Amnesia.** Quit (Ctrl-C). At the TODO in `starter.py`, comment out the line that appends the assistant answer to `history`:
   ```python
   # history.append({"role": "assistant", "content": response.content})
   ```
5. Run it again. Tell it your name, ask one more question, then ask `What did you just say?` and `What is my name?`.
6. **More experiments** (optional). Undo step 4 first, then try one at a time:
   - Remove `system=SYSTEM` from the call. Ask `Who are you?` What changes?
   - Keep your own messages out of `history`: send `history + [your message]` to the model, but only store the answer. Ask a follow-up question. What does the model still know? (Look at the viewer: the assistant answers now follow each other.)
7. (maxi, if you have time) Run [`agent/maxi/j5_00_vanilla.py`](../agent/maxi/j5_00_vanilla.py), tick **show count_tokens & other calls** in the viewer, and send one message. Count the requests for that one turn.

## Questions

1. In step 2, how does the model know your name on turn 3?
2. In step 5, what does it forget, and what does it still know? Why?
3. Why does `input_tokens` grow even though your messages are short?
4. (step 6) What does the model know without the system prompt, and without your earlier messages?
5. (maxi) One turn makes more than one request. Which line in `agent/maxi/j5_00_vanilla.py` causes the extra ones? *Hint: when does Python evaluate the arguments of `log.debug(...)`?*

## What to look for in the proxy

- `messages` on turn 3: your first two messages and both answers are in there again.
- The `new` marker: only the last user message is new on each call.
- After step 4: `messages` holds only your own messages, one after the other, no assistant answers.

## Done when

You can explain why turn 3 costs more than turn 1.

Not working? See [troubleshooting](../README.md#troubleshooting).

<details><summary>Solution</summary>

1. It doesn't remember anything. Your name is in `messages` on turn 3, because `history` holds the whole conversation and goes along with every call (`messages=history`).
2. It forgets its own answers ("what did you just say?" fails, or it makes something up), but it still knows your name: your messages are still appended to `history`, its answers are not. The model only knows what is in the request.
3. The model is stateless. Every turn resends the system prompt plus the full history, so turn 3 contains turns 1 and 2 as well. Cost grows with the conversation, not with your message.
4. Without the system prompt it no longer knows it's J5 and answers like a generic assistant, usually longer: the "Be brief." is gone too. Without your earlier messages it only sees its own answers and your latest question, so it loses the thread. (The API merges consecutive messages with the same role into one turn, so the old answers arrive as one long assistant turn.) The model knows exactly what is in the request, nothing more.
5. Line 136: `log.debug("estimated tokens: %s", calculate_tokens(messages))`. Python evaluates `calculate_tokens(messages)` before `log.debug` checks the log level, so it runs even when debug is off. `calculate_tokens` makes two `count_tokens` calls. OpenRouter has no `count_tokens` endpoint, so they show as **404**; J5 catches the error and moves on. One turn = 2 `count_tokens` calls + 1 `messages` call. Fix: `if log.isEnabledFor(logging.DEBUG): ...` or drop the call.

</details>

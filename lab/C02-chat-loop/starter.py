"""Exercise 2: the chat loop (J5 v0).

Run from lab/:
    uv run --project agent python C02-chat-loop/starter.py
"""
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()  # reads ANTHROPIC_BASE_URL and ANTHROPIC_API_KEY
MODEL = os.environ["MODEL_ID"]
SYSTEM = "You are J5, a coding agent. Be brief."

history = []  # the whole conversation, sent on every turn
while True:
    history.append({"role": "user", "content": input(">> ")})
    # TODO (step 6, optional): remove system=SYSTEM and ask "Who are you?"
    response = client.messages.create(model=MODEL, system=SYSTEM, messages=history, max_tokens=8000)
    # TODO (step 4, amnesia): comment out the next line, run again, and see what the model forgets.
    history.append({"role": "assistant", "content": response.content})
    for block in response.content:
        if block.type == "text":
            print(block.text)

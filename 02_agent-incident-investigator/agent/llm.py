import os

import anthropic

SYSTEM = (
    "You investigate production incidents. Gather evidence with tools before "
    "concluding. State the root cause, the evidence and the proposed fix."
)


def call_model(messages, specs):
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    return client.messages.create(
        model=os.getenv("MODEL_ID", "claude-haiku-5-5"),
        max_tokens=2000, 
        system=SYSTEM, 
        tools=specs, 
        messages=messages
    )

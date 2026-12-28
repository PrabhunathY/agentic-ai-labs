"""Minimal agent without a framework. Run: uv run agent.py"""
import json
import os

import anthropic
from dotenv import load_dotenv


def get_metrics(service):
    return {"service": service, "5xx_rate": "12%", "since": "10:05"}


def search_logs(service):
    return {"logs": ["10:05 ERROR KeyError: 'DB_HOST'",
                     "10:06 ERROR database connection failed"]}


def list_deployments(service):
    return {"deployments": [{"version": "v42", "time": "10:03",
                             "change": "config refactor", "previous": "v41"}]}


TOOLS = {f.__name__: f for f in (get_metrics, search_logs, list_deployments)}
SPECS = [{
    "name": name,
    "description": name.replace("_", " ") + " for a service",
    "input_schema": {"type": "object",
                     "properties": {"service": {"type": "string"}},
                     "required": ["service"]},
} for name in TOOLS]

SYSTEM = ("You investigate production incidents. Gather evidence with tools, "
          "then state the root cause, evidence and proposed fix.")


def run(client, task):
    messages = [{"role": "user", "content": task}]
    for _ in range(8):
        res = client.messages.create(
            model=os.getenv("MODEL_ID", "claude-haiku-5-5"), max_tokens=2000,
            system=SYSTEM, tools=SPECS, messages=messages)
        messages.append({"role": "assistant", "content": res.content})

        if res.stop_reason != "tool_use":
            text = "".join(b.text for b in res.content if b.type == "text")
            if res.stop_reason == "max_tokens":
                text += "\n[cut off at max_tokens]"
            return text

        results = []
        for b in res.content:
            if b.type == "tool_use":
                print("TOOL:", b.name, b.input)
                try:
                    output, failed = json.dumps(TOOLS[b.name](**b.input)), False
                except Exception as e:
                    output, failed = f"{type(e).__name__}: {e}", True
                results.append({"type": "tool_result", "tool_use_id": b.id,
                                "content": output, "is_error": failed})
        messages.append({"role": "user", "content": results})
    return "Stopped: step limit reached."


if __name__ == "__main__":
    load_dotenv()
    print(run(anthropic.Anthropic(), "Why is payment-api failing?"))

import json

from .tools import NEEDS_APPROVAL, SPECS, TOOLS


def run_tool(name, args, approve):
    if name in NEEDS_APPROVAL and not approve(name, args):
        return "The user rejected this action.", True
    try:
        return json.dumps(TOOLS[name](**args)), False
    except Exception as e:  # send errors back so the model can recover
        return f"{type(e).__name__}: {e}", True


def run_agent(task, call_model, approve, max_steps=8, log=lambda event: None):
    messages = [{"role": "user", "content": task}]
    for _ in range(max_steps):
        res = call_model(messages, SPECS)
        messages.append({"role": "assistant", "content": res.content})
        log({"type": "model", "stop_reason": res.stop_reason})
        if res.stop_reason == "max_tokens":
            return "Stopped: reply was cut off at max_tokens."
        if res.stop_reason != "tool_use":
            return "".join(b.text for b in res.content if b.type == "text")
        results = []
        for b in res.content:
            if b.type == "tool_use":
                print("TOOL:", b.name, b.input)
                output, failed = run_tool(b.name, b.input, approve)
                print("  ->", output)
                log({"type": "tool", "name": b.name, "input": b.input,
                     "output": output, "failed": failed})
                results.append({"type": "tool_result", "tool_use_id": b.id,
                                "content": output, "is_error": failed})
        messages.append({"role": "user", "content": results})
    return "Stopped: step limit reached."

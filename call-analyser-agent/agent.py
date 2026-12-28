import json
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

def get_metrics(service):
    return {"service": service, "5xx_rate": "12%", "since": "10:05"}

TOOLS = {"get_metrics": get_metrics}
SPECS = [{
    "name": "get_metrics",
    "description": "Get current error metrics for a service",
    "input_schema": {"type": "object",
                     "properties": {"service": {"type": "string"}},
                     "required": ["service"]},
}]

messages = [{"role": "user", "content": "Why is payment-api failing?"}]

for step in range(8):
    res = client.messages.create(model="claude-haiku-5-5", max_tokens=2000,
                                 tools=SPECS, messages=messages)
    messages.append({"role": "assistant", "content": res.content})

    if res.stop_reason != "tool_use":
        print("".join(b.text for b in res.content if b.type == "text"))
        break

    results = []
    for b in res.content:
        if b.type == "tool_use":
            print("TOOL:", b.name, b.input)
            output = TOOLS[b.name](**b.input)
            results.append({"type": "tool_result", "tool_use_id": b.id,
                            "content": json.dumps(output)})
    messages.append({"role": "user", "content": results})
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = json.loads((ROOT / "data" / "incidents.json").read_text())
MEMORY = ROOT / "data" / "memory.json"


def get_metrics(service):
    return DATA[service]["metrics"]


def search_logs(service):
    return DATA[service]["logs"]


def list_deployments(service):
    return DATA[service]["deployments"]


def rollback(service, version):
    return f"(mock) {service} rolled back to {version}"


def read_runbook():
    return (ROOT / "data" / "runbook.md").read_text()


def _memory():
    return json.loads(MEMORY.read_text()) if MEMORY.exists() else []


def search_past_incidents(service):
    return [m for m in _memory() if m["service"] == service]


def remember(service, finding):
    MEMORY.write_text(json.dumps(_memory() + [{"service": service, "finding": finding}], indent=2))


def _spec(name, description, *params):
    return {"name": name, "description": description, "input_schema": {
        "type": "object",
        "properties": {p: {"type": "string"} for p in params},
        "required": list(params)}}


TOOLS = {f.__name__: f for f in (get_metrics, search_logs, list_deployments, rollback,
                              read_runbook, search_past_incidents)}
NEEDS_APPROVAL = {"rollback"}
SPECS = [
    _spec("get_metrics", "Current error metrics for a service", "service"),
    _spec("search_logs", "Recent error logs for a service", "service"),
    _spec("list_deployments", "Recent deployments for a service", "service"),
    _spec("rollback", "Roll a service back to an earlier version", "service", "version"),
    _spec("read_runbook", "Recommended actions for common failures"),
    _spec("search_past_incidents", "Past findings for a service (may be wrong)", "service"),
]

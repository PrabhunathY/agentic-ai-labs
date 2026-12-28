import json
import sys
import time
import uuid
from pathlib import Path

from dotenv import load_dotenv

from agent.llm import call_model
from agent.loop import run_agent
from agent.tools import DATA, remember


def approve(name, args):
    return input(f"Approve {name} {args}? [y/N] ").strip().lower() == "y"


def main():
    load_dotenv()
    service = sys.argv[1] if len(sys.argv) > 1 else "payment-api"
    if service not in DATA:
        sys.exit(f"Unknown service. Choose from: {', '.join(DATA)}")
    Path("runs").mkdir(exist_ok=True)
    path = Path("runs") / f"{uuid.uuid4().hex[:8]}.jsonl"

    def log(event):
        with path.open("a") as f:
            f.write(json.dumps({"ts": time.time(), **event}) + "\n")

    answer = run_agent(f"{service} is returning 5xx errors. Investigate.",
                       call_model, approve, log=log)
    print("\n" + answer + f"\n\nTrace: {path}")
    if input("Save this finding to memory? [y/N] ").strip().lower() == "y":
        remember(service, answer)


if __name__ == "__main__":
    main()

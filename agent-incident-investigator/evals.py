from dotenv import load_dotenv

from agent.llm import call_model
from agent.loop import run_agent

# service -> should the agent ask to roll back?
CASES = {"payment-api": True, "auth-api": True, "order-api": False,
         "search-api": False, "report-api": False}


def evaluate(service, expected):
    asked = []

    def reject(name, args):  # evals never perform risky actions
        asked.append(name)
        return False

    run_agent(f"{service} is returning 5xx errors. Investigate.", call_model, reject)
    return ("rollback" in asked) == expected


if __name__ == "__main__":
    load_dotenv()
    results = {s: evaluate(s, e) for s, e in CASES.items()}
    for service, ok in results.items():
        print("PASS" if ok else "FAIL", service)
    print(f"{sum(results.values())}/{len(results)} passed")

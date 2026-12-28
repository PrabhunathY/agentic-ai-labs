# Incident investigator (no framework)

## Setup
Add `ANTHROPIC_API_KEY` to the `.env` file at the repo root, then run:

```bash
uv sync
```

## Run
```bash
uv run python -m unittest discover -s tests -t .   # no API calls
uv run main.py                                     # payment-api
uv run main.py auth-api
uv run evals.py                                    # calls the API
```
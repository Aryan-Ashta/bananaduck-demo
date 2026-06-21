# bananaduck-demo

A tiny demo FastAPI service used as a fixture for evaluating LLM-based code review.

Each open PR in this repository introduces a single, intentional architectural
flaw. The flaws are designed to be obvious from the diff and map to one
well-defined concept (concurrency, heuristics, or error handling).

## Layout

```
app/
  main.py        FastAPI entrypoint
  analytics.py   User analytics aggregation
  prompts.py     Prompt building
  config.py      Runtime configuration
tests/
  test_smoke.py  Health endpoint smoke test
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then `GET /health` should return `{"status": "ok"}`.
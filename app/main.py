"""FastAPI application entrypoint."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.analytics import get_user_analytics
from app.config import load_settings
from app.prompts import build_prompt, estimate_tokens


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = load_settings()
    # Sentry init would happen here if settings.sentry_dsn were set.
    # For now we just log that we booted.
    print(f"boot: log_level={settings.log_level} sentry={'on' if settings.sentry_dsn else 'off'}")
    yield


app = FastAPI(title="bananaduck-demo", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/users/{user_id}/analytics")
def user_analytics(user_id: str) -> dict:
    return get_user_analytics(user_id)


@app.post("/prompts/build")
def prompt_build(messages: list[str]) -> dict:
    return {"prompt": build_prompt(messages)}


@app.post("/prompts/estimate")
def prompt_estimate(messages: list[str]) -> dict:
    prompt = build_prompt(messages)
    return {"tokens_estimated": estimate_tokens(prompt)}
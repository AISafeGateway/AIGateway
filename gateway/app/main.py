"""AI Firewall gateway (minimal FastAPI skeleton + OpenAI-compatible proxy).

Scope today: FastAPI + uvicorn in Docker; `/health`; proxy `/v1/chat/completions`
to a local Ollama model (`llama3.2:3b` by default). No database, no detection
layers, no secrets yet.
"""

import os

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

app = FastAPI(title="AI Firewall", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness probe for Docker / uvicorn."""
    return {"status": "ok"}


@app.post("/v1/chat/completions")
async def chat_completions(request: Request) -> JSONResponse:
    """OpenAI-compatible endpoint proxied to Ollama `/v1/chat/completions`."""
    try:
        body = await request.json()
    except Exception:
        body = {}

    if not isinstance(body, dict):
        body = {}

    body.setdefault("model", OLLAMA_MODEL)
    url = f"{OLLAMA_HOST}/v1/chat/completions"

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            resp = await client.post(url, json=body)
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not reach Ollama at {OLLAMA_HOST}: {exc}",
        )

    try:
        content = resp.json()
    except ValueError:
        content = {"raw": resp.text}

    return JSONResponse(status_code=resp.status_code, content=content)

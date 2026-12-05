import os
import httpx
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

MODEL = os.getenv("MODEL")
OLLAMA_URL = os.getenv("OLLAMA_URL")

if not MODEL:
    raise RuntimeError("No model provided in .env")
elif not OLLAMA_URL:
    raise RuntimeError("No URL provided in .env")
else:
    app = FastAPI()

    class PromptMessage(BaseModel):
        role: str
        content: str

    class PromptModel(BaseModel):
        model: str
        messages: list[PromptMessage]

        class Config:
            extra = "allow"

    @app.get("/health")
    def health():
        return {"status": "ok"}


    @app.post("/v1/chat/completions")
    def generate(datos: PromptModel):
        cuerpo = datos.model_dump()
        cuerpo["model"] = MODEL
        try:
            response = httpx.post(OLLAMA_URL+"/v1/chat/completions", json=cuerpo, timeout=60)
        except httpx.ConnectError as e:
            raise HTTPException(status_code=503, detail="Server unavailable")
        except httpx.ReadTimeout as e:
            raise HTTPException(status_code=504, detail="Gateway timed out")
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Ollama error: {response.status_code} - {response.text}")
            raise HTTPException(status_code=502, detail="Model not available" if response.status_code == 404 else "Upstream error")
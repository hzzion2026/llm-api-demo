"""
Unified LLM API Router — OpenAI / Anthropic / Groq
"""

import os
import asyncio
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import AsyncOpenAI
from anthropic import AsyncAnthropic

app = FastAPI(title="LLM API Demo")

# ── Models ──────────────────────────────────────────────

class ChatRequest(BaseModel):
    provider: str  # "openai", "anthropic", "groq"
    model: str
    prompt: str
    max_tokens: int = 1024
    temperature: float = 0.7

class ChatResponse(BaseModel):
    provider: str
    model: str
    content: str
    usage: dict

class ModelInfo(BaseModel):
    provider: str
    models: list[str]

# ── Provider config ─────────────────────────────────────

PROVIDERS = {
    "openai": {
        "client": lambda: AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY")),
        "models": ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"],
    },
    "anthropic": {
        "client": lambda: AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY")),
        "models": ["claude-sonnet-4-20250514", "claude-haiku-3-5-20241022"],
    },
    "groq": {
        "client": lambda: AsyncOpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        ),
        "models": ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"],
    },
}

# ── Routes ──────────────────────────────────────────────

@app.get("/health")
async def health():
    return {"status": "ok", "providers": list(PROVIDERS.keys())}

@app.get("/models")
async def list_models():
    return [
        ModelInfo(provider=p, models=info["models"])
        for p, info in PROVIDERS.items()
    ]

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    provider_cfg = PROVIDERS.get(req.provider)
    if not provider_cfg:
        raise HTTPException(400, f"Unknown provider: {req.provider}")
    if req.model not in provider_cfg["models"]:
        raise HTTPException(400, f"Model {req.model} not available for {req.provider}")

    client = provider_cfg["client"]()
    messages = [{"role": "user", "content": req.prompt}]

    try:
        if req.provider == "anthropic":
            resp = await client.messages.create(
                model=req.model,
                max_tokens=req.max_tokens,
                temperature=req.temperature,
                messages=messages,
            )
            content = resp.content[0].text if resp.content else ""
            usage = {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens}
        else:
            resp = await client.chat.completions.create(
                model=req.model,
                max_tokens=req.max_tokens,
                temperature=req.temperature,
                messages=messages,
            )
            content = resp.choices[0].message.content or ""
            usage = {"prompt_tokens": resp.usage.prompt_tokens, "completion_tokens": resp.usage.completion_tokens}

        return ChatResponse(provider=req.provider, model=req.model, content=content, usage=usage)

    except Exception as e:
        raise HTTPException(502, f"{req.provider} API error: {str(e)}")

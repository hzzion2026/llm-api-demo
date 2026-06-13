# LLM API Integration Demo

A FastAPI service that provides a unified interface to multiple LLM providers (OpenAI, Anthropic, Groq). Built for production with async support, rate limiting, and structured outputs.

## Features

- **Multi-provider support:** OpenAI GPT-4, Anthropic Claude, Groq Llama
- **Unified response format** across all providers
- **Async streaming** support
- **Rate limiting** and retry logic
- **Structured JSON mode** for reliable parsing
- **Docker Compose** setup
- Test suite

## Quick Start

```bash
docker-compose up --build
```

## API

- `POST /chat` — Send a prompt to any supported LLM
- `GET /models` — List available models
- `GET /health` — Health check

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI (Python) |
| LLM SDKs | OpenAI, Anthropic, Groq |
| Async | asyncio + httpx |
| Validation | Pydantic v2 |
| Testing | pytest |
| Container | Docker |

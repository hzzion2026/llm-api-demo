# Multi-LLM API Router

A lightweight unified API gateway that provides a consistent interface to multiple Large Language Model providers - OpenAI (GPT-4o), Anthropic (Claude), and Groq (Llama).

## Project Overview

| Attribute | Detail |
|-----------|--------|
| Type | AI/LLM API Gateway |
| Providers | OpenAI, Anthropic, Groq |
| Auth | Environment-variable API keys |
| Deployment | Docker or native Python |

## Technical Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI (Python 3.11) |
| LLM SDKs | openai, anthropic, httpx |
| Validation | Pydantic v2 |
| Container | Docker |

## Key Features

- Provider-agnostic POST /chat endpoint routes to any provider
- GET /models lists available models per provider
- Factory pattern for clean provider configuration
- Async streaming with proper error handling
- Environment-variable based API key management

## Quick Start

```bash
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

---
*Portfolio & case studies: [hzzion2026.github.io/portfolio](https://hzzion2026.github.io/portfolio/)*

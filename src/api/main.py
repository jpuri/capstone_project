"""api/main.py - api endpoints.

Run with:
    uvicorn src.api.main:app --reload --port 8000

Hit with curl:
    curl -X POST http://localhost:8000/ask \
         -H "Content-Type: application/json" \
         -d '{"text": "What is RAG?"}'
"""

import sys, asyncio

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from model import Answer, Question
from pipeline import ask_llm
from utils import get_logger

log = get_logger()

app = FastAPI(
    title="Capstone Project API", description="Wraps the W4 pipeline.", version="1.0.0"
)


@app.get("/docs", include_in_schema=False)
async def swagget_ui_html():
    return get_swagger_ui_html(
        openapi_url="openapi.json", title="Capstone Project API — Swagger UI"
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


async def stream_answer(question: Question):
    pipeline_a = await ask_llm(question)
    for word in pipeline_a.text.split(" "):
        yield word + " "
        await asyncio.sleep(0.05)


@app.post("/ask")
async def ask(q: Question):
    log.info("ask  question=%r", q.text[:80])
    return StreamingResponse(stream_answer(q), media_type="text/plain")

    # curl -X POST http://localhost:8000/ask \
    #      -H "Content-Type: application/json" \
    #      -d '{"text": "What is RAG?"}'

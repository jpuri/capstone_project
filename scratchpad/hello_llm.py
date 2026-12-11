import json, os, sys, time, asyncio

from typing import Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError

import wk02_helpers as h

load_dotenv()

MODEL="gpt-4o-mini"

class User(BaseModel):
    name: str
    age: int
    email: Optional[str] = None

us = User(name="Asha", age=29)
print(us)
print(us.model_dump())

us2 = User(name="Bo", age="30")
print(us2.age)
print(type(us2.age).__name__)

try:
    User(name="Asha", age="not a number")
except ValidationError as erc:
    for e in erc.errors():
        print(e["msg"])

class ExpectedAnswer(BaseModel):
    summary: str
    confidence: float
    sources: list[str]

replies = {
    "A well formed": '{"summary": "RAG grounds answers in retrieved text.", "confidence": 0.9, "sources": ["doc1"]}',
    "B wrong type ": '{"summary": "RAG grounds answers in retrieved text.", "confidence": "high", "sources": ["doc1"]}',
    "C missing    ": '{"summary": "RAG grounds answers in retrieved text.", "confidence": 0.9}'
}

for name, raw in replies.items():
    try:
        parsed = ExpectedAnswer.model_validate_json(raw)
        print(f"{name}: ok · confidence={parsed.confidence} · sources={parsed.sources}")
    except ValidationError as exc:
        e = exc.errors()[0]
        print(f"{name}: {e['loc'][0]} · {e['type']} · input={e['input']!r}")

async def async_await_demo():
    questions = h.DEMO_QUESTIONS[:10]

    t0 = time.perf_counter()
    for q in questions:
        h.fake_ask_llm_sync(q, latency=0.5)
    sync_s = time.perf_counter() - t0

    t0 = time.perf_counter()
    await asyncio.gather(*(h.fake_ask_llm(q, latency=0.5) for q in questions))
    async_s = time.perf_counter() - t0

    print(f"sync: {sync_s}")
    print(f"async: {async_s}")

asyncio.run(async_await_demo())

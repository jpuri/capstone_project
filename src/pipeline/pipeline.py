import os, sys, asyncio
import httpx

from openai import AsyncOpenAI

from models import Answer, Question
from settings import settings
from logging_config import get_logger

log = get_logger()

_client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    http_client=httpx.AsyncClient(verify=False),
)


async def ask_llm(question: Question) -> Answer:
    resp = await _client.chat.completions.create(
        model=settings.model, messages=[{"role": "user", "content": question.text}]
    )
    ans = Answer(question=question.text, text=resp.choices[0].message.content)
    log.info(f"Question asked: {question.text[:40]}")
    return ans


# if __name__ == "__main__":
#     if len(sys.argv) < 2:
#         print("provide the question")
#         sys.exit(1)
#     question = sys.argv[1]
#     answer = asyncio.run(ask_llm(Question(text=question)))
#     print(answer)

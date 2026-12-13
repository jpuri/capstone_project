import os, sys, asyncio
import httpx

from openai import AsyncOpenAI
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from model import Answer, Question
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


async def ask_llm_with_retries(question: Question, retries: int = 3) -> Answer:
    for attempt in range(retries):
        try:
            ans = await ask_llm(question)
            ans.retries = attempt
            return ans
        except Exception as exc:
            if attempt == retries - 1:
                raise
            log.warning(f"Retry {attempt} for question: {question.text} {exc}")
            asyncio.sleep(2**attempt)
    raise RuntimeError("unrecheable")


async def run_in_batches(
    questions: list[Question], batch_size: int = 5
) -> list[Answer]:
    out: list[Answer] = []
    for i in range(0, len(questions), batch_size):
        chunk = questions[i : i + batch_size]
        batch_answers = await asyncio.gather(*(ask_llm_with_retries(q) for q in chunk))
        out.extend(batch_answers)
    return out


# if __name__ == "__main__":
#     if len(sys.argv) < 2:
#         print("provide the question")
#         sys.exit(1)
#     question1 = sys.argv[1]
#     question2 = sys.argv[2]
#     answer = asyncio.run(
#         run_in_batches([Question(text=question1), Question(text=question2)], 1)
#     )
#     print(answer)

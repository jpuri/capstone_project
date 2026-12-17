"""tests/test_pipeline.py

Run with:
    pytest tests/test_pipeline.py
"""

from unittest.mock import AsyncMock, MagicMock, patch
import pytest


class FakeLLMError(Exception):
    """Simulated transient API failure."""


@pytest.mark.asyncio
async def test_ask_llm_calls_fake_once():
    mock_choice = MagicMock()
    mock_choice.message.content = "Mocked answer."
    mock_response = MagicMock()
    mock_response.choices = [mock_choice]

    with patch(
        "src.pipeline.pipeline._client.chat.completions.create",
        AsyncMock(return_value=mock_response),
    ) as m:
        from src.pipeline.pipeline import ask_llm
        from src.model import Question

        result = await ask_llm(Question(text="What is RAG?"))

    assert m.call_count == 1
    assert result.text == "Mocked answer."


@pytest.mark.asyncio
async def test_retry_three_times_on_failure():
    with (
        patch(
            "src.pipeline.pipeline.ask_llm",
            AsyncMock(side_effect=FakeLLMError("simulated")),
        ) as m_call,
        patch(
            "src.pipeline.pipeline.asyncio.sleep",
            AsyncMock(),
        ),
    ):
        from src.pipeline.pipeline import ask_llm_with_retries
        from src.model import Question

        with pytest.raises(FakeLLMError):
            await ask_llm_with_retries(Question(text="What is RAG?"), retries=3)

    assert m_call.call_count == 3

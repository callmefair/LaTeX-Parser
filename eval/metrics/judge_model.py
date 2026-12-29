from deepeval.models import AnthropicModel

from src.config import ANTHROPIC_API_KEY, ANTHROPIC_MODEL

judge_llm = AnthropicModel(
    model=ANTHROPIC_MODEL,
    api_key=ANTHROPIC_API_KEY,
    generation_kwargs={"max_tokens": 4096},
)
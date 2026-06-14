import os
from dotenv import load_dotenv
from strands.models.anthropic import AnthropicModel

load_dotenv()

def get_model(temperature: float = 0.3) -> AnthropicModel:
    """Return a configured AnthropicModel instance."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is not set in your .env file")

    return AnthropicModel(
        client_args={"api_key": api_key},
        model_id="claude-sonnet-4-20250514",
        max_tokens=4096,
        params={"temperature": temperature},
    )

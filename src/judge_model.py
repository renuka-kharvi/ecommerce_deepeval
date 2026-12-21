from deepeval.models import GPTModel
import os
judge_model = GPTModel(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("VELONA_API_KEY"),
    base_url=os.getenv("VELONA_BASE_URL", "https://velona.in"),
)
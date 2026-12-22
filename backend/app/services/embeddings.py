import os
from openai import OpenAI

from app.errors import OPENAI_TIMEOUT


def get_embedding(text: str) -> list[float]:
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"), timeout=OPENAI_TIMEOUT)
    response = client.embeddings.create(input=text, model="text-embedding-3-small")
    return response.data[0].embedding

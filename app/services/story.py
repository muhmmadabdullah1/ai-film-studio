import httpx
from app.config import settings

class ProviderNotConfigured(Exception):
    pass

async def create_story_outline(title: str, premise: str, language: str = "English") -> str:
    if not settings.llm_api_key:
        raise ProviderNotConfigured("LLM_API_KEY is missing. Add a provider API key to your local .env file.")
    url = settings.llm_base_url.rstrip("/") + "/chat/completions"
    system = (
        "You are a professional short-film screenwriter. Create an original, "
        "cinematic, production-ready story outline. Avoid copyrighted characters, "
        "existing franchise plots, deceptive factual claims, and disallowed content. "
        "Return: logline, genre/tone, characters, 8-12 numbered beats, ending, "
        "and a short content-review checklist. Keep the requested language."
    )
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            url,
            headers={"Authorization": f"Bearer {settings.llm_api_key}", "Content-Type": "application/json"},
            json={
                "model": settings.llm_model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": f"Title: {title}\nPremise: {premise}\nLanguage: {language}"},
                ],
                "temperature": 0.8,
            },
        )
        response.raise_for_status()
        data = response.json()
    return data["choices"][0]["message"]["content"]

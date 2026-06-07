import json
import re
from typing import Any

import httpx

from app.config import settings


class OllamaError(Exception):
    pass


def _extract_json(text: str) -> Any:
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if fenced:
        return json.loads(fenced.group(1))

    for open_char, close_char in (("{", "}"), ("[", "]")):
        start = text.find(open_char)
        end = text.rfind(close_char)
        if start != -1 and end != -1 and end > start:
            return json.loads(text[start : end + 1])

    raise OllamaError("Model response did not contain valid JSON")


async def generate_json(system_prompt: str, user_prompt: str, max_tokens: int = 512) -> Any:
    payload = {
        "model": settings.ollama_model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.3,
            "num_predict": max_tokens,
        },
    }

    url = f"{settings.ollama_base_url.rstrip('/')}/api/chat"

    async with httpx.AsyncClient(timeout=settings.ollama_timeout_seconds) as client:
        try:
            response = await client.post(url, json=payload)
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise OllamaError(
                f"Failed to reach Ollama at {settings.ollama_base_url}. "
                f"Ensure Ollama is running and model '{settings.ollama_model}' is pulled."
            ) from exc

    data = response.json()
    content = data.get("message", {}).get("content", "")
    if not content:
        raise OllamaError("Ollama returned an empty response")

    try:
        return _extract_json(content)
    except (json.JSONDecodeError, OllamaError) as exc:
        raise OllamaError(f"Could not parse model JSON output: {content[:500]}") from exc

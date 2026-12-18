import os
import requests


def get_ai_response(text: str, prompt: str | None = None) -> dict:
    target_url = os.getenv(
        "TARGET_API_URL", "https://apiii-xrina.my.id/ai/aicostum"
    )
    default_prompt = os.getenv(
        "DEFAULT_PROMPT", "Kamu adalah ai web rapizx"
    )
    timeout = float(os.getenv("REQUEST_TIMEOUT", "10"))

    clean_text = text.strip()
    clean_prompt = (
        prompt.strip()
        if isinstance(prompt, str) and prompt.strip()
        else default_prompt
    )

    response = requests.get(
        target_url,
        params={"text": clean_text, "prompt": clean_prompt},
        headers={"Accept": "application/json, text/plain, */*"},
        timeout=timeout,
    )

    try:
        data = response.json()
    except ValueError:
        data = response.text

    return {
        "ok": response.ok,
        "status_code": response.status_code,
        "data": data,
    }

"""Gemini REST API uchun kichik yordamchi."""
import base64
import json
import re

import requests

import config

BASE = "https://generativelanguage.googleapis.com/v1beta/models"


def _post(model: str, body: dict) -> dict:
    r = requests.post(
        f"{BASE}/{model}:generateContent",
        headers={"x-goog-api-key": config.GEMINI_API_KEY, "Content-Type": "application/json"},
        json=body,
        timeout=180,
    )
    if r.status_code != 200:
        raise RuntimeError(f"Gemini {model} xato {r.status_code}: {r.text[:500]}")
    return r.json()


def text(prompt: str, search: bool = False, temperature: float = 0.7) -> str:
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": temperature},
    }
    if search:
        body["tools"] = [{"google_search": {}}]
    data = _post(config.GEMINI_TEXT_MODEL, body)
    parts = data["candidates"][0]["content"].get("parts", [])
    return "".join(p.get("text", "") for p in parts).strip()


def json_from(prompt: str, search: bool = False, temperature: float = 0.7):
    """Javobdan birinchi JSON blokini ajratib oladi (search bilan JSON rejimi ishlamaydi)."""
    raw = text(prompt, search=search, temperature=temperature)
    m = re.search(r"```(?:json)?\s*(.*?)```", raw, re.S)
    candidate = m.group(1) if m else raw
    start = min([i for i in (candidate.find("{"), candidate.find("[")) if i >= 0], default=0)
    return json.loads(candidate[start:])


def image(prompt: str, reference_png: bytes | None = None, aspect: str = "16:9") -> bytes:
    parts = [{"text": prompt}]
    if reference_png:
        parts.append({"inline_data": {"mime_type": "image/png",
                                      "data": base64.b64encode(reference_png).decode()}})
    body = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect}},
    }
    data = _post(config.GEMINI_IMAGE_MODEL, body)
    for p in data["candidates"][0]["content"].get("parts", []):
        inline = p.get("inlineData") or p.get("inline_data")
        if inline:
            return base64.b64decode(inline["data"])
    raise RuntimeError("Gemini rasm qaytarmadi: " + json.dumps(data)[:500])

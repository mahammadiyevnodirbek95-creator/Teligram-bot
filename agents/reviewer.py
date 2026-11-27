"""5-agent: post sifatini tekshiradi (qoidalar + Gemini muharrir bahosi)."""
import re

import config
from agents import gemini

CYRILLIC = re.compile(r"[Ѐ-ӿ]")
ALLOWED_TAGS = re.compile(r"</?(b|i)>")


def rule_check(post: dict, image: bytes | None, audio: bytes | None) -> list[str]:
    issues = []
    html = post.get("post_html", "")
    plain = ALLOWED_TAGS.sub("", html)
    if len(plain) > 1000:
        issues.append(f"Matn juda uzun: {len(plain)} belgi (1000 dan kam bo'lishi kerak)")
    if CYRILLIC.search(html):
        issues.append("Matnda kirill harflari bor")
    if re.search(r"<(?!/?(b|i)>)[^>]+>", html):
        issues.append("Ruxsat etilmagan HTML teg bor (faqat <b>, <i>)")
    if html.count("<b>") != html.count("</b>") or html.count("<i>") != html.count("</i>"):
        issues.append("HTML teglar yopilmagan")
    if "Claude" not in html:
        issues.append("Postda 'Claude' so'zi yo'q")
    if image is not None and len(image) < 20_000:
        issues.append("Rasm juda kichik yoki buzilgan")
    if audio is not None and len(audio) < 10_000:
        issues.append("Audio juda qisqa yoki buzilgan")
    return issues


def ai_review(post: dict) -> dict:
    prompt = f"""Sen qattiqqo'l muharrirsan. Telegram kanal ("{config.RUBRIC}" rubrikasi) uchun
quyidagi postni 1-10 ball bilan bahola. Mezonlar: faktik to'g'rilik (Claude haqida yolg'on yo'qmi),
foydalilik, o'zbek tili imlosi (lotin), uslub (qisqa qatorlar, emojilar), aniqlik.

POST:
{post.get('post_html','')}

AUDIO MATNI:
{post.get('audio_text','')}

Faqat JSON: {{"score": 0-10, "problems": ["aniq muammolar"], "verdict": "ok" yoki "rewrite"}}"""
    return gemini.json_from(prompt, temperature=0.2)


def review(post: dict, image: bytes | None = None, audio: bytes | None = None) -> dict:
    issues = rule_check(post, image, audio)
    ai = ai_review(post)
    ok = not issues and ai.get("score", 0) >= config.QUALITY_MIN_SCORE
    return {"ok": ok, "rule_issues": issues, "ai": ai}

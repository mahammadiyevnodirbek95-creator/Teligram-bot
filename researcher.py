"""1-agent: rubrika bo'yicha internetdan yangi mavzular izlaydi (Google Search orqali)."""
import config
from agents import gemini


def find_topics(history: list[str], n: int = 5) -> list[dict]:
    used = "\n".join(f"- {t}" for t in history[-60:]) or "(hali yo'q)"
    prompt = f"""Sen Telegram kanal uchun mavzu izlovchi tadqiqotchisan.
Rubrika: "{config.RUBRIC}" — oddiy foydalanuvchilar (yoshlar, talabalar, o'qituvchilar,
kichik biznes) uchun Anthropic kompaniyasining Claude sun'iy intellekt yordamchisidan
foydalanish bo'yicha amaliy maslahatlar.

Internetdan (Anthropic rasmiy hujjatlari, blogi, yangiliklar, tajribali foydalanuvchilar
maslahatlari) qidirib, {n} ta YANGI, aniq va amaliy mavzu top.
Quyidagi mavzular avval ishlatilgan, ularni takrorlama:
{used}

Faqat JSON massiv qaytar:
[{{"title": "qisqa mavzu nomi", "summary": "2-3 gapda mohiyati", "source": "manba URL"}}]"""
    topics = gemini.json_from(prompt, search=True, temperature=0.9)
    return [t for t in topics if t.get("title") and t["title"] not in history]

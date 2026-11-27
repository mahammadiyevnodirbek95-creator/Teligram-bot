"""2-agent: mavzulardan eng yaxshisini tanlab, kanal uslubida post yozadi."""
import datetime as dt
from zoneinfo import ZoneInfo

import config
from agents import gemini

MONTHS = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul",
          "avgust", "sentabr", "oktabr", "noyabr", "dekabr"]

STYLE_SAMPLE = """Bugun, 27 - noyabr kuni Samarqand hududida kutilayotgan ob-havo:

☀️ +14°...+8°, Bulutli

Hozir: ☀️ +8°, ↖️ 1.5 m/s

Tong: ☀️ +8°
Kun: ☀️ +11°
Oqshom: ☀️ +12°
Namlik: 77%"""

FORMAT = """🤖 Claude maslahatlar | {date}

💡 <b>{{SARLAVHA}}</b>

{{1-2 gapli kirish: nima uchun foydali}}

📌 Qanday qilinadi:
1️⃣ {{qadam}}
2️⃣ {{qadam}}
3️⃣ {{qadam}}

🗣 Namuna so'rov:
<i>"{{Claude'ga yoziladigan tayyor so'rov, o'zbekcha}}"</i>

✅ Natija: {{bir gap}}

🎧 Audio variantini quyida tinglang
{handle}
#Claude #AI #maslahat"""


def today_str() -> str:
    d = dt.datetime.now(ZoneInfo(config.TIMEZONE)).date()
    return f"{d.day} - {MONTHS[d.month - 1]}"


def write_post(topics: list[dict], feedback: str = "") -> dict:
    fmt = FORMAT.format(date=today_str(), handle=config.CHANNEL_HANDLE)
    topics_txt = "\n".join(f"{i+1}. {t['title']} — {t.get('summary','')} ({t.get('source','')})"
                           for i, t in enumerate(topics))
    extra = f"\nOldingi variant bo'yicha tanqid (albatta tuzat):\n{feedback}\n" if feedback else ""
    prompt = f"""Sen "{config.CHANNEL_NAME}" Telegram kanalining muharririsan.
Quyidagi mavzulardan eng foydali va yangi bittasini tanla va post yoz.

Mavzular:
{topics_txt}

Kanal uslubi namunasi (qisqa qatorlar, har qator boshida emoji, sodda til):
{STYLE_SAMPLE}

Post aynan shu shablonda bo'lsin (Telegram HTML: faqat <b> va <i> teglari):
{fmt}

Talablar:
- Faqat o'zbek tilida, LOTIN alifbosida (kirill harflar taqiqlanadi).
- Matn 900 belgidan oshmasin (Telegram rasm izohi chegarasi 1024).
- Faktlar aniq bo'lsin; Claude'da yo'q funksiyani o'ylab topma.
- Sodda, do'stona, yoshlarga tushunarli til.{extra}

Faqat JSON qaytar:
{{"topic": "tanlangan mavzu nomi",
  "post_html": "tayyor post matni",
  "image_headline": "rasm uchun 2-4 so'zli KATTA sarlavha, o'zbekcha lotin",
  "image_points": ["rasmdagi 3 ta juda qisqa punkt (2-3 so'z)"],
  "audio_text": "audio uchun 40-70 soniyalik o'qiladigan matn: emoji va teglarsiz, 'Assalomu alaykum, Narpay Yoshlari!' bilan boshlansin"}}"""
    return gemini.json_from(prompt, temperature=0.7)

"""Barcha sozlamalar muhit o'zgaruvchilaridan (GitHub Secrets) olinadi.
Kalitlarni hech qachon kodga yoki chatga yozmang."""
import os

RUBRIC = os.getenv("RUBRIC", "Claude maslahatlar")
CHANNEL_NAME = os.getenv("CHANNEL_NAME", "Narpay Yoshlari")
CHANNEL_HANDLE = os.getenv("CHANNEL_HANDLE", "@narpay_xalq")

# Telegram
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID", "@narpay_xalq")
# Sinov postlari shu chatga boradi (sizning shaxsiy chat ID'ingiz)
TELEGRAM_ADMIN_CHAT_ID = os.getenv("TELEGRAM_ADMIN_CHAT_ID", "")

# Gemini (matn + Nano Banana rasm)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_TEXT_MODEL = os.getenv("GEMINI_TEXT_MODEL", "gemini-2.5-flash")
GEMINI_IMAGE_MODEL = os.getenv("GEMINI_IMAGE_MODEL", "gemini-2.5-flash-image")

# ElevenLabs
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "")
ELEVENLABS_MODEL = os.getenv("ELEVENLABS_MODEL", "eleven_v3")

# Ish rejimi: "review" = faqat adminga yuboradi, "publish" = kanalga chiqaradi
MODE = os.getenv("MODE", "review")
# Chiqarish vaqti (Toshkent vaqti, HH:MM). Bo'sh bo'lsa darhol yuboradi.
PUBLISH_AT = os.getenv("PUBLISH_AT", "07:00")
TIMEZONE = "Asia/Tashkent"

QUALITY_MIN_SCORE = int(os.getenv("QUALITY_MIN_SCORE", "8"))
HISTORY_FILE = os.path.join(os.path.dirname(__file__), "data", "history.json")
OUT_DIR = os.path.join(os.path.dirname(__file__), "out")

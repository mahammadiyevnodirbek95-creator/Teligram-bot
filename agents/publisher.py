"""6-agent: belgilangan vaqtda admin bot orqali kanalga (yoki sinov uchun adminga) yuboradi."""
import datetime as dt
import time
from zoneinfo import ZoneInfo

import requests

import config

API = "https://api.telegram.org/bot{token}/{method}"


def _call(method: str, data: dict, files: dict | None = None) -> dict:
    r = requests.post(API.format(token=config.TELEGRAM_BOT_TOKEN, method=method),
                      data=data, files=files, timeout=120)
    js = r.json()
    if not js.get("ok"):
        raise RuntimeError(f"Telegram {method} xato: {js.get('description')}")
    return js["result"]


def wait_until_publish_time():
    if not config.PUBLISH_AT:
        return
    tz = ZoneInfo(config.TIMEZONE)
    now = dt.datetime.now(tz)
    h, m = map(int, config.PUBLISH_AT.split(":"))
    target = now.replace(hour=h, minute=m, second=0, microsecond=0)
    delay = (target - now).total_seconds()
    if 0 < delay < 3 * 3600:  # faqat 3 soatgacha kutadi; kechiksa darhol yuboradi
        print(f"⏳ {config.PUBLISH_AT} gacha {int(delay)} soniya kutilmoqda...")
        time.sleep(delay)


def send(chat_id: str, caption_html: str, image: bytes | None, audio: bytes | None,
         audio_title: str = "Claude maslahatlar") -> int:
    if image:
        msg = _call("sendPhoto", {"chat_id": chat_id, "caption": caption_html, "parse_mode": "HTML"},
                    files={"photo": ("post.png", image, "image/png")})
    else:
        msg = _call("sendMessage", {"chat_id": chat_id, "text": caption_html, "parse_mode": "HTML"})
    if audio:
        _call("sendAudio", {"chat_id": chat_id, "title": audio_title, "performer": config.CHANNEL_NAME,
                            "reply_to_message_id": msg["message_id"]},
              files={"audio": ("maslahat.mp3", audio, "audio/mpeg")})
    return msg["message_id"]


def notify_admin(text: str):
    if config.TELEGRAM_ADMIN_CHAT_ID and config.TELEGRAM_BOT_TOKEN:
        try:
            _call("sendMessage", {"chat_id": config.TELEGRAM_ADMIN_CHAT_ID, "text": text[:4000]})
        except Exception as e:  # noqa: BLE001
            print("Adminga xabar yuborilmadi:", e)

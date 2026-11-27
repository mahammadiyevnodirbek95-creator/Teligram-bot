# Narpay Yoshlari — "Claude maslahatlar" avtoposter

Har kuni 07:00 (Toshkent) da kanalga rasm + matn + audio post chiqaradi.

| Agent | Fayl | Nima qiladi |
|---|---|---|
| 1. Tadqiqotchi | `agents/researcher.py` | Gemini + Google Search orqali yangi mavzular topadi, eskilarini takrorlamaydi |
| 2. Muallif | `agents/writer.py` | Eng yaxshi mavzuni tanlab, kanal uslubida post + audio matnini yozadi |
| 3. Rassom | `agents/illustrator.py` | Nano Banana (Gemini rasm) bilan ko'k/oltin infografika yaratadi |
| 4. Diktor | `agents/narrator.py` | ElevenLabs orqali mp3 audio |
| 5. Muharrir | `agents/reviewer.py` | Qoidalar + AI baho (min 8/10), yomon bo'lsa 2 marta qayta yozdiradi |
| 6. Nashriyotchi | `agents/publisher.py` | 07:00 ni kutib, bot orqali kanalga yuboradi; xatoda adminga xabar beradi |

Sifatdan o'tmagan post kanalga **chiqmaydi**, faqat adminga yuboriladi.

## O'rnatish (GitHub Actions, bepul)

1. GitHub'da yangi **private** repo oching va shu papkadagi fayllarni yuklang.
2. Repo → Settings → Secrets and variables → Actions → **New repository secret**:
   - `TELEGRAM_BOT_TOKEN` — BotFather'dan (eski tokenni `/revoke` qilib, yangisini oling)
   - `TELEGRAM_ADMIN_CHAT_ID` — sizning shaxsiy chat ID'ingiz (@userinfobot ga yozib bilasiz)
   - `GEMINI_API_KEY` — https://aistudio.google.com/apikey
   - `ELEVENLABS_API_KEY` va `ELEVENLABS_VOICE_ID` — ElevenLabs → Voices
3. Botni kanalga **admin** qiling ("Post messages" huquqi bilan). Botga bir marta `/start` yozing.
4. Actions → "Claude maslahatlar - kunlik post" → **Run workflow** (mode=review). Post sizga keladi.
5. Natija yoqsa: Settings → Variables → `MODE` = `publish`. Shundan keyin har kuni avtomatik.

## Lokal sinov
```
pip install -r requirements.txt
export GEMINI_API_KEY=... ELEVENLABS_API_KEY=... ELEVENLABS_VOICE_ID=...
python main.py --dry-run   # out/ papkaga saqlaydi, hech narsa yubormaydi
```

## Sozlanadigan narsalar
- Post shabloni: `agents/writer.py` ichidagi `FORMAT`
- Rasm uslubi: `agents/illustrator.py` + `data/style_sample.png`
- Modellar: `GEMINI_TEXT_MODEL`, `GEMINI_IMAGE_MODEL`, `ELEVENLABS_MODEL` (muhit o'zgaruvchilari)

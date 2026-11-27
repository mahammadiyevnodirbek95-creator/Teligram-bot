"""Narpay Yoshlari: "Claude maslahatlar" avtoposter.

Ishga tushirish:
  python main.py            # MODE ga qarab: review -> adminga, publish -> kanalga
  python main.py --now      # vaqtni kutmasdan darhol
  python main.py --dry-run  # hech narsa yubormaydi, natijani out/ papkaga saqlaydi
"""
import json
import os
import sys
import traceback

import config
from agents import illustrator, narrator, publisher, researcher, reviewer, writer

MAX_REWRITES = 2


def load_history() -> list[str]:
    try:
        return json.load(open(config.HISTORY_FILE, encoding="utf-8"))
    except FileNotFoundError:
        return []


def save_history(h: list[str]):
    os.makedirs(os.path.dirname(config.HISTORY_FILE), exist_ok=True)
    json.dump(h[-365:], open(config.HISTORY_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def run(dry_run: bool = False, now: bool = False):
    os.makedirs(config.OUT_DIR, exist_ok=True)
    history = load_history()

    print("1️⃣ Mavzular izlanmoqda...")
    topics = researcher.find_topics(history)
    print("   ", [t["title"] for t in topics])

    print("2️⃣ Post yozilmoqda + 5️⃣ matn sifati tekshirilmoqda...")
    feedback, post, rev = "", None, None
    for attempt in range(MAX_REWRITES + 1):
        post = writer.write_post(topics, feedback)
        rev = reviewer.review(post)
        print(f"    urinish {attempt+1}: ball={rev['ai'].get('score')} muammolar={rev['rule_issues']}")
        if rev["ok"]:
            break
        feedback = "\n".join(rev["rule_issues"] + rev["ai"].get("problems", []))

    print("3️⃣ Rasm yaratilmoqda (Nano Banana)...")
    image = illustrator.make_image(post["image_headline"], post.get("image_points", []))

    print("4️⃣ Audio yaratilmoqda (ElevenLabs)...")
    try:
        audio = narrator.make_audio(post["audio_text"])
    except Exception as e:  # audio bo'lmasa ham post chiqaveradi
        print("   audio xato:", e)
        audio = None

    print("5️⃣ Yakuniy tekshiruv...")
    final_issues = reviewer.rule_check(post, image, audio)
    passed = rev["ok"] and not final_issues

    open(os.path.join(config.OUT_DIR, "post.html"), "w", encoding="utf-8").write(post["post_html"])
    open(os.path.join(config.OUT_DIR, "post.json"), "w", encoding="utf-8").write(
        json.dumps({"post": post, "review": rev, "final_issues": final_issues}, ensure_ascii=False, indent=2))
    open(os.path.join(config.OUT_DIR, "image.png"), "wb").write(image)
    if audio:
        open(os.path.join(config.OUT_DIR, "audio.mp3"), "wb").write(audio)

    if dry_run:
        print("✅ Dry-run tugadi, natija:", config.OUT_DIR)
        return

    if not passed or config.MODE != "publish":
        target = config.TELEGRAM_ADMIN_CHAT_ID
        note = ("⚠️ Sifat nazoratidan o'tmadi, kanalga chiqarilmadi.\n" if not passed
                else "📝 Sinov rejimi (MODE=review). Kanalga chiqarish uchun MODE=publish qiling.\n")
        note += f"Ball: {rev['ai'].get('score')} | Muammolar: {final_issues + rev['ai'].get('problems', [])}"
        publisher.notify_admin(note)
        publisher.send(target, post["post_html"], image, audio)
        print("📨 Adminga yuborildi")
        return

    if not now:
        publisher.wait_until_publish_time()
    print("6️⃣ Kanalga chiqarilmoqda...")
    mid = publisher.send(config.TELEGRAM_CHANNEL_ID, post["post_html"], image, audio)
    history.append(post["topic"])
    save_history(history)
    publisher.notify_admin(f"✅ Post chiqdi: {post['topic']} (message_id={mid})")


if __name__ == "__main__":
    try:
        run(dry_run="--dry-run" in sys.argv, now="--now" in sys.argv)
    except Exception:
        err = traceback.format_exc()
        print(err)
        publisher.notify_admin("❌ Avtoposter xatosi:\n" + err[-3000:])
        sys.exit(1)

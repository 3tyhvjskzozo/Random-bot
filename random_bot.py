import requests
import time
import random
import json
import os

BOT_TOKEN = "8803051536:AAEb-gyqMY40IjyUzUWXcB4kxE3F0Xme7uY"

# لود کردن کلمات ذخیره شده
if os.path.exists("words.json"):
    with open("words.json", "r", encoding="utf-8") as f:
        words = json.load(f)
else:
    words = ["سلام", "خوبی", "چطوری", "ممنون"]

def save_words():
    with open("words.json", "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False)

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    params = {"timeout": 30, "offset": offset}
    r = requests.get(url, params=params, timeout=60)
    return r.json()

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=10)

offset = None
print("ربات شروع به کار کرد...")

while True:
    try:
        updates = get_updates(offset)
        for update in updates.get("result", []):
            offset = update["update_id"] + 1
            msg = update.get("message", {})
            chat_id = msg.get("chat", {}).get("id")
            text = msg.get("text", "")
            if not text:
                continue

            if text.startswith("/start"):
                send_message(chat_id, "سلام! هر چیزی بگی یاد میگیرم و بعداً به بقیه میگم 😄")
            elif text.startswith("/stats"):
                send_message(chat_id, f"تا الان {len(words)} چیز یاد گرفتم!")
            else:
                # ذخیره پیام جدید
                words.append(text)
                save_words()
                # گفتن یه چیز تصادفی
                word = random.choice(words)
                send_message(chat_id, f"🎲 {word}")

    except Exception as e:
        print(f"خطا: {e}")
        time.sleep(5)

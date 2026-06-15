import requests
import time

BOT_TOKEN = "8807131706:AAHku37lwfLvngLsQWmSf_QlqqjzpWQdMr4"

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    params = {"timeout": 30, "offset": offset}
    r = requests.get(url, params=params, timeout=35)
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
            if text:
                send_message(chat_id, f"گفتی: {text}")
    except Exception as e:
        print(f"خطا: {e}")
        print("دوباره تلاش میکنم...")
        time.sleep(5)
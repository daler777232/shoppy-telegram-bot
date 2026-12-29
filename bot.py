
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

SHOP_URL = "https://shoppy-roan.vercel.app/"
SUPPORT_URL = "https://t.me/Important_w_v"


@app.route("/", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return "SHOPPY BOT is running"

    data = request.json or {}
    message = data.get("message")

    if message and message.get("text") == "/start":
        chat_id = message["chat"]["id"]

        requests.post(f"{API}/sendMessage", json={
            "chat_id": chat_id,
            "text": "🛍 Добро пожаловать в SHOPPY!\n\nРады видеть вас!\n\nВыберите нужный раздел ниже, чтобы продолжить 👇",
            "reply_markup": {
                "inline_keyboard": [
                    [
                        {
                            "text": "🛍 Открыть магазин",
                            "web_app": {"url": SHOP_URL}
                        }
                    ],
                    [
                        {
                            "text": "🆘 Саппорт",
                            "url": SUPPORT_URL
                        }
                    ]
                ]
            }
        }, timeout=15)

    return "OK"


# Автоматическая регистрация Telegram Webhook
if os.environ.get("RENDER_EXTERNAL_URL"):
    requests.post(
        f"{API}/setWebhook",
        json={"url": os.environ["RENDER_EXTERNAL_URL"]},
        timeout=15
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))


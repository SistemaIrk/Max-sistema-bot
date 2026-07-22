import os
from flask import Flask, request, jsonify

app = Flask(__name__)
@app.route("/test")
def test():
    return "OK"

TOKEN = os.getenv("MAX_TOKEN")


@app.route("/", methods=["GET"])
def home():
    return "MAX bot is running"


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    message = data.get("message", {})
    text = message.get("text", "")

    user_id = message.get("sender", {}).get("user_id")

    if text:
        send_message(
            user_id,
            """👋 Добрый день!

Вы обратились в Фанерный завод «СИСТЕМА».

Производим влагостойкую фанеру ФСФ:
• Осина
• Лиственница
• Формат 1220×2440
• Толщина 4–21 мм

Выберите интересующий раздел:
📄 Прайс
🚚 Рассчитать доставку
📝 Оставить заявку"""
        )

    return jsonify({"ok": True})


def send_message(user_id, text):
    print("Сообщение для:", user_id)
    print(text)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

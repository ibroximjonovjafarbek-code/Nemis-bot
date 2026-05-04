import telebot
from flask import Flask
from threading import Thread

# Server o'chib qolmasligi uchun Flask qismi
app = Flask('')

@app.route('/')
def home():
    return "Bot tirik!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Bot kodi
TOKEN = "8771117743:AAHA-B4By7JV1F9tzCf_s-XjctGcu6oZbBs"
bot = telebot.TeleBot(TOKEN)

lugat = {
    "olma": "der Apfel",
    "non": "das Brot",
    "pechka": "der Ofen",
    "bolg'a": "der Hammer",
    "o'qituvchi": "der Lehrer",
    "suv": "das Wasser"
}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Men endi 24/7 rejimida ishlayman. So'z yozing:")

@bot.message_handler(func=lambda message: True)
def translate(message):
    word = message.text.lower().strip()
    if word in lugat:
        bot.reply_to(message, f"✅ Nemischa: {lugat[word]}")
    else:
        bot.reply_to(message, "❌ Topilmadi.")

if __name__ == "__main__":
    keep_alive()
    bot.polling(none_stop=True)

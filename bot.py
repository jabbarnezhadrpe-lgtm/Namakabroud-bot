import telebot
import time
import pytz
from datetime import datetime

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = -1003707246594

bot = telebot.TeleBot(TOKEN)

def send_message():
    bot.send_message(CHAT_ID, "شب بخیر خانواده 🌙")

last_sent_day = None

print("Bot is running...")

while True:
    now = datetime.now(pytz.timezone("Asia/Tehran"))

    if now.hour == 0 and now.minute == 0:
        if last_sent_day != now.day:
            send_message()
            last_sent_day = now.day
            print("Sent message")

    time.sleep(20)
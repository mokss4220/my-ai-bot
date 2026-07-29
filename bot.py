import os
import telebot
from google import genai

# دریافت اطلاعات از متغیرهای محیطی هاست
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
MY_CHAT_ID = int(os.environ.get("MY_CHAT_ID", "759110940"))

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # چک کردن اینکه پیام فقط از طرف خود شما باشد
    if message.from_user.id != MY_CHAT_ID:
        bot.reply_to(message, "اجازه دسترسی به این ربات را ندارید.")
        return

    user_text = message.text
    try:
        # ارسال پیام به هوش مصنوعی جمینای
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_text,
        )
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, f"خطایی رخ داد: {str(e)}")

print("Bot is running...")
bot.infinity_polling()

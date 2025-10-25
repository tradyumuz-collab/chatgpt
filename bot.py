import os
import telebot
import openai

# Telegram va OpenAI kalitlarini environment variables orqali olamiz
TELEGRAM_TOKEN = os.environ.get("8323932321:AAEZvGnbsdf80HNwfHsBZyObFke9QbU1ioU")
OPENAI_API_KEY = os.environ.get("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")
openai.api_key = OPENAI_API_KEY

# Telegram botni yaratish
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# Foydalanuvchi xabarini qabul qilish va ChatGPT javobini yuborish
@bot.message_handler(func=lambda message: True)
def chat(message):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=message.text,
            max_tokens=150
        )
        answer = response.choices[0].text.strip()
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, "Xatolik yuz berdi: " + str(e))

# Botni 24/7 ishlashi uchun
if __name__ == "__main__":
    bot.polling(non_stop=True)

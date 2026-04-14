import os
import telebot
import google.generativeai as genai

BOT_TOKEN = os.environ.get('BOT_TOKEN')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

bot = telebot.TeleBot(BOT_TOKEN)

SYSTEM_PROMPT = """أنت مساعد دعم فني متخصص في حل مشاكل IT. 
تجيب باللغة العربية بشكل واضح ومبسط.
تعطي خطوات عملية لحل المشاكل التقنية."""

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحباً! أنا مساعدك للدعم الفني 🤖\nاكتب مشكلتك وسأساعدك فوراً!")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = model.generate_content(SYSTEM_PROMPT + "\n\nالمستخدم: " + message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "عذراً، حدث خطأ. حاول مرة ثانية.")

bot.polling()

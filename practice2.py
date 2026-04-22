import telebot
import os
import random
import string
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')

if TOKEN is None:
    print('Token is not found')
    exit()

bot = telebot.TeleBot(TOKEN)

chars = string.ascii_letters + string.digits + string.punctuation

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(
        message,
        "Привіт! Я генератор паролів.\n"
        "Відправ мені число, і я створю надійний пароль!"
    )

@bot.message_handler(commands=['info'])
def send_info(message):
    first_name = message.from_user.first_name
    user_id = message.from_user.id

    reply_msg = f"Привіт, {first_name}\n"
    bot.reply_to(message, reply_msg)

def generate_password(length):
    return ''.join(random.choice(chars) for _ in range(length))

@bot.message_handler(func=lambda message: True)
def password_handler(message):
    text = message.text.strip()

    if text.isdigit():
        length = int(text)

        password = generate_password(length)
        bot.send_message(
            message.chat.id,
            f"Твій пароль ({length} символів):\n`{password}`",
            parse_mode="Markdown"
        )
    else:
        bot.reply_to(message, "Надішли число")

if __name__ == "__main__":
    print('Bot is running...')
    bot.infinity_polling()
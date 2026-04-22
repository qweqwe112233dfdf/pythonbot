import telebot
import os
import random
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')

if TOKEN is None:
    print('Token is not found')
    exit()

bot = telebot.TeleBot(TOKEN)

answers = [
    "Так",
    "Ні",
]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(
        message,
        "Привіт! Я Magic 8-Ball бот.\n"
        "Задай будь-яке питання, і я дам відповідь!"
    )

@bot.message_handler(commands=['info'])
def send_info(message):
    first_name = message.from_user.first_name
    user_id = message.from_user.id


@bot.message_handler(func=lambda message: True)
def magic_answer(message):
    response = random.choice(answers)
    bot.send_message(message.chat.id, f" {response}")

if __name__ == "__main__":
    print('Bot is running...')
    bot.infinity_polling()
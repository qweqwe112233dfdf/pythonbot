import telebot
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = ""

TOKEN = os.getenv('TOKEN')

if TOKEN is None:
    print('Token is not found')
    exit()

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    print(type(message))
    bot.reply_to(message, 'Привіт, я ECHO-бот! Напише мені щось і повторю це!')

@bot.message_handler(commands=['info'])
def send_info(message):
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    user_name = message.from_user.username
    user_id = message.from_user.id
    chat_id = message.chat.id
    msg_text = message.text

    print(first_name, last_name, user_name, user_id, chat_id, msg_text)

    reply_msg = f"Привіт, {first_name}\n" \
                f"Твій Telegram ID: {user_id}\n" \
                f"Твоє повідомлення: {msg_text}\n"
    
    bot.reply_to(message, reply_msg)

@bot.message_handler(func=lambda message: message.text.startswith('hello'))
def hello_answer(message):
    bot.send_message(message.chat.id, 'Привіт!')

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.send_message(message.chat.id, message.text)

if __name__ == "__main__":
    print('Bot is running...')
    bot.infinity_polling()
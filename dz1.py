import telebot
import os
from dotenv import load_dotenv
from telebot import types

load_dotenv()

TOKEN = ""

TOKEN = os.getenv('TOKEN')

bot = telebot.TeleBot(TOKEN)

if TOKEN is None:
    print('Token is not found')
    exit()

games = {}

def symbol_kb():
    kb = types.InlineKeyboardMarkup()
    kb.add(
        types.InlineKeyboardButton("❌ Хрестик", callback_data="symbol_X"),
        types.InlineKeyboardButton("⭕ Нолик", callback_data="symbol_O")
    )
    return kb


def get_board_kb(board):
    kb = types.InlineKeyboardMarkup()
    for i in range(0, 9, 3):
        row = []
        for j in range(3):
            index = i + j
            text = board[index] if board[index] != " " else "⬜"
            row.append(types.InlineKeyboardButton(text, callback_data=f"move_{index}"))
        kb.row(*row)
    return kb

def check_winner(board):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    if " " not in board:
        return "draw"
    return None


def bot_move(board, bot_symbol):
    for i in range(9):
        if board[i] == " ":
            board[i] = bot_symbol
            return

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привіт! Обери, за кого хочеш грати:",
        reply_markup=symbol_kb()
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("symbol_"))
def choose_symbol(call):
    user_symbol = call.data.split("_")[1]
    bot_symbol = "O" if user_symbol == "X" else "X"

    games[call.from_user.id] = {
        "board": [" "] * 9,
        "user": user_symbol,
        "bot": bot_symbol
    }

    bot.edit_message_text(
        "Гра почалась!",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=get_board_kb(games[call.from_user.id]["board"])
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("move_"))
def handle_move(call):
    game = games.get(call.from_user.id)
    if not game:
        return

    index = int(call.data.split("_")[1])

    if game["board"][index] != " ":
        return

    # Хід гравця
    game["board"][index] = game["user"]

    winner = check_winner(game["board"])
    if winner:
        end_game(call, winner)
        return

    # Хід бота
    bot_move(game["board"], game["bot"])

    winner = check_winner(game["board"])
    if winner:
        end_game(call, winner)
        return

    bot.edit_message_reply_markup(
        call.message.chat.id,
        call.message.message_id,
        reply_markup=get_board_kb(game["board"])
    )


def end_game(call, winner):
    game = games.get(call.from_user.id)

    if winner == "draw":
        text = "Нічия"
    elif winner == game["user"]:
        text = "Ти виграв"
    else:
        text = "Бот виграв"

    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id
    )

    del games[call.from_user.id]


if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
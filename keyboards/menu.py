from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

START_QUIZ_BUTTON = "▶ Пройти тест"


def main_menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=START_QUIZ_BUTTON)]],
        resize_keyboard=True,
    )

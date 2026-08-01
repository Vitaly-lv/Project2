from typing import Any

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config import settings

CONFIRM_QUIZ_CALLBACK = "quiz:confirm"


def quiz_instruction_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Начать тест",
                    callback_data=CONFIRM_QUIZ_CALLBACK,
                )
            ]
        ]
    )


def question_keyboard(question: dict[str, Any]) -> InlineKeyboardMarkup:
    row = [
        InlineKeyboardButton(
            text=str(index),
            callback_data=f"quiz:answer:{question['id']}:{answer['type']}",
        )
        for index, answer in enumerate(question["answers"], start=1)
    ]
    return InlineKeyboardMarkup(inline_keyboard=[row])


def format_question_text(
    question: dict[str, Any],
    question_index: int,
    total_questions: int,
) -> str:
    lines = [
        f"<b>Вопрос {question_index + 1} из {total_questions}</b>",
        "",
        question["question"],
        "",
    ]
    for index, answer in enumerate(question["answers"], start=1):
        lines.append(f"{index}. {answer['text']}")
    return "\n".join(lines)


def result_keyboard() -> InlineKeyboardMarkup:
    buttons: list[list[InlineKeyboardButton]] = []

    if settings.channel_link:
        buttons.append(
            [
                InlineKeyboardButton(
                    text="📚 Перейти в Telegram-канал",
                    url=settings.channel_link,
                )
            ]
        )

    if settings.consultation_url:
        buttons.append(
            [
                InlineKeyboardButton(
                    text="👨‍💼 Записаться на консультацию",
                    url=settings.consultation_url,
                )
            ]
        )
    else:
        buttons.append(
            [
                InlineKeyboardButton(
                    text="👨‍💼 Записаться на консультацию",
                    callback_data="consultation:start",
                )
            ]
        )

    return InlineKeyboardMarkup(inline_keyboard=buttons)

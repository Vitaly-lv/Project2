from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from config import settings
from keyboards.menu import START_QUIZ_BUTTON, main_menu_keyboard
from keyboards.quiz import (
    CONFIRM_QUIZ_CALLBACK,
    format_question_text,
    question_keyboard,
    quiz_instruction_keyboard,
    result_keyboard,
)
from services.quiz_engine import QuizEngine
from services.results import format_result_message
from utils.states import QuizStates

router = Router()
quiz_engine = QuizEngine(settings.quiz_path)

INSTRUCTION_TEXT = (
    f"<b>{quiz_engine.title}</b>\n\n"
    f"{quiz_engine.description}\n\n"
    "• В тесте 10 вопросов с 4 вариантами ответа.\n"
    "• После выбора ответа откроется следующий вопрос.\n"
    "• Вернуться к предыдущему вопросу нельзя.\n\n"
    "Когда будете готовы — нажмите кнопку ниже."
)


@router.message(F.text == START_QUIZ_BUTTON)
async def start_quiz_instruction(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(QuizStates.instruction)
    await message.answer(
        INSTRUCTION_TEXT,
        reply_markup=quiz_instruction_keyboard(),
    )


@router.callback_query(F.data == CONFIRM_QUIZ_CALLBACK)
async def confirm_quiz(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.set_state(QuizStates.answering)
    await state.update_data(
        current_question=0,
        scores=QuizEngine.create_empty_scores(),
    )
    await _send_question(callback.message, 0)


@router.callback_query(F.data.startswith("quiz:answer:"))
async def process_answer(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()

    data = await state.get_data()
    current_question = data.get("current_question", 0)
    scores: dict[str, int] = data.get("scores", QuizEngine.create_empty_scores())

    _, _, question_id_raw, thinking_type = callback.data.split(":", maxsplit=3)
    question_id = int(question_id_raw)
    expected_question = quiz_engine.get_question(current_question)

    if question_id != expected_question["id"]:
        return

    QuizEngine.add_score(scores, thinking_type)
    next_question_index = current_question + 1

    if next_question_index >= quiz_engine.total_questions:
        await state.clear()
        result_type = QuizEngine.calculate_result(scores)
        await callback.message.edit_text(
            format_result_message(result_type),
            reply_markup=result_keyboard(),
        )
        return

    await state.update_data(
        current_question=next_question_index,
        scores=scores,
    )
    await _send_question(callback.message, next_question_index)


async def _send_question(message: Message, question_index: int) -> None:
    question = quiz_engine.get_question(question_index)
    text = format_question_text(
        question,
        question_index,
        quiz_engine.total_questions,
    )
    await message.edit_text(text, reply_markup=question_keyboard(question))

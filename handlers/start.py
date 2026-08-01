from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.menu import START_QUIZ_BUTTON, main_menu_keyboard

router = Router()

WELCOME_TEXT = (
    "👋 <b>Добро пожаловать!</b>\n\n"
    "Этот бот поможет определить ваш преобладающий тип мышления.\n\n"
    "Нажмите кнопку ниже, чтобы пройти тест из 10 вопросов."
)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(WELCOME_TEXT, reply_markup=main_menu_keyboard())

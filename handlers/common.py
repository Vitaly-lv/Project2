from aiogram import Router
from aiogram.types import Message

from keyboards.menu import main_menu_keyboard

router = Router()


@router.message()
async def fallback_message(message: Message) -> None:
    await message.answer(
        "Используйте кнопку меню или команду /start.",
        reply_markup=main_menu_keyboard(),
    )

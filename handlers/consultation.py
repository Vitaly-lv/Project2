from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, KeyboardButton, Message, ReplyKeyboardMarkup

from config import settings
from keyboards.menu import main_menu_keyboard
from loader import bot
from utils.states import ConsultationStates

router = Router()

CONTACT_METHODS = {"Telegram", "WhatsApp"}

import re


def valid_name(name: str) -> bool:
    """
    Имя должно содержать 2-50 букв (русских или латинских),
    допускаются пробел и дефис.
    """
    return bool(re.fullmatch(r"[A-Za-zА-Яа-яЁё -]{2,50}", name))


def valid_time(value: str) -> bool:
    """
    Допускаются:
    14:00
    9:30
    после 18:00
    вечером
    завтра в 15:00
    """
    if len(value) > 50:
        return False

    return bool(
        re.fullmatch(r"\d{1,2}:\d{2}", value)
        or re.search(r"\d{1,2}:\d{2}", value)
        or re.fullmatch(r"[A-Za-zА-Яа-яЁё0-9 ,.:\-]{2,50}", value)
    )


def valid_contact(contact: str) -> bool:
    """
    Разрешается:
    +79991234567
    89991234567
    @username
    """
    contact = contact.strip()

    phone = re.fullmatch(r"\+?\d{10,15}", contact)
    username = re.fullmatch(r"@[A-Za-z0-9_]{5,32}", contact)

    return bool(phone or username)

def contact_method_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Telegram"), KeyboardButton(text="WhatsApp")],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


@router.callback_query(F.data == "consultation:start")
async def start_consultation(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.set_state(ConsultationStates.name)
    await callback.message.answer(
        "👨‍💼 <b>Запись на консультацию</b>\n\n"
        "Пожалуйста, напишите ваше имя:",
        reply_markup=main_menu_keyboard(),
    )


@router.message(ConsultationStates.name, F.text)
async def process_name(message: Message, state: FSMContext) -> None:
    name = message.text.strip()
    if not valid_name(name):
        await message.answer("Введите корректное имя (2–50 букв).")
        return

    await state.update_data(name=name)
    await state.set_state(ConsultationStates.preferred_time)
    await message.answer("Укажите предпочтительное время для связи:")


@router.message(ConsultationStates.preferred_time, F.text)
async def process_preferred_time(message: Message, state: FSMContext) -> None:
    preferred_time = message.text.strip()
    if not valid_time(preferred_time):
        await message.answer("Введите корректное время.")
        return

    await state.update_data(preferred_time=preferred_time)
    await state.set_state(ConsultationStates.contact_method)
    await message.answer(
        "Выберите способ связи:",
        reply_markup=contact_method_keyboard(),
    )


@router.message(ConsultationStates.contact_method, F.text.in_(CONTACT_METHODS))
async def process_contact_method(message: Message, state: FSMContext) -> None:
    await state.update_data(contact_method=message.text.strip())
    await state.set_state(ConsultationStates.contact)
    await message.answer(
        "Укажите контакт для связи "
        "(username в Telegram или номер WhatsApp):",
        reply_markup=main_menu_keyboard(),
    )


@router.message(ConsultationStates.contact_method)
async def process_contact_method_invalid(message: Message) -> None:
    await message.answer(
        "Пожалуйста, выберите способ связи с помощью кнопок: "
        "Telegram или WhatsApp.",
        reply_markup=contact_method_keyboard(),
    )


@router.message(ConsultationStates.contact, F.text)
async def process_contact(message: Message, state: FSMContext) -> None:
    contact = message.text.strip()
    if not valid_contact(contact):
        await message.answer("Введите корректный телефон или @username.")
        return

    data = await state.get_data()
    await state.clear()

    await message.answer(
        "Спасибо!\n"
        "Мы свяжемся с вами в ближайшее время.",
        reply_markup=main_menu_keyboard(),
    )

    manager_message = (
        "<b>Новая заявка</b>\n\n"
        f"<b>Имя:</b> {data['name']}\n"
        f"<b>Время:</b> {data['preferred_time']}\n"
        f"<b>Способ связи:</b> {data['contact_method']}\n"
        f"<b>Контакт:</b> {contact}"
    )
    await bot.send_message(chat_id=settings.manager_id, text=manager_message)

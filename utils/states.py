from aiogram.fsm.state import State, StatesGroup


class QuizStates(StatesGroup):
    instruction = State()
    answering = State()


class ConsultationStates(StatesGroup):
    name = State()
    preferred_time = State()
    contact_method = State()
    contact = State()

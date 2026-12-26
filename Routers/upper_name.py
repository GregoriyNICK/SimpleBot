from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


router = Router()


class UpperName(StatesGroup):
    waiting_for_name = State()


@router.message(Command("upper"))
async def upper(message: Message, state: FSMContext):
    await state.set_state(UpperName.waiting_for_name)
    await message.answer("Введите имя или слово")


@router.message(UpperName.waiting_for_name, F.text, ~F.text.startswith("/"))
async def action(message: Message, state: FSMContext):
    request_message = message.text.upper()

    await message.answer(request_message)
    await state.clear()

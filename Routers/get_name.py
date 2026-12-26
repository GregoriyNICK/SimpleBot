from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database import get_name


router = Router()


class GetName(StatesGroup):
    waiting_for_login = State()


@router.message(Command("get_name"))
async def get_name_command(message: Message, state: FSMContext):
    await state.set_state(GetName.waiting_for_login)
    await message.answer("Введите свой логин")


@router.message(GetName.waiting_for_login, F.text, ~F.text.startswith("/"))
async def action(message: Message, state: FSMContext):
    name = get_name(message.text)

    if name is None:
        await message.answer("Пользователь не найден")
    else:
        await message.answer(f"Имя пользователя: {name}")

    await state.clear()

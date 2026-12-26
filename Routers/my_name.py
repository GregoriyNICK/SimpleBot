from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


router = Router()


class MyName(StatesGroup):
    waiting_for_name = State()


@router.message(Command("my_name"))
async def my_name(message: Message, state: FSMContext):
    await state.set_state(MyName.waiting_for_name)
    await message.answer("Введите свое имя")


@router.message(MyName.waiting_for_name, F.text, ~F.text.startswith("/"))
async def action(message: Message, state: FSMContext):
    await message.answer(f"Тебя зовут {message.text}")
    await state.clear()

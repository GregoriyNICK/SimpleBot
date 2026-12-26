from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


router = Router()


class Square(StatesGroup):
    waiting_for_number = State()


@router.message(Command("square"))
async def square(message: Message, state: FSMContext):
    await state.set_state(Square.waiting_for_number)
    await message.answer("Введите число")


@router.message(Square.waiting_for_number, F.text, ~F.text.startswith("/"))
async def action(message: Message, state: FSMContext):
    try:
        number = int(message.text)
        await message.answer(f"Результат: {number ** 2}")
        await state.clear()
    except ValueError:
        await message.answer("Введите целое число")

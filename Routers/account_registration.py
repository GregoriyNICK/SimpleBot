
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database import insert_user_info, login_exists


router = Router()


class Registration(StatesGroup):
    waiting_for_name = State()
    waiting_for_login = State()
    waiting_for_password = State()


@router.message(Command("start_registration"))
async def start_registration(message: Message, state: FSMContext):
    await state.set_state(Registration.waiting_for_name)
    await message.answer("Начало регистрации")
    await message.answer("Введите свое имя")


@router.message(Registration.waiting_for_name, F.text, ~F.text.startswith("/"))
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Registration.waiting_for_login)
    await message.answer("Введите свой логин")


@router.message(Registration.waiting_for_login, F.text, ~F.text.startswith("/"))
async def get_login(message: Message, state: FSMContext):
    if login_exists(message.text):
        await message.answer("Кто-то уже использует такой логин")
        await message.answer("Введите другой логин")
        return

    await state.update_data(login=message.text)
    await state.set_state(Registration.waiting_for_password)
    await message.answer("Введите свой пароль")


@router.message(Registration.waiting_for_password, F.text, ~F.text.startswith("/"))
async def get_password(message: Message, state: FSMContext):
    data = await state.get_data()

    insert_user_info(
        data["name"],
        data["login"],
        message.text
    )

    await message.answer("Регистрация окончена")
    await message.answer("Информация сохранена в базе данных")

    await state.clear()

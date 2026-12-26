from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from random import randint


router = Router()


@router.message(Command("luck"))
@router.message(lambda message: message.text == "/удача")
async def action(message: Message):
    rand = randint(1, 12)

    if rand in (3, 9, 12):
        await message.answer(f"Ваше число: {rand}\nПобедитель")
    else:
        await message.answer(f"Ваше число: {rand}\nПопытайся еще раз")

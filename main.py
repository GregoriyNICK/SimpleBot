import os
import asyncio
import logging
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from Routers.account_registration import router as account_registration
from Routers.get_name import router as get_name
from Routers.luck import router as luck
from Routers.my_name import router as my_name
from Routers.square import router as square
from Routers.upper_name import router as upper_name


load_dotenv()

MY_TOKEN = os.getenv("token")

bot = Bot(token=MY_TOKEN)
dp = Dispatcher()

logging.basicConfig(level=logging.INFO)


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет")
    await message.answer("""Вот мой список команд:
/square - возводит число в квадрат
/upper - переводит слово в верхний регистр
/my_name - возвращает имя
/luck - игра на удачу
/start_registration - регистрация пользователя
/get_name - поиск имени по логину""")


dp.include_router(upper_name)
dp.include_router(get_name)
dp.include_router(luck)
dp.include_router(my_name)
dp.include_router(square)
dp.include_router(account_registration)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

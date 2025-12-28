import asyncio
from aiogram import Bot , Dispatcher , types
from aiogram.filters import Command

BOT_TOKEN = '7951027424:AAFiXcMVlS-zq-q4mjbRv_n_-SZ8b-3cbYU'

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def start_handler(message: types.Message):
        await message.answer("سلام 👋 خوش اومدی")

    @dp.message()
    async def echo_handler(message: types.Message):
        await message.answer(message.text)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
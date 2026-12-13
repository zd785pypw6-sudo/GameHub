import os
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN in the hosting service environment variables.")
if not WEBAPP_URL or not WEBAPP_URL.startswith("https://"):
    raise RuntimeError("Set WEBAPP_URL to your public HTTPS game address.")

logging.basicConfig(level=logging.INFO)
bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="🎮 ИГРАТЬ",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]])
    await message.answer(
        "Добро пожаловать в <b>GameHub</b>!\n\n"
        "Нажми кнопку ниже, чтобы открыть игру «Побег Серёжи».",
        reply_markup=keyboard
    )

@dp.message(F.text)
async def other_text(message: Message):
    await message.answer("Нажми /start, чтобы открыть кнопку игры.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

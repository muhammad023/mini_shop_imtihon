import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import (
    CallbackQuery
)
from sqlalchemy import insert
from dotenv import load_dotenv
from buttons import *
from db import sessions, Order, Base, engine
from loader import dp
from handlers import customer, seller
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")


# ---------------- START ----------------
@dp.message(F.text == '/start')
async def start(message: Message):
    await message.answer(
        f"""👋 Assalomu alaykum {message.from_user.first_name}!

🛍 Mini Market botiga xush kelibsiz!

Bu bot orqali siz:
🔎 Mahsulotlarni ko‘rishingiz
🔍 Kerakli mahsulotni qidirishingiz
🛒 Oson va tez buyurtma berishingiz mumkin

Agar siz sotuvchi bo‘lsangiz:
🏪 Yangi mahsulot qo‘shish
✏️ Mahsulotlarni tahrirlash
❌ Mahsulotlarni o‘chirish imkoniyati mavjud
📌 Iltimos, quyidagi menyudan foydalaning va davom eting!""",
        reply_markup=role_button()
    )

"""
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/muhammad023/mini-market.git
git push -u origin main
"""



async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
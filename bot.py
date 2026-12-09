import asyncio, os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup, Message,
                           MenuButtonWebApp, WebAppInfo)

TOKEN = os.environ["BOT_TOKEN"]          # export BOT_TOKEN=123:ABC
URL   = "https://YOURNAME.github.io/tg-scam-demo/"

bot, dp = Dispatcher(), None
bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(m: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="Open the demo", web_app=WebAppInfo(url=URL))
    ]])
    await m.answer("Runs entirely in a Mini App. Tap to open.", reply_markup=kb)

@dp.message(Command("menu"))
async def menu(m: Message):
    await bot.set_chat_menu_button(
        chat_id=m.chat.id,
        menu_button=MenuButtonWebApp(text="Demo", web_app=WebAppInfo(url=URL)))
    await m.answer("Menu button set for this chat.")

async def main():
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="Demo", web_app=WebAppInfo(url=URL)))
    await dp.start_polling(bot)

asyncio.run(main())

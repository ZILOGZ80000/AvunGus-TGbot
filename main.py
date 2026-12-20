import asyncio
from aiogram import F, Bot, Dispatcher, types, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ChatType
from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.types import BotCommand, BotCommandScopeDefault

import os
from dotenv import load_dotenv
load_dotenv()
from apscheduler.schedulers.asyncio import AsyncIOScheduler

import random
from vars import *
import defs
import base_cmds
import ponos
import sl_cmds
import hard_cmds

if os.getenv("BETA")=="1":
    BOT_TOKEN = os.getenv("TEST_BOT_TOKEN", "7603862674:AAH9HZnfnOtZJBSd0-nF3sBSi67Ts5-08XE")
else:
    BOT_TOKEN = os.getenv("BOT_TOKEN", "7603862674:AAEsXZW2pmEe_CiW49QxrvgHC_NEyeYH8kM")

bot = Bot(token=BOT_TOKEN)
defs.bot = bot
dp = Dispatcher()










@dp.message(F.sticker)
async def sticker_handler(message: Message):
    if message.chat.type == ChatType.PRIVATE:
        await message.reply_sticker(random.choice(sticers))



commands = [
        BotCommand(command="start", description="перезапустить авунгуса"),
        BotCommand(command="roate", description="вкл/выкл разворот слов"),
        BotCommand(command="voice2text", description="вкл/выкл расшифровка голосовых"),
        BotCommand(command="say", description="текст в речь"),
        BotCommand(command="say2", description="текст в речь разными голосами"),
        BotCommand(command="coin", description="подбросить монетку"),
        BotCommand(command="rand", description="случайное число"),
        BotCommand(command="bing", description="прикольная картинка"),
        BotCommand(command="weather", description="погода"),
        BotCommand(command="auto_game", description="абобус"),
        BotCommand(command="cat_tips", description="совет от кота"),
        BotCommand(command="summer", description="до лета 🌞"),
        BotCommand(command="winter", description="до зимы 🌨"),
        BotCommand(command="autumn", description="до осени 🍁"),
        BotCommand(command="spring", description="до весны 🌱"),
        BotCommand(command="sub", description="подписка на рассылку погоды"),
        BotCommand(command="ponos", description="включить понОС"),
        BotCommand(command="figlet", description="сделать банер"),
        #BotCommand(command="music", description="найти музыку"),
        BotCommand(command="gen_image", description="сгенерировать картинку"),
        BotCommand(command="num_game", description="Игра «Угадай число»"),
        #BotCommand(command="rhhfykvguvfhvhi", description="иарнтрирпнгррппрмпп"),
        BotCommand(command="cat", description="котики!"),
        BotCommand(command="translator", description="переводчик"),
        BotCommand(command="wiki", description="Поиск по википедии"),
        BotCommand(command="help", description="хлеб 🍞"),
        BotCommand(command="info", description="информация о боте"),
        ] # скрытые команды: /bug , /newcat , /zakazat_hleb , /zagovor_uhonyh , /versions , /stop_num_game , /info_lib ну и команды админ панели

async def main():
    sh = AsyncIOScheduler(timezone="Europe/Moscow")
    db = defs.DB(sh)
    dp["db"] = db
    await bot.set_my_commands(commands, BotCommandScopeDefault())
    sh.add_job(defs.send_daily_weather, "cron", hour=6, minute=0,kwargs={"bot": bot, "db": db})
    sh.start()
    dp.include_router(ponos.router)
    dp.include_router(base_cmds.router)
    dp.include_router(sl_cmds.router)
    dp.include_router(hard_cmds.router)
    await dp.start_polling(bot)
if __name__ == "__main__":
    print("amongus")
    print("это значит бот запущен")
    asyncio.run(main())
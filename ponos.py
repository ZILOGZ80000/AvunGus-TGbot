import asyncio
from aiogram import Router, F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import Message, CallbackQuery

import random
router = Router()
spinner = ["\\","|","/","-"]

@router.message(Command("ponos"))
async def ponOS_command(message: Message):
    ponos_kb = InlineKeyboardBuilder()
    # добавляем кнопки
    for i in [
        "Калькулятор",
        "Ундекс",
        "тг",
        "ютуб",
        "инстаграм",
        "Doom",
        "сапер",
        "разрыв-пердака",
        #"НетСкул",
        "symbolic-cat-meow",
        "↑↑шо-сверху?↑↑",
        "выключить ПонОС",
    ]:
        ponos_kb.button(text=i, callback_data=i)
    ponos_kb.adjust(1)
    await message.reply("Загрузка PonOS...")
    m = await message.reply("-")
    
    await m.delete()
    await message.reply("Добро пожаловать в ponOS 1.0")
    await message.reply("mеню", reply_markup=ponos_kb.as_markup())


# calculator
@router.callback_query(F.data == "Калькулятор")
async def calculator_callback(callback: CallbackQuery):
    await callback.message.answer("""
→→→→→→→→→→→→→→→→→→→→→
↑ ПонОС Калькулятор ↓
↑                   ↓
↑     2 + 2 = 5     ↓
↑                   ↓
←←←←←←←←←←←←←←←←←←←←←
    """)


# yandex
@router.callback_query(F.data == "Ундекс")
async def yandex_callback(callback: CallbackQuery):
    m = await callback.message.reply("""
→→→→→→→→→→→→→→→→→→→→
↑   Ундекс поиск   ↓
↑                  ↓
↑ ________________ ↓
↑ | Ниче не найдется  | ↓
←←←←←←←←←←←←←←←←←←←←""")
    await asyncio.sleep(3)
    await m.edit_text("""
→→→→→→→→→→→→→→→→→→→→
↑ Ундекс завис      ↓
↑ погоди пока мы какаем↓
←←←←←←←←←←←←←←←←←←←←""")
    await asyncio.sleep(3)
    await m.delete()


# tg
@router.callback_query(F.data == "тг")
async def tg_callback(callback: CallbackQuery):
    m = await callback.message.reply("""
→→→→→→→→→→→→→→→→→→
↑  Телеграм чат  ↓
↑                ↓
↑ () AvunGus     ↓
↑                ↓
↑ () symbolic... ↓
↑                ↓
↑ () sushi stu...↓
↑                ↓
↑  выберите чат  ↓
←←←←←←←←←←←←←←←←←←""")
    await asyncio.sleep(5)
    await m.edit_text("""
→→→→→→→→→→→→→→→→→→
↑  Телеграм чат  ↓
↑                ↓
↑   нет инета    ↓
←←←←←←←←←←←←←←←←←←""")
    await asyncio.sleep(5)
    await m.delete()


# youtube
@router.callback_query(F.data == "ютуб")
async def youtube_callback(callback: CallbackQuery):
    await callback.message.reply("""
→→→→→→→→→→→→→→→→→→
↑      Ютуб      ↓
↑                ↓
↑  включи ВПН    ↓
←←←←←←←←←←←←←←←←←←""")


# instagram
@router.callback_query(F.data == "инстаграм")
async def instagram_callback(callback: CallbackQuery):
    login_kb = InlineKeyboardBuilder()
    # создаем кнопку
    login_kb.button(text="войти", callback_data="instagram_login")
    await callback.message.reply(
        f"""
→→→→→→→→→→→→→→→→→→
↓  Войти в инсту ↓
↓                ↓
↓  логин: [{callback.message.from_user.first_name[:3]}] ↓ 
↓  пароль:[    ] ↓
↓                ↓
←←←←←←←←←←←←←←←←←←""",
        reply_markup=login_kb.as_markup(),
    )


@router.callback_query(F.data == "instagram_login")
async def instagram_login_callback(callback: CallbackQuery):
    # создаем диалоговое окно (как alert("text") в жс)
    # это делается спомощью я забыл
    # пусь будет callback.message.answer("text",alert=True)
    await callback.message.answer("неверный логин или пароль", alert=True)


# doom
@router.callback_query(F.data == "Doom")
async def doom_callback(callback: CallbackQuery):
    ponos_9X_kb = InlineKeyboardBuilder()
    # создаем кнопку
    ponos_9X_kb.button(text="go to ponOS 9X", callback_data="ponOS_9X")
    await callback.message.reply(
        """
→→→→→→→→→→→→→→→→
↑    Doom 1    ↓
↑              ↓
↑ Error:       ↓
↑ ponOS nt not ↓
↑ supported    ↓
↑ swith to     ↓
↑ ponOS 9X     ↓
←←←←←←←←←←←←←←←←
""",
        reply_markup=ponos_9X_kb.as_markup(),
    )


@router.callback_query(F.data == "ponOS_9X")
async def ponOS_9X_callback(callback: CallbackQuery):
    system_kb = InlineKeyboardBuilder()
    # создаем кнопки
    for i in [
        "PonOS 1.0",
        "PonOS 2.0",
        "PonOS NT 2,2.1...",
        "PonOS 3.0",
        "PonOS 3.1",
        "PonOS NT 4.0",
        "PonOS 95",
        "PonOS 98",
        "PonOS ME",
        "PonOS 2000",
        "PonOS XP",
        "PonOS 7",
        "PonOS 8",
        "PonOS 8.1",
        "PonOS 10",
        "PonOS 11",
    ]:
        system_kb.button(text=i, callback_data=i)
    system_kb.adjust(1)
    await callback.message.answer(
        "Select the ponOS version:", reply_markup=system_kb.as_markup()
    )


@router.callback_query(F.data[:6] == "PonOS ")
async def ponOS_callback(callback: CallbackQuery):
    m = await callback.message.answer("Download ponOS... -")
    for i in spinner*3:
        await m.edit_text(f"Download ponOS... {i}")
        await asyncio.sleep(0.2)
    await m.edit_text("Downloading ponOS... Done!")
    await asyncio.sleep(1)
    await m.edit_text("Installing ponOS... -")
    for i in range(10):
        for i in spinner*2:
            await m.edit_text(f"Installing ponOS... {i}")
            await asyncio.sleep(0.3)
    await m.edit_text("Install ponOS... Done!")
    await asyncio.sleep(3)
    await m.delete()
    await m.answer("PonOS installed!")
    await asyncio.sleep(3)
    await callback.message.answer("please restart ponOS")


# sapper
@router.callback_query(F.data == "сапер")
async def sapper_callback(callback: CallbackQuery):
    sapper_kb = InlineKeyboardBuilder()
    # создаем кнопки в 3 ряда
    for i in ["💥", "💥", "💥", "💥", "💥", "💥", "💥", "💥", "💥"]:
        sapper_kb.button(text=i, callback_data="sapper")
        sapper_kb.adjust(3)
    await callback.message.reply(
        """
→→→→→→→→→→→→
↑   Сапер   ↓
↑           ↓
""",
        reply_markup=sapper_kb.as_markup(),
    )


@router.callback_query(F.data == "sapper")
async def sapper_callback(callback: CallbackQuery):
    await callback.message.answer("ты праиграл")


# разрыв-пердака
@router.callback_query(F.data == "разрыв-пердака")
async def razryv_perdaka_callback(callback: CallbackQuery):
    await callback.message.reply(f"""
→→→→→→→→→→→→→→→→→→→→
↑ разрыв пердака   ↓
↑                  ↓
↑ пердак разорвался↓
↑ с мощностью:     ↓
↑ {random.randint(1, 100)}% ↓
←←←←←←←←←←←←←←←←←←←←←""")


# netschool
'''
@router.callback_query(F.data == "НетСкул")
async def netschool_callback(callback: CallbackQuery):
     m = await callback.message.reply(f"""
→→→→→→→→→→→→→→→→→→→→→→
↑ электронный дневник ↓
↑                     ↓
↑   добро пожаловать  ↓
↑ {callback.message.from_user.first_name} ↓
↑                     ↓
←←←←←←←←←←←←←←←←←←←←←←
    """)
    await asyncio.sleep(5)
    await m.edit_text("""
→→→→→→→→→→→→→→→→→→→→→→
↑ электронный дневник ↓
↑                     ↓
↑    ← чето там →     ↓
↑_____________________↓
↑ математика:    2    ↓
↑ русский язык:  3    ↓
↑ литература:    3    ↓
↑ физра:         -1   ↓
↑                     ↓
←←←←←←←←←←←←←←←←←←←←←←""")
'''


# symbolic-cat-meow
@router.callback_query(F.data == "symbolic-cat-meow")
async def symbolic_cat_meow_callback(callback: CallbackQuery):
    await callback.message.reply("""
→→→→→→→→→→→→→→→→→→→→→
↑ symbolic-cat-meow ↓
↑                   ↓
↑ сдесь играть нелза↓
↑ сайт: symbolic-cat-meow.netlify.app
↑ тг: @symbolic_cat_meow
↑ тг бот: @symbolic_cat_meow_bot
←←←←←←←←←←←←←←←←←←←←←""")


# ↑↑шо-сверху?↑↑
@router.callback_query(F.data == "↑↑шо-сверху?↑↑")
async def sho_sverhu_callback(callback: CallbackQuery):
    await callback.message.reply("отсылка к моей игре :3 ^_^")


# выключить ПонОС
@router.callback_query(F.data == "выключить ПонОС")
async def off_ponOS_callback(callback: CallbackQuery):
    await callback.message.reply("выключение...")
    await asyncio.sleep(3)
    await callback.message.delete()
    await callback.message.answer("ПонОС выключен")
    await asyncio.sleep(3)
import asyncio

from aiogram import Router, F
from aiogram.filters import CommandStart,Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import Message, CallbackQuery,FSInputFile,CommandObject
from aiogram.enums import ChatType

from vars import *
import random
from datetime import datetime, timedelta, date
from pathlib import Path
from defs import *
router = Router()

inline_kb = InlineKeyboardBuilder()
inline_kb.button(text="Добавить меня в чатик ^⁠_⁠^", url="https://t.me/AvunGus_bot?startgroup=true")
inline_kb.button(text="Что я умею?", callback_data="help")
inline_kb.adjust(1)


#########
@router.callback_query(F.data == "help")
async def help_callback(callback: CallbackQuery):
    await callback.message.answer(help)

@router.message(CommandStart())
async def start_command(message: Message,db: DB):
    await message.reply("Привет! Я AvunGus развлекательный чат бот :)", reply_markup=inline_kb.as_markup())
    db.create_user(message.from_user.id)

@router.message(Command("startt"))
async def startt_command(message: Message):
    await message.reply("Привет! Я твой первый бот на aiogram")  # пасхалка
    # и да это был мой первый бот который начинался с повтарения слов(команды роате не было 😛)


#########
@router.message(Command("roate"))
async def roate_command(message: Message, db: DB):
    id = message.from_user.id
    v = db.get_value(id,"roate")
    db.set_value(id,"roate",not v)
    await message.reply(f"Разворот слов {'включен' if not v else 'выключен'}")

@router.message(Command("bug"))
async def bug_command(message: Message):
    if not message.text.replace("/bug", "").replace("@AvunGus_bot","").strip():
        await message.reply("Пиши /bug [описание бага/идеи]")
        return

    await sendtoadmins(message, "сообщил о баге/идее")
    await message.reply("Спасибо! Отряд специально обученных обезьян уже выехал")
@router.message(Command("newcat"))
async def newcat_command(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        await message.reply("Напиши имя котика и ASCII-арт после команды!")
        return

    await message.reply("Твой котик отправлен на проверку :3")
    if random.randint(0, 1000) == 623:
        for msg in [
            "🐱 Мяу?",
            "🎉 Ты получил редкое достижение «Мяу»!",
            "/⁠ᐠ⁠｡⁠ꞈ⁠｡⁠ᐟ⁠\ Ты можешь получить уникальные вещи в (правда еще не доделланной) игре Symbolic Cat(meow), скоро бот скинет тебе промокод. Сайт(нужен впн): symbolic-cat.netlify.app"
            ]:
            await message.reply(msg)
        await sendtoadmins(message,f"получил достижение «Мяу!»")

    await sendtoadmins(message, "хочет добавить котика")
#########
@router.message(Command("info"))
async def info_command(message: Message):
    await message.reply(info)
@router.message(Command("info_lib"))
async def about_lib_command(message: Message):
    await message.reply(info_lib)
# хз зачем тут библиотеки и сервисы (стырил идею у жекабота) но лол

@router.message(Command("cat"))
async def cat_command(message: Message):
    await message.reply(Path("каты.txt").read_text())
@router.message(Command("help"))
async def help_command(message: Message):
    await message.reply(random.choice(bread_help))

@router.message(Command("cat_tips"))
async def cat_tips_command(message: Message):
    tip = random.choice(cat_tips)
    m = await message.reply("⏳")
    msg = ""
    for ch in tip.split():
        msg += ch
        if ch in [" ","\n"]:
            continue
        else:
            await m.edit_text(msg)
        await asyncio.sleep(0.3)
@router.message(Command("zagovor_uhonyh"))
async def zagovor_uhonyh_command(message: Message):
    await message.reply("внимание вы можете умереть от кринжа, я писал следуйщие тексты когда мне было 0 лет 8 месяцев 21 день 15 часов 1 минута и 3 секунды")
    await message.reply(random.choice(pizdatiy_zagovor))  # боже
lolbuilder = InlineKeyboardBuilder()
lolbuilder.button(text="кто так долго возит хлеб?????", callback_data="who_is_bringing_the_bread")


@router.message(Command("zakazat_hleb"))
async def zakazat_hleb_command(message: Message):
    if message.text[14:] == "":
        await message.reply("❗ Укажи город и адрес(улица,дом,квартира) после команды.\nПример: /zakazat_hleb ульяновск, улица пушкина дом колотушкина квартира 137")  # ахахахахахахахахахахахахахахахахахахаххаахахахахахахахаххахахахахах
        return
    await message.reply(f"✅ заказ отправлен\nℹ️ он прибудет через {random.randint(0, 999999999999)} лет",reply_markup=lolbuilder.as_markup())
    await sendtoadmins(message, "хочет заказать хлеб")  # кто живет в вешкайме я реально принесу хлебушек


@router.callback_query(F.data == "who_is_bringing_the_bread")
async def who_is_bringing_the_bread_callback(callback: CallbackQuery):
    photo = FSInputFile("cat1.jpg")
    await callback.message.answer_photo(photo=photo,caption="котик\n\nон возит я ему оплачиваю - китикетами (это не реклам корма)")

@router.message(Command("versions"))
async def versions_command(message: Message):
    await message.reply(Path("версии бота.txt").read_text())

#########
@router.message(Command("coin"))
async def coin_command(message: Message):
    abobus228 = random.randint(1, 2)
    if abobus228 == 1:
        await message.reply("🌚 Решка!")
    else:
        await message.reply("🌝 Орёл!")


@router.message(Command("rand"))
async def rand_command(message: Message):
    args = message.text.split()[1:]
    try:
        if len(args) == 0:
            await message.reply("Напиши промежуток, например «/rand 20 100» (от 20 до 100) или «/rand 10» (от 1 до 10)")
            return

        start = int(args[0]) if len(args) > 1 else 1
        end = int(args[1]) if len(args) > 1 else int(args[0])

        if start > end:
            start, end = end, start

        random_num = random.randint(start, end)
        await message.reply(f"держи: {str(random_num)}")

    except (ValueError, IndexError):
        await message.reply("Ошибка: Указаны некорректные числа. Пример: /rand 10 или /rand 20 100")


@router.message(Command("summer"))
async def summer_command(message: Message):
    today = date.today()
    summer = date(today.year, 6, 1)
    if today > summer:
        summer = date(today.year + 1, 6, 1)

    days_left = (summer - today).days
    await message.reply(f"До лета осталось {days_left} дней! 🌞")


@router.message(Command("winter"))
async def winter_command(message: Message):
    today = date.today()
    winter = date(today.year, 12, 1)
    if today > winter:
        winter = date(today.year + 1, 12, 1)
    days_left = (winter - today).days
    await message.reply(f"До зимы осталось {days_left} дней! 🌨")


@router.message(Command("autumn"))
async def autumn_command(message: Message):
    today = date.today()
    autumn = date(today.year, 9, 1)
    if today > autumn:
        autumn = date(today.year + 1, 9, 1)
    days_left = (autumn - today).days
    await message.reply(f"До осени осталось {days_left} дней! 🍁")


@router.message(Command("spring"))
async def spring_command(message: Message):
    today = date.today()
    spring = date(today.year, 3, 1)
    if today > spring:
        spring = date(today.year + 1, 3, 1)
    days_left = (spring - today).days
    await message.reply(f"До весны осталось {days_left} дней! 🌱")


@router.message(Command("auto_game"))
async def auto_game_command(message: Message):
    if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
        ls_kb = InlineKeyboardBuilder()
        ls_kb.button(text="начать в лс", url="https://t.me/AvunGus_bot?start=auto_game")
        await message.reply("Команда работает только в лс",reply_markup=ls_kb.as_markup())
        return
    max_attempts = 50
    attempt = 0

    while attempt < max_attempts:
        dice_message = await message.answer_dice(emoji="🎰")
        await asyncio.sleep(2)

        if dice_message.dice.value == 64:
            await message.answer(f"Джекпот! Игра завершена 🏆\nПопыток: {attempt + 1} ")
            return

        attempt += 1
        await asyncio.sleep(1) 
    await message.answer("Достигнут лимит попыток ⏳")  # эта штука перестала выигровать
@router.message(CommandStart(deep_link=True))
async def start_game_command(message: Message, command: CommandObject):
    if command.args == "auto_game":
        await auto_game_command(message)
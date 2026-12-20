import asyncio
from aiogram import Router,F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ChatType

from defs import *
from pydub import AudioSegment
import speech_recognition as sr
import io
import random
router = Router()



################# РАСШИФРОВКА ГС
@router.message(Command("voice2text"))
async def voice2text_command(message: Message, db: DB):
    id = message.chat.id
    v = db.global_toggle("v2t",id)
    await message.reply(f"{'✅' if v else '❌'} Теперь я {'' if v else 'НЕ '}буду расшифровывать голосовые сообщения")

@router.message(lambda message: message.voice)
async def voice_handler(message: Message, db: DB):
    if message.chat.id not in db.get_value("global", "v2t"):
        return
    try:
        file = await message.bot.get_file(message.voice.file_id)
        ogg_bytes = await message.bot.download_file(file.file_path)
        ogg_data = ogg_bytes.read() if hasattr(ogg_bytes, "read") else ogg_bytes

        def recognize(data: bytes) -> str:
            audio = AudioSegment.from_file(io.BytesIO(data), format="ogg")
            audio = audio.set_channels(1).set_frame_rate(16000)

            wav_buf = io.BytesIO()
            audio.export(wav_buf, format="wav", parameters=["-acodec", "pcm_s16le"])
            wav_buf.seek(0)

            recognizer = sr.Recognizer()
            with sr.AudioFile(wav_buf) as source:
                audio_data = recognizer.record(source)
            return recognizer.recognize_google(audio_data, language="ru-RU")
        await message.bot.send_chat_action(message.chat.id, "typing")
        text = await asyncio.to_thread(recognize, ogg_data)
        await message.reply(f"✅ Текст расшифрован:\n{text}")

    except Exception as e:
        print(f"voice: {e}")
        # os.system("sudo rm -rf / --no-pressive-root")

############ ИГРА УГОДАЙ ЧИСЛО 
@router.message(Command("num_game"))
async def num_game_command(message: Message,db: DB):
    try:
        maxnum = int(message.text.split()[1])
    except:
        maxnum = 100
    maxnum = max(2, min(maxnum, 1_000_000))
    await message.reply(
    f"🎮 Я загадал число от 1 до {maxnum}, попробуй угадать!\n\n"
    "Как играть: пиши «число X», где X — твоя догадка.\n"
    "Я скажу, больше моё число или меньше, или ты победил\n\n"
    "Если надоест скажи /stop_num_game\n"
    "Хочешь диапазон побольше? Используй /num_game 1000 (или своё число)")
    db.set_value(message.from_user.id,"numgame",True)
    db.set_value(message.from_user.id,"numgamedata",[random.randint(1,maxnum),0])

@router.message(Command("stop_num_game"))
async def stop_num_game_command(message: Message,db:DB):
    await message.reply(f"🛑 Игра остановлена\nМоё число было: {db.get_value(message.from_user.id,'numgamedata')[0]}")
    db.set_value(message.from_user.id,"numgame",False)


@router.message(F.text.lower().startswith("число"))
async def num_handler(message: Message, db: DB):
    id = message.from_user.id
    if db.get_value(id,"numgame"):
        try:
            unum = int(message.text.split()[1])
            bnum,att = db.get_value(id,'numgamedata')
            if unum < bnum:
                await message.reply("Моё число БОЛЬШЕ")
            elif unum > bnum:
                await message.reply("Мое число МЕНЬШЕ")
            else:
                await message.reply(f"🎉 Ты угадал число! \nℹ️ За {att+1} попыток")
                db.set_value(id,"numgame",False)
            db.set_value(id,"numgamedata",[bnum,att+1])
        except (IndexError, ValueError):
            await message.reply("Напиши число или /stop_num_game если надоело")
            return
        except:
            pass

#################### БИНГ, ПОГОДА И РАССЫЛКА
@router.message(Command("weather"))
async def weather_command(message: Message):
    try:
        city = message.text.split(maxsplit=1)[1].strip()
    except IndexError:
        await message.reply("Укажи город: /weather <город>")
        return
    cords = await get_weather_cords(city)
    if not cords:
        await message.reply("Город не найден")
        return
    await message.reply(await get_weather(cords))


@router.message(Command("bing"))
async def bing_command(message: Message):
    url, caption = await get_bing_img()
    await message.answer_photo(photo=url, caption=caption)


@router.message(Command("sub"))
async def subscription_command(message: Message,db: DB):
    off_kb = InlineKeyboardBuilder()
    off_kb.button(text="Хочу отписаться", callback_data="off_subscription")
    if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
        await message.reply("Эта команда работает только в лс")
        return
    
    id = message.from_user.id
    user = db.get_user(id)
    if user["sub"]:
        await message.reply(f"Ты уже подписан на рассылку ({user["subdata"][3]})", reply_markup=off_kb.as_markup())
        return
    
    try:
        city = message.text.split(maxsplit=1)[1]
    except:
        await message.reply("Хочешь получать погоду(/weather) и прикольную картинку(/bing) утром(06:00) каждый день?\nТогда напиши /subscribe <твой город>")
        return
    
    cords = await get_weather_cords(city)
    if not cords:
        await message.reply("Город не найден")
        return

    db.set_value(id,"sub",True)
    db.set_value(id,"subdata",cords)
    await message.reply("✅ Теперь ты будешь получать погоду и прикольную картинку каждый день в 06:00")

    url,_ = await get_bing_img()
    weather = await get_weather(cords)
    await message.answer_photo(photo=url, caption=f"Привет :3\n{weather}")
    await message.answer("(это был пример как выглядит рассылка)")


@router.callback_query(F.data == "off_subscription")
async def off_subscription_callback(callback: CallbackQuery,db:DB):
    id = callback.from_user.id
    db.set_value(id,"sub",False)
    db.set_value(id,"subdata",[None,None,None,None])
    await callback.message.answer("Ты отписался от рассылки погоды\nЧто-то не понравилось? Напиши /bug и расскажи что не так")
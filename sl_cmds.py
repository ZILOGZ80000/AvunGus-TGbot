import asyncio
from aiogram import Router, F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message,FSInputFile,BufferedInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import Message, CallbackQuery,FSInputFile

import aiohttp
import io
import os
import gtts
import edge_tts
import random
import string
import pyfiglet
import wikipedia
from deep_translator import GoogleTranslator
from vars import *
import base64
router = Router()
say2cache = {}
tlangcache = {}
cf_ai_token = os.getenv("CF_AI_TOKEN")
cf_ai_link = f"https://api.cloudflare.com/client/v4/accounts/{os.getenv('CF_ACCOUNT_ID')}/ai/run/@cf/black-forest-labs/flux-1-schnell"

@router.message(Command("say"))
async def say_command(message: Message):
    text = message.text.replace("/say","").replace("@AvunGus_bot","")
    if not text:
        await message.reply("Напиши что я должен сказать. Например: /say Привет")
        return
    def make_audio():
        tts = gtts.gTTS(text, lang="ru")
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf.read()
    try:
        audio = await asyncio.to_thread(make_audio)
        await message.reply_audio(BufferedInputFile(audio, filename="audio.mp3"))
    except Exception as e:
        await message.reply(f"Произошла ошибка при создании аудио: {e}")

@router.message(Command("say2"))
async def say2_command(message: Message):
    text = message.text.replace("/say2","").replace("@AvunGus_bot","")
    if not text:
        await message.reply("Напиши что я должен сказать. Например: /say2 Привет")
        return
    sid = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    say2cache[sid] = text
    l = ["русский", "русский", "английский", "английский", "английский"]
    g = InlineKeyboardBuilder()
    for i in range(5):
        g.button(text=f"🔊 {i + 1} ({l[i]})", callback_data=f"say2_{i}_{sid}")
    g.adjust(1)
    await message.reply("Выбери голос:",reply_markup=g.as_markup())
@router.callback_query(F.data.startswith("say2_"))
async def say2_callback(callback: CallbackQuery):
    _, voice,sid = callback.data.split("_")
    voice = ["ru-RU-SvetlanaNeural","ru-RU-DmitryNeural","en-US-JennyNeural","en-US-GuyNeural","en-US-AriaNeural"][int(voice)]
    text = say2cache[sid]
    try:
        audio_bytes = bytearray()
        async for chunk in  edge_tts.Communicate(text, voice).stream():
            if chunk["type"] == "audio":
                audio_bytes.extend(chunk["data"])
        await callback.message.answer_voice(BufferedInputFile(bytes(audio_bytes), filename="audio.mp3"))
    except Exception as e:
        await callback.message.answer(f"Ошибка при создании аудио: {e}")
    finally:
        del say2cache[sid]
        await callback.message.delete()
@router.message(Command("figlet"))
async def figlet_command(message: Message):
    text = message.text.replace("/figlet","").replace("@AvunGus_bot","")
    if not text:
        await message.reply("Напиши текст для баннера. Например: /figlet Privet")
        return
    await message.reply(f"<pre>{pyfiglet.figlet_format(text)}\ufff6</pre>", parse_mode="HTML")

@router.message(Command("wiki"))
async def wiki_command(message: Message):
    try:
        wikipedia.set_lang("ru")
        text = message.text.replace("/wiki", "").replace("@AvunGus_bot", "").strip()
        if not text:
            await message.reply("Укажи поисковый запрос после команды\nПример: /wiki кот")
            return

        def search():
            res = wikipedia.search(text)
            if not res:
                return None, None
            return res, wikipedia.summary(res[0], sentences=1)

        res, summary = await asyncio.to_thread(search)
        if not res:
            await message.reply("Ничего не найдено")
            return

        await message.reply("Найдено: " + ", ".join(res))
        await message.answer(summary)
    except Exception as e:
        await message.reply(f"Ошибка: {e}")
@router.message(Command("translator"))
async def translite_command(message: Message):
    text = message.text.replace("/translator","").replace("@AvunGus_bot","")
    if not text:
        await message.reply("Укажи текст для перевода после команды.\nПример: /translator Привет")
        return
    sid = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    tlangcache[sid] = text
    builder = InlineKeyboardBuilder()
    for lang_name, lang_code in langs.items():
        builder.button(text=lang_name, callback_data=f"lang_{lang_code}_{sid}")
    builder.adjust(2)
    await message.answer("🌍 Выбери язык перевода:", reply_markup=builder.as_markup())


@router.callback_query(F.data.startswith("lang_"))
async def handle_translation(callback: CallbackQuery):
    try:
        _, lang_code, sid = callback.data.split("_", 2)
        translated = GoogleTranslator(source="auto", target=lang_code).translate(tlangcache[sid])
        await callback.message.edit_text(f"✅ Перевод: {translated}\n🌍Язык: {lang_code}")
    except Exception as e:
        await callback.message.edit_text(f"⚠ Ошибка: {e}")
    finally:
        await callback.answer()
        del tlangcache[sid]

@router.message(Command("gen_image"))
async def gen_image_command(message: Message):
    try:
        prompt = message.text.split(maxsplit=1)[1].strip()
    except IndexError:
        return await message.reply("Напиши что я должен нарисовать. Например: /gen_image кот в космосе")
    msg = await message.reply("Рисую...")

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(cf_ai_link,
                                   headers={
                                    "Authorization": f"Bearer {cf_ai_token}",
                                    "Content-Type": "application/json"},
                                    json={
                                    "prompt": prompt,
                                    "steps": 4}
                                    ) as response:
                if response.status != 200:
                    e = await response.text()
                    return await msg.edit_text(f"Ошибка: {response.status} {e}. Попробуй еще раз через 5 мин или пиши /bug")
                data = await response.json()
        if not data.get("success"):
            return await msg.edit_text(f"Ошибка: {data.get('errors')}. Попробуй еще раз через 5 мин или пиши /bug")
        
        await message.reply_photo(photo=BufferedInputFile(base64.b64decode(data["result"]["image"]),filename="ai.png"),caption=f"Сгенерировано по запросу: {prompt}")
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f"Ошибка: {str(e)}. Попробуй еще раз через 5 мин или пиши /bug")
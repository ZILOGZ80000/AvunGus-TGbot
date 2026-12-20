from datetime import datetime
import json
import aiohttp
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import copy
import os

bot = None
agi = int(os.getenv("ADM_GROUP_ID") or "-1002636652972")

async def sendtoadmins(message, prefix):
    user = message.from_user
    await bot.send_message(chat_id=agi,
    parse_mode="Markdown",
    text=f"Сообщение от @{user.username} [айди](tg://user?id={user.id}) ({prefix}):\n {message.text.strip()}")

class DB:
    def __init__(self,sh: AsyncIOScheduler = None):
        with open("авунгус с нуля/db.json", "r", encoding="utf-8") as f:
            self.json = json.load(f)
        self.nud = {
            "roate":True,
            "sub":False,
            "subdata":[None,None,None,None],
            "numgamedata":[0,0],
            "numgame":False
        }
        if sh:
            sh.add_job(self.save, trigger="interval", seconds=600)
    def create_user(self,id):
        id = str(id)
        if id not in self.json:
            self.json[id] = copy.deepcopy(self.nud)
    def get_user(self,id):
        id = str(id)
        if id in self.json:
            return copy.deepcopy(self.json[id])
        else:
            self.create_user(id)
            return copy.deepcopy(self.nud)
    def get_value(self,id,value):
        id = str(id)
        if id in self.json:
            return self.json[id][value]
        else:
            return self.nud[value]
    def set_value(self,id,value,v):
        id = str(id)
        if id not in self.json: 
            self.create_user(id)
        self.json[id][value] = v
    def save(self):
        f = open("авунгус с нуля/db.json", "w", encoding="utf-8")
        json.dump(self.json,f, ensure_ascii=False, indent=2)
        f.close()
    def global_toggle(self,value,v):
        if v in self.json["global"][value]:
            self.json["global"][value].remove(v)
            return False
        else:
            self.json["global"][value].append(v)
            return True







######################### ПОГОДА
def get_weather_desc(code: int) -> str:
    # Расширенный список кодов
    codes = {
        0: "ясное небо",
        1: "преимущественно ясно",
        2: "переменная облачность",
        3: "пасмурно",
        45: "густой туман",
        48: "изморозь",
        51: "легкая морось",
        53: "умеренная морось",
        55: "сильная морось",
        56: "ледяная морось",
        57: "сильная ледяная морось",
        61: "небольшой дождь",
        63: "умеренный дождь",
        65: "сильный дождь",
        66: "ледяной дождь",
        67: "дождь со снегом",
        71: "небольшой снег",
        73: "умеренный снег",
        75: "сильный снег",
        77: "снежные зерна",
        80: "слабый ливень",
        81: "умеренный ливень",
        82: "сильный ливень",
        85: "снегопад",
        86: "сильный снегопад",
        95: "гроза",
        96: "гроза с мелким градом",
        99: "гроза с крупным градом",
    }
    return codes.get(code, "неизвестная погода")

async def get_weather_cords(city):
    try:
        async with aiohttp.ClientSession() as s:
            r = await s.get("https://geocoding-api.open-meteo.com/v1/search",params={"name": city, "count": 1, "language": "ru"})
            r = await r.json()
            r = r["results"][0]
            return [r["latitude"],r["longitude"],r["timezone"],city]
    except:
        return []

async def get_weather(cords):
    try:
        async with aiohttp.ClientSession() as s:
            r = await s.get("https://api.open-meteo.com/v1/forecast",params={
            "latitude": cords[0],
            "longitude": cords[1],
            "hourly": "temperature_2m,precipitation,weathercode",
            "daily": "weathercode,temperature_2m_max,temperature_2m_min,windspeed_10m_max",
            "timezone": cords[2],
            "forecast_days": 1})
            r = await r.json()
            try:
                morning_temp = r["hourly"]["temperature_2m"][6]
                day_temp = r["hourly"]["temperature_2m"][14]
                evening_temp = r["hourly"]["temperature_2m"][20]
            except KeyError:
                print("[debug] weather err key err:", r) # в старом боте очень часто стало появлятся
                return "🌀 Ошибка формата данных погоды"
            precipitation_times = [
                datetime.fromisoformat(r["hourly"]["time"][i]).strftime("%H:%M")
                for i, val in enumerate(r["hourly"]["precipitation"])
                if val > 0
            ]
            rain_time = ", ".join(precipitation_times) if precipitation_times else "нет"
            return  (
                f"🌆 Погода в {cords[3]} ({cords[2]}):\n"
                f"☀️ Утром (06:00): {morning_temp}°C, {get_weather_desc(r['daily']['weathercode'][0])}\n"
                f"⛅ Днём (14:00): {day_temp}°C, {get_weather_desc(r['hourly']['weathercode'][14])}\n"
                f"🌙 Вечером (20:00): {evening_temp}°C, {get_weather_desc(r['hourly']['weathercode'][20])}\n\n"
                f"💨 Сила ветра: {r['daily']['windspeed_10m_max'][0]} м/с\n"
                f"🌧️ Осадки: {'Дождь' if precipitation_times else 'Нет'} {f'в {rain_time}' if rain_time != 'нет' else ''}"
                    )
    except Exception as e:
        return f"⚠️ Произошла непредвиденная ошибка: {e}"
####################################### 
async def get_bing_img():
    try:
        async with aiohttp.ClientSession() as s:
            r = await s.get("https://www.bing.com/HPImageArchive.aspx?format=js&idx=0&n=1", headers={"User-Agent": "Mozilla/5.0"})
            r = await r.json()
            if not r.get("images"):
                return "https://i5.imageban.ru/out/2026/10/17/e705f316005b5a72052ce70b92e3d37b.png","Ошибка получения данных с Bing"

            idata = r["images"][0]
            return f"https://www.bing.com{idata['url']}",f"Ежедневная картинка дня!\n© {idata['copyright']}"
    except Exception as e:
        return "https://i5.imageban.ru/out/2026/10/17/e705f316005b5a72052ce70b92e3d37b.png",f"Ошибка: {str(e)}"
######################
async def send_daily_weather(bot,db: DB):
    img,_ = await get_bing_img()
    users = copy.deepcopy(db.json)
    for uid,user in users.items():
        if uid == "global":
            continue
        try:
            if user["sub"] and user["subdata"]:
                weather = await get_weather(user["subdata"])
                await bot.send_photo(
                chat_id=int(uid), photo=img, caption=f"Привет :3\n{weather}")
        except: pass
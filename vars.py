import random
sticers = [
    "CAACAgIAAxkBAAIN2GhIEh9Aulh5JHnD8nQ3z-AIFfzoAAIZFAAC6NbiElMLBs5BEX4qNgQ",
    "CAACAgIAAxkBAAIN4GhIEjdFhpa6I9reECl7OEGPrtEEAAIdFAAC6NbiEpD8xJJvs6QxNgQ",
    "CAACAgIAAxkBAAIN42hIEjsWg3vgozLkNM3dn55GKP07AAKHdwACcsSQSJH0RA6FDv6RNgQ",
    "CAACAgIAAxkBAAIN5WhIEkQHo1fUi1JgIS9em3rZZwAB1wAC82IAAhsPwEoeQanV-OXm3jYE",
    "CAACAgIAAxkBAAIN52hIEkQsriaUwBFPQMg70nlo0TihAAIBbQACYXa4SvU93sIAAfLUlTYE",
    "CAACAgIAAxkBAAIN6WhIEkVS35wYAtUFPDIoJGLnRAvYAALWcAAC0Te4SicY6m0wYMMvNgQ",
    "CAACAgIAAxkBAAIN62hIEkXH0hFiO5bwLEtOGjGAzrkmAAJMbAACbzm5SrOSWQeTgqxNNgQ",
    "CAACAgIAAxkBAAIN7WhIEkZ4LDbHQbTvLd8VXICZBqaQAALtagACxAO4SiaSW2ykGWXFNgQ",
    "CAACAgIAAxkBAAIN72hIEkfdqcIf8eCceoK5LU6o1MCnAAJrbwACsSC5SvY6q3sT3XwnNgQ",
    "CAACAgIAAxkBAAIN8WhIEkcF62q0MLRkO7i4n9chv84fAAIzbwACk6a5ShZX3aDqfV9pNgQ",
    "CAACAgIAAxkBAAIN82hIEkfeplkEDFfW5Wba92Y-7dYBAAJnaAACsoq4SurbGwSxavAVNgQ",
    "CAACAgIAAxkBAAIN9WhIEknUZ6iKu3_HO_WuhvobeQrFAAJpbAACG9fASv_8of-kEsAwNgQ",
    "CAACAgIAAxkBAAIN7WhIEkZ4LDbHQbTvLd8VXICZBqaQAALtagACxAO4SiaSW2ykGWXFNgQ",
    "CAACAgIAAxkBAAIN-WhIEklFPOw0wzI_NzOP9vv4AkDWAALgcAACkxO5Sv6LAqzVj8fqNgQ",
    "CAACAgIAAxkBAAIN-2hIEkqAgY23pU_SoEWmp9f5hHkCAAK5bAAC1mm4SqyTID_YyUcMNgQ",
    "CAACAgIAAxkBAAIN_WhIEmCgdK1TrPClA2b45qbRM-uFAAIpZwACemxwSZ38VF7g_B7ENgQ",
    "CAACAgIAAxkBAAIN_2hIEmAZn4nMNEZq9Ets3YOJBmkjAAKyagACHnd5SW4NiBFG47DyNgQ",
    "CAACAgIAAxkBAAIOAWhIEmHYmy2ibKWrWwABBH4qGccdXwACYWYAAooocUmOTOWUgg7MtzYE",
    "CAACAgIAAxkBAAIOA2hIEmFYhHdpg_f2jZPGZEUzMR_TAAIBZQACRY1xSfSM-CjtQJOlNgQ",
    "CAACAgIAAxkBAAIOBWhIEmJAgio73jMwobCkjUWGLLxqAAIEZwAC6zBwSW8jT_7ptDdxNgQ",
    "CAACAgIAAxkBAAIOB2hIEmP-La8RgJAvGJLY8KT5oCnDAAJqagACeeFwSSWB8rw3L9keNgQ",
    "CAACAgIAAxkBAAIOCWhIEmPYrPe0pYBh2xkDB-Qucn1qAAJhWAAC6Jh4SXgIqMUESpv2NgQ",
    "CAACAgIAAxkBAAIOC2hIEmTZ1uhw5_9GWzqvNsTyaQ0DAALpZgACcRNwSUADa4htBrKaNgQ",
    "CAACAgIAAxkBAAIODWhIEmZoj1LAFNJpqplAx8M-d7ZZAALlEwAC6NbiEpragU05GYaDNgQ",
    "CAACAgIAAxkBAAIOD2hIEmesVeqg54x746ypQ3P1Wx07AALmEwAC6NbiEo-2lfONSB9BNgQ",
    "CAACAgIAAxkBAAIOEWhIEmgynk2ihwjk019rX1gJhI0QAALrEwAC6NbiEl2u5JE229SINgQ",
    "CAACAgIAAxkBAAIOE2hIEmkb02wHcuE2XKCapmhjGca1AALqEwAC6NbiEgIrujKu2TEaNgQ",
    "CAACAgIAAxkBAAIOFWhIEmyteyTWDbkSp9B6r0PYmGpJAAJ8EgAC6NbiEmPsH5iQpKCrNgQ",
    "CAACAgIAAxkBAAIOGWhIEnDlTgnMPDINjzRs-EaviledAAK8EAACSJVYSWgpjiMnJLKpNgQ",
    "CAACAgIAAxkBAAIOG2hIEnEkOWi0ZBvjRWxW40GTJ_Q7AAIXEwACrDNYSUByxiAXlBw3NgQ",
    "CAACAgIAAxkBAAIOHWhIEnQG-6P69m7koh9DvTtj_I0OAAJATgACiuCpSxH0NZon5Qr-NgQ",
    "CAACAgIAAxkBAAIOH2hIEnp5KNVXiD_wjr8UM-CGjooaAAKuFAAC6NbiEl-2Vv5QUxJ0NgQ",
    "CAACAgIAAxkBAAIOIWhIEnpAPhvQ4rTuWJreVuq1YtRTAAKvFAAC6NbiEsluQfoTARGENgQ",
    "CAACAgIAAxkBAAIOI2hIEnud0JMxZm0mbxn6ZSJaeSpLAAKwFAAC6NbiEkBvTd4hQ4MfNgQ",
    "CAACAgIAAxkBAAIOJWhIEnt6sYHrs1LxmIQfCLtQF_o1AAKxFAAC6NbiEsrSkHb1eXZ_NgQ",
    "CAACAgIAAxkBAAIOJ2hIEnsZ3b2fOJwViGVWLMhuV0A3AAKyFAAC6NbiEnQ7pB9ekxZPNgQ",
    "CAACAgIAAxkBAAIOKWhIEnyHZKRxyI5C9hkFWbUPznzkAAK3FAAC6NbiEu7TAAGr9ZSF0jYE",
    "CAACAgIAAxkBAAIOK2hIEnyW9PQItkzVeJhTFqQ0JbS_AAK2FAAC6NbiEivTdo5XBhuiNgQ",
    "CAACAgIAAxkBAAIOLWhIEn3imRsO7VEuzYCecLb8E6ZTAAK1FAAC6NbiEkY-EqmBKc_YNgQ","CAACAgIAAxkBAAIONGhIEn5EULuUlhKKILQEOIugJblZAAK5FAAC6NbiEl5RXHcfLNDcNgQ",
    "CAACAgIAAxkBAAION2hIEn--IO1T-e9kfAWhRMy-YCDcAAK6FAAC6NbiEsF1Z53RmfNINgQ",
    "CAACAgIAAxkBAAIOOWhIEn81BIwkERE6e-SGH2wIIyWIAAK7FAAC6NbiElUj7qW1qOc8NgQ",
    "CAACAgIAAxkBAAIOO2hIEoAYMh6IoB3bi-JRD1Hvi97uAAK8FAAC6NbiElzlZrMBelk7NgQ",
    "CAACAgIAAxkBAAIOPWhIEodD6Gq_1RP9v600dZxghitSAAJgFAAC6NbiEigChUI0G1BBNgQ",
    "CAACAgIAAxkBAAIOP2hIEoiHozBbzE4iZEWCyPOzUxeZAAJhFAAC6NbiElsg2GswNxoqNgQ",
    "CAACAgIAAxkBAAIOQWhIEorInsqjGqx6ldFVI7kgB1KFAAJuFAAC6NbiEoGcBrHa7Fm7NgQ",
    "CAACAgIAAxkBAAIOQ2hIEpDoy4PcP_5qdaTKD2o1k2juAAIbAgACPQ3oBMGhiIJxzUPrNgQ",
    "CAACAgIAAxkBAAIORWhIEpMurTOiCCDTgf_fGdsWxerBAAI_LAACES75SMNiI1UJ_aZiNgQ",
    "CAACAgIAAxkBAAIOR2hIEpSxr8D-2BrTJL0kGLWd8i_NAAKqJQACy_D4SFYYRtnTMIGONgQ",
    "CAACAgIAAxkBAAIOS2hIEpgQFvsAAcuwSzbIUAe3cALdwwACNikAAnlv-Ugfezdnr9zRvjYE",
    "CAACAgIAAxkBAAIOT2hIEpxi_Z8Va_cuh5n3FxFUWnwtAAIZRgACZEdxSSmjwMkLow_CNgQ",
]  # aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
help = """
=-=-= Помощь по боту =-=-=
Я буду периворачивать твои слова если ты включишь режим разворота слов(/roate)
в будуйщем будет больше способов изломать слова...
В чатах я буду осмысленно отвечать на сообщения-ответы на мои сообщения или если в сообщении есть обращение ко мне (амогус,авунгус и тд)
Твои (и не твои если я в чате) голосовые сообщения я буду расшифровывать если ты включишь режим расшифровки гс(/voice2text)
На стикеры я буду отвечать своим стикером (только в лс)
=-=-= Команды =-=-=
/start - перезапустить бота
/roate - вкл/выкл разворот слов (лс)
/voice2text - вкл/выкл расшифровка голосовых сообщений
/say [любой текст] - текст в речь
/say2 [любой текст] - текст в речь разными голосами
/coin - подбросить монетку
/rand [число] - случайное число от 1 до [число]
или /rand [число1] [число2] - случайное число от [число1] до [число2]
/bing - прикольная картинка
/weather [город] - погода в [городе]
/summer - до лета 🌞
/autumn - до осени 🍁
/winter - до зимы 🌨
/spring - до весны 🌱
/subscription [город] - подписка на рассылку погоды и прикольной картинки каждый день в 06:00
/music [название песни] - найти музыку
/cat_tips - совет от кота
/auto_game - играть в автомат пока не выпадет 777
/ponos - включить понОС 
/figlet [любой текст] - сделать банер символами
/gen_image [описание] - сгенерировать картинку по описанию
/num_game - игра «Угадай число»
/cat - котики!
/translator [любой текст] - переводчик
/wiki [запрос] - поиск по википедии
/help - хлебушек
/info - информация о боте

Если нашёл баг напиши /bug [описание] и опиши его
"""
info = """
=-=-= Информация о боте =-=-=

версия бота: 1.1

историю версий бота введи команду /versions
автор: киса Нюрка

нашёл баг/ляп? напиши команду /bug

язык программирования: Python
проект использует: aiogram
прооект имеет открытый код 
найти его можно на гитхабе: [ссылка](https://github.com/ZILOGZ80000/AvunGus-TGbot/)

а пока это все :)
"""
info_lib = """=-=-= библиотеки и сервисы =-=-=
asyncio #асинхронность
aiogram #тг бот
gtts #текст в речь (команда /say)
deep_translator # переводчик 
re #регулярные выражения 
os #файлы
random #рандомайзер
pathlib # еще файлы
pydub #голосовые сообщения
speech_recognition #голосовые сообщения
json #файлы


"""
bread_help = ["🍞 Хлеб сделан из муки\n🌾 Мука из зерна\nдальше мне лень писать поетому ты обязан схавать хлеб 🍞 из школьной столовой 👩‍🏫👩‍🍳","Хелп? Помощь? Да я сам заблудился в четырех сообщниях назад 🗺️","🍞 Доклад про хлеб 🍞\n1. Коты хлеб 🍞🍞🍞🍞🍞🍞🍞 не хавают\n1.2 если твой кот ест хлеб скажи /bug","Помощь по боту:\n1. 🍞 съешь хлеб\n2. 🐱 погладь кота\n3. 🎲 отправляй кубики пока не выподет 6\n\nℹ️","вместо того чтобы заниматься фигней ты мог ба станцевать гиппнотенс ","заказать хлеб: /zakazat_hleb","заговор ученых:  /zagovor_uhonyh","абобусы захватили мир","сейчас я буду перепрошивать свой самсунг ж1 мини прайм","помощь по боту: /help",f"чтобы помочь тебе я могу предложить тебе {random.choice(['заказать хлеб: /zakazat_hleb', 'погладить кота', 'установить рут права на твой мобильник'])}","Если ты читаешь это значит что ты очень везучий и реальная помощь по боту находится в команде /start"]
cat_tips = [
        "советЫ от кота програмиста: 1) обновите версию корма\n2) почаще кормите меня\n3) побольше гуляйте со мной 4) поменьше сидите за компом (вы все равно много будете сидеть за компом, но я лягу вам на клавиатуру)",
        "котик намяукал тебе совет: побольше дрыхни на окне",
        "котик рассказал тебе совет: так так так коженный мешок, слишком стал похож на бота. пройди капчу 👉 https://www.google.com/recaptcha/api2/demo",
        "мудрый кот айтишник сказал тебе советик: Не забывай чистить свой кэш — и на компе, и в голове.",
        "группа котяр советуют: Отдыхай так же усердно, как и работаешь — коты знают толк в балансе!",
        f"{'мыр' * random.randint(1, 10)}  мяу мывк мур лол миу кек муррррррр чебурек",
        "покорми меня и я подобрею",
        f"МЯУ МЯУ МРМЯВК{'!' * random.randint(1, 10)} ПОГЛАДЬ МЕНЯ",
        "пс....... побольше уделяй время на котиков и они не укусят вас за попу.................",
    ]
pizdatiy_zagovor = [
                "пока я делал эту команду я паралельно ломал фемили линк с помощью адб пытался заблокировать сервисы гугл плей потомучто он ест много памяти но адб просил рут права и я случайно их устоновил ",
                "нюра не ест хлеб",
                "а реплит гавно потому что он ограничивает время разработки",
                "сейчас у меня открыто 16 вкладок в яндекс браузере и кидайте в меня помидорами потому что я использую яндекс браузер",
                "почему в школьной столовой недают таскать хлеб?????????????????????????????????????????????????????????????? в больнице тоже самое",
                "ученая нюра говорит: мрррррррррррррррррррррррррррррррррррррррррррр...... мрррррррррррррррррррррр.... ",
                "сегодня я закинул в аквариум еще 2 рыбки: розовая данюшка и сине-крсный неончик",
                "почему фемили линк такая хрень ",
                "да боже я задалбался уже",
                "подсказки к коду из реплита не подсказывайте одинакывые варианты",
                "лол",
                "сейчас я буду перепрошивать свой самсунг ж1 мини прайм",
                "кхкхкхккхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкхкх",
                "мож хлеб закажешь?",
                "я телефон купил на авито Samsung Galaxy Y GT-S5360",
                "абобусы правят миром",
                "ыпвуапрврскквмсаикпеекрв",]
langs = {"английский": "en","русский": "ru","белорусский": "be","украинский": "uk","немецкий": "de","китайский": "zh-TW","японский": "ja"}

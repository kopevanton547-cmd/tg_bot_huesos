import telebot
from telebot import types
bot= telebot.TeleBot('8438217728:AAFkIRwhx2rIYr0--avIoJAUsG13lkQtCIU')


@bot.message_handler(commands=['start'])
def main(message):

    markup=types.ReplyKeyboardMarkup( resize_keyboard=True)
    btn1=types.KeyboardButton('Об авторе')
    btn2 = types.KeyboardButton('Что умеет этот бот?')
    markup.row(btn1,btn2 )
    btn3=types.KeyboardButton('Подобрать сборку')
    btn4 = types.KeyboardButton('Готовые сборки')
    markup.row(btn3,btn4)
    bot.send_message(message.chat.id,  f'<b>Привет, {message.from_user.first_name}</b>. <em>Добро пожаловать в бот-конфигуратор ПК! Я здесь, чтобы сделать процесс сборки компьютера простым, понятным и увлекательным</em>.',parse_mode='html',reply_markup=markup,)

@bot.message_handler(func=lambda message: message.text == 'Об авторе')
def my_tg(message):
    markup = types.InlineKeyboardMarkup()
    zet = types.InlineKeyboardButton('Поддержать автора💵',callback_data='money_please')
    markup.add(zet)
    markup.add(types.InlineKeyboardButton('Перейти➡️', url='https://t.me/+jk2qylOHk-szNjgy'))

    bot.send_message(message.chat.id,'Автор (создатель) бота: @gopagreb \n Подписывайтесь на Telegram-канал:', reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Что умеет этот бот?')
def bots_skills(message):
    bot.send_message(message.chat.id,'<b><u>Основные функции:</u></b> \n  <b>Подбирать сборки</b> - <em>Создаю оптимальные конфигурации под ваш бюджет и задачи</em> \n <b>Готовые сборки</b> -<em>Показываю проверенные варианты для разных целей</em>',parse_mode='html')

@bot.message_handler(func=lambda message: message.text == 'Готовые сборки')
def get_ready_pk(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn5=types.KeyboardButton('85000-100000 рублей💰')
    btn6 = types.KeyboardButton('100000-125000 рублей💰')
    btn7=types.KeyboardButton('125000-150000 рублей💰')
    btn8=types.KeyboardButton('150000-200000 рублей💰')
    markup.row(btn5, btn7)
    markup.row(btn6, btn8)
    btn9=types.KeyboardButton('Назад')
    markup.row(btn9)
    bot.send_message(message.chat.id,'В каком бюджете нужен компьютер?',reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_handler(message):
    main(message)
@bot.message_handler(func=lambda message: message.text == '85000-100000 рублей💰')
def price_85000_100000(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn9=types.KeyboardButton('Игры🎮')
    btn11 = types.KeyboardButton('Работа🕗')
    markup.row(btn9,btn11)
    btn12 = types.KeyboardButton('Назад')
    markup.row(btn12)
    bot.send_message(message.chat.id, 'Неплохо, для каких целей тебе нужен ПК?', reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Игры🎮')
def comp_plays(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Перейти на сайт магазина', url='https://delta-game.ru/kompyutery/titan/'))
    bot.send_message(message.chat.id, '<b>Хорошо, тогда вот тебе парочка неплохих вариантов до 100000 рублей💰:</b> \n<b>1)</b>🔥Игровой компьютер с видеокартой Radeon™ RX 7600 8 ГБ,\n •4-ядерным процессором Intel Core i3-14100F \n •32 ГБ оперативной памяти.\n •Играйте на максимальных настройках в Full HD разрешении-\n<em>💵Цена: 96.000 рублей</em>\n \n<b>2)</b>🔥Игровой компьютер на базе новейшей видеокарты NVIDIA GeForce® RTX 5060,\n•созданный для тех, кто хочет максимум от своих игр.\n<em>💵Цена: 85.000 рублей</em>',parse_mode='html',reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Работа🕗')
def comp_work(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1', url='https://www.dns-shop.ru/product/81dc562d6501d582/pk-dexp-atlas-h468/'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://www.dns-shop.ru/product/ec7cc33c5700d582/pk-dexp-atlas-h550/'))
    bot.send_message(message.chat.id, '<b>Отлично, тогда вот тебе парочка рабочих вариантов до 100000 рублей💰:</b>\n<b>1)</b> ПК DEXP Atlas H468\n• Процессор: Intel Core i3-12100, 4 x 3.3 ГГц - 4.3 ГГц\n• ОЗУ:16 ГБ, DDR4\n• SSD: 512 GB M.2 PCIe\n• Мощность блока питания: 350 Вт\n<em>💵Цена: 47.500 рублей</em>\n\n<b>2)</b> ПК DEXP Atlas H550\n• Процессор: Intel Core i7-12700, 8 x 2.1 ГГц - 4.9 ГГц\n• ОЗУ: 16 ГБ, DDR4\n• SSD: 500 GB M.2 PCIe\n• Чипсет: Intel B760\n•Мощность блока питания: 500 Вт\n<em>💵Цена: 63.999 рублей</em>', parse_mode='html',reply_markup=markup)
@bot.callback_query_handler(func=lambda call : call.data=='money_please')
def give_money(call):
    if call.data=='money_please':
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton('Перейти на сайт ', url='https://playerok.com/profile/Star5/products'))
        bot.send_message(call.message.chat.id, 'Поддержать проект можно покупкой моего товара на Playerok',reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.message_handler(func=lambda message: message.text == '100000-125000 рублей💰')
def price_100000_125000(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn15=types.KeyboardButton('Игры👾')
    btn16 = types.KeyboardButton('Работа💼')
    markup.row(btn15,btn16)
    btn12 = types.KeyboardButton('Назад')
    markup.row(btn12)
    bot.send_message(message.chat.id, 'Недурно, для каких целей тебе нужен ПК?', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == 'Игры👾')
def comp_player1(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1', url='https://www.dns-shop.ru/product/954eb7c1fe50d9cb/pk-ardor-gaming-rage-h386/'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://www.dns-shop.ru/product/fdb7efa78f8ed9cb/pk-ardor-gaming-rage-h426/'))
    bot.send_message(message.chat.id,'<b>Лови парочку вариантов до 125000 рублей💰:</b>\n<b>1)</b> ПК ARDOR GAMING RAGE H386 \n • Процессор: Intel Core i5-13400F, 6 x 2.5 ГГц - 4.6 ГГц \n • ОЗУ: 16 ГБ, DDR5\n • SSD: 1 TB M.2 PCIe \n • Видеокарта: GeForce RTX 4060 8 ГБ \n • Чипсет: Intel B760 \n • Мощность блока питания: 650 Вт \n <em>💵Цена: 101.499 рублей</em>\n\n<b>2)</b> ПК ARDOR GAMING RAGE H426 \n • Процессор: Процессор: AMD Ryzen 5 7500F, 6 x 3.7 ГГц - 5 ГГц, 6 x 2.5 ГГц - 4.6 ГГц \n • ОЗУ: 32 ГБ, DDR5\n • SSD: 1 TB M.2 PCIe \n • Видеокарта: GeForce RTX 5060 8 ГБ \n • Чипсет: AMD B650 \n • Мощность блока питания: 650 Вт \n <em>💵Цена: 122.499 рублей</em> ',parse_mode='html',reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == 'Работа💼')
def comp_work1(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1',url='https://www.citilink.ru/product/pk-dell-optiplex-7020-plus-mt-i7-14700-32gb-ssd512gb-uhdg-770-w11pro-m-2141330/'))
    markup.add(types.InlineKeyboardButton('Сборка 2',url='https://pc-arena.ru/catalog/ofisnyy-pk-arena-30881-amd-ryzen-7-9800x3d-32-gb-ddr5-radeon-graphics-m2-1-tb-ssd-windows-11-pro-tri.html'))
    bot.send_message(message.chat.id, '<b>Забирай парочку рабочих решений до 125000 рублей💰:</b>\n<b>1)</b> Компьютер Dell Optiplex 7020 PLUS Tower\n • Процессор: Intel Core i7 14700\n • ОЗУ: DDR5 32ГБ\n • SSD: 512 Гб M.2 2230\n • Видеокарта: Intel UHD Graphics 770\n • ОС: Windows 11 Pro\n <em>💵Цена: 109.920 рублей</em>\n\n<b>2)</b>ПК ARENA 30881\n • Процессор: AMD Ryzen 7 9800X3D\n • ОЗУ: 32 ГБ DDR5 \n • SSD: M2 1 ТБ\n • Видеокарта: Radeon Graphics\n • ОС: Windows 11 Pro\n <em>💵Цена: 114.680 рублей</em>',parse_mode='html',reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == '125000-150000 рублей💰')
def price_125000_150000(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn18=types.KeyboardButton('Игры🎲')
    btn19 = types.KeyboardButton('Работа👤')
    markup.row(btn18,btn19)
    btn12 = types.KeyboardButton('Назад')
    markup.row(btn12)
    bot.send_message(message.chat.id, 'Превосходно, для каких целей тебе нужен ПК?', reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Игры🎲')
def comp_plays2(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1',url='https://www.dns-shop.ru/product/20e7d393aaf5d582/pk-ardor-gaming-rage-h435/'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://www.dns-shop.ru/product/097db957f04ad582/pk-ardor-gaming-rage-h462/'))
    bot.send_message(message.chat.id,'<b>Специально для тебя топовые сборки до 150000 рублей💰:</b>\n<b>1)</b> ПК ARDOR GAMING RAGE H435\n • Процессор: AMD Ryzen 5 7500F 6 x 2.5 ГГц - 4.7 ГГц\n • ОЗУ: 32 ГБ, DDR5\n • SSD: 1 TB M.2 PCIe\n • Видеокарта: GeForce RTX 5060Ti 8 ГБ\n • Чипсет: AMD B650 \n • Мощность блока питания: 650 Вт\n <em>💵Цена: 131.499 рублей</em>\n\n<b>2)</b> ПК ARDOR GAMING RAGE H462\n • Процессор: AMD Ryzen 5 7500F 6 x 2.5 ГГц - 4.7 ГГц\n • ОЗУ: 16 ГБ, DDR5\n • SSD: 1 TB M.2 PCIe\n • Видеокарта: GeForce RTX 5070 12 ГБ\n • Чипсет: AMD B650 \n • Мощность блока питания: 650 Вт\n <em>💵Цена: 149.999 рублей</em>',parse_mode='html',reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'Работа👤')
def comp_work2(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1',url='https://pc-arena.ru/catalog/ofisnyy-pk-arena-30882-amd-ryzen-9-9950x-64-gb-ddr5-radeon-graphics-m2-1-tb-ssd-windows-11-pro-trial.html'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://pc-arena.ru/catalog/kompyuter-ofisnyy-arena-43328-intel-core-i9-14900-intel-hd-graphics-32-gb-ddr5-m2-2-tb-ssd.html'))
    bot.send_message(message.chat.id,'<b>Подобрал для тебя неплохие варианты до 150000 рублей💰:</b>\n<b>1)</b> ПК ARENA 30882\n • Процессор: AMD Ryzen 9 9950X \n • ОЗУ: 64 ГБ DDR5\n • SSD: 1 TB M.2 PCIe\n • Видеокарта: Radeon Graphics\n <em>💵Цена: 152.490 рублей</em>\n\n<b>2)</b> ПК ARENA 43328\n • Процессор: Intel Core i9-14900\n • ОЗУ: 32 ГБ DDR5\n • SSD: M2 2 ТБ\n • Видеокарта: Intel HD Graphics\n <em>💵Цена: 144.100 рублей</em>',parse_mode='html',reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == '150000-200000 рублей💰')
def price_150000_200000(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn18=types.KeyboardButton('Игры🎴')
    btn19 = types.KeyboardButton('Работа💻')
    markup.row(btn18,btn19)
    btn12 = types.KeyboardButton('Назад')
    markup.row(btn12)
    bot.send_message(message.chat.id, 'Прекрасно, для каких целей тебе нужен ПК?', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == 'Игры🎴')
def comp_plays3(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1',url='https://www.dns-shop.ru/product/c273f9eaee6cd9cb/pk-ardor-gaming-rage-h377/'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://www.dns-shop.ru/product/b783f8aea349d9cb/pk-ardor-gaming-rage-h434/'))
    bot.send_message(message.chat.id, '<b>Собрал для тебя лучшие варианты до 200000 рублей💰:</b>\n<b>1)</b> ПК ARDOR GAMING RAGE H377\n • Процессор: Intel Core i5-14600KF, 6 x 3.5 ГГц - 5.3 ГГц\n • Видеокарта: GeForce RTX 4070 SUPER 12 ГБ\n • ОЗУ: 32 ГБ DDR5\n • SSD: 1 TB M.2 PCIe, 500 GB M.2 PCIe\n • Чипсет: Intel Z790\n • Мощность блока питания: 850 Вт\n <em>💵Цена: 193.999 рублей</em>\n\n<b>2)</b> ПК ARDOR GAMING RAGE H434\n • Процессор: AMD Ryzen 5 7500F, 6 x 3.7 ГГц - 5 ГГц\n • Видеокарта: GeForce RTX 5070 12 ГБ\n • ОЗУ: 32 ГБ DDR5\n • SSD: 2 TB M.2 PCIe\n • Чипсет: AMD B650\n • Мощность блока питания: 650 Вт\n <em>💵Цена: 167.999 рублей</em>',parse_mode='html',reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == 'Работа💻')
def comp_plays3(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn13 = types.KeyboardButton('Назад')
    markup.row(btn13)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сборка 1', url='https://pc-arena.ru/catalog/kompyuter-ofisnyy-arena-43330-intel-core-i9-14900-intel-hd-graphics-64-gb-ddr5-m2-2-tb-ssd.html'))
    markup.add(types.InlineKeyboardButton('Сборка 2', url='https://pc-arena.ru/catalog/kompyuter-ofisnyy-arena-43317-intel-core-ultra-9-285-intel-hd-graphics-64-gb-ddr5-m2-1-tb-ssd.html'))
    bot.send_message(message.chat.id, '<b>Отобрал для тебя превосходные варианты до 200000 рублей💰:</b>\n<b>1)</b> ПК ARENA 43330\n • Процессор: Intel Core i9-14900\n • Видеокарта: Intel HD Graphics\n • ОЗУ: 64 ГБ DDR5\n • SSD: M2 2 ТБ\n <em>💵Цена: 184.300 рублей</em>\n\n<b>2)</b> ПК ARENA 43317\n • Процессор: Intel Core Ultra 9\n • Видеокарта: Intel HD Graphics\n • ОЗУ: 64 ГБ DDR5\n • SSD: M2 1 ТБ\n <em>💵Цена: 179.130 рублей</em> ',parse_mode='html',reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == 'Подобрать сборку')
def select_an_assembly(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn29 = types.KeyboardButton('до 100000 рублей💸')
    btn30= types.KeyboardButton('до 200000 рублей💸')
    markup.row(btn29, btn30)
    btn9 = types.KeyboardButton('Назад')
    markup.row(btn9)
    bot.send_message(message.chat.id, 'В каком бюджете предпочел(ла) бы собрать компьютер?', reply_markup=markup)
@bot.message_handler(func=lambda message: message.text == 'до 100000 рублей💸')
def comp_player4(message):
    markup = types.InlineKeyboardMarkup()
    zet2 = types.InlineKeyboardButton('AMD🔴', callback_data='pc_amd')
    zet3 = types.InlineKeyboardButton('Intel🔵', callback_data='pc_intel')
    zet4=  types.InlineKeyboardButton('Расскажи про оба варианта',callback_data='history_amd_or_intel')
    markup.add(zet2,zet3)
    markup.add(zet4)
    bot.send_message(message.chat.id, 'На базе какого процессора нужен компьютер?',reply_markup=markup)
@bot.callback_query_handler(func=lambda call :call.data=='history_amd_or_intel')
def history_amd_or_intel(call):
    if call.data=='history_amd_or_intel':

        bot.send_message(call.message.chat.id,'<b>Какой процессор выбрать для ПК: AMD или Intel?</b>\n\n • <b>Для игр</b> лучше подойдут процессоры Intel (например, Core i5 или i7 с индексами K/KF) — они часто дают чуть больше кадров в секунду в чисто игровых сборках.\n\n • <b>Для работы</b> (видеомонтаж, 3D-моделирование, стриминг, многозадачность) предпочтительнее <b>AMD Ryzen</b> (особенно модели с большим числом ядер или 3D V-Cache) — они эффективнее справляются с тяжёлыми задачами и обычно греются меньше.\n\n • <b>Для универсального использования</b> (офис, интернет, лёгкие игры) подойдут любые современные модели начального и среднего уровня — тут важнее не марка, а соотношение цены и возможностей.\n\n • <b>Перспективность</b>: платформа AMD (сокет AM5) будет актуальна дольше — можно будет заменить процессор через несколько лет без смены материнской платы. У Intel сокеты меняются чаще, поэтому апгрейд ограничен.\n\n <b>Итог:</b>\n\n • Хотите максимум FPS в играх → <b>Intel.</b>\n\n • Нужна рабочая лошадка для серьёзных задач или сборка на вырост → <b>AMD</b>.',parse_mode='html')

    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call :call.data=='pc_intel')
def pc_intel(call):
    if call.data=='pc_intel':
        markup = types.InlineKeyboardMarkup()
        zet5=types.InlineKeyboardButton('Intel Core i5-14400F✅',url='https://www.dns-shop.ru/product/7ab0ea13a2e9ed20/processor-intel-core-i5-14400f-oem/')
        zet6=types.InlineKeyboardButton('Intel Core i5-12400F✅',url='https://www.dns-shop.ru/product/0a2114a7fcc9ed20/processor-intel-core-i5-12400f-oem/')
        zet7=types.InlineKeyboardButton('Intel Core i5-13400F✅',url='https://www.dns-shop.ru/product/5cef712fafefed20/processor-intel-core-i5-13400f-oem/')
        zet8 = types.InlineKeyboardButton('Далее➡️',callback_data='further')
        markup.add(zet5)
        markup.add(zet6)
        markup.add(zet7)
        markup.add(zet8)
        bot.send_message(call.message.chat.id,'<b>Неплохой выбор, подобрал для тебя лучшие варианты исходя из твоего бюджета💸</b>\n\n(<em>Информация, собираемая ботом актуальна на период 2025-2026 года</em>)',parse_mode='html',reply_markup=markup)
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='further')
def further(call):
    if call.data=='further':
        markup = types.InlineKeyboardMarkup()
        zet9=types.InlineKeyboardButton('Nvidia GeForce',callback_data='carta_nvidia')
        zet10 = types.InlineKeyboardButton('AMD Radeon',callback_data='carta_amd')
        zet11 = types.InlineKeyboardButton('Расскажи про оба варианта', callback_data='history_nvidida_or_amd')
        markup.add(zet9,zet10)
        markup.add(zet11)
        bot.send_message(call.message.chat.id, 'Какую видеокарту вы планируете установить?',reply_markup=markup)
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='history_nvidida_or_amd')
def history_amd_or_intel(call):
    if call.data=='history_nvidida_or_amd':


        bot.send_message(call.message.chat.id,'<b>🟢 Плюсы NVIDIA:</b>\n\n • <b>Абсолютное лидерство в технологиях:</b> Лучшая трассировка лучей (Ray Tracing) и эксклюзивный DLSS 4 (масштабирование с генерацией кадров), который дает значительный прирост FPS с минимальной потерей качества.\n\n • <b>Энергоэффективность:</b> Как правило, карты NVIDIA показывают лучшее соотношение производительности на ватт.\n\n • <b>Премиум-сегмент:</b> Топовые модели (RTX 5090) не имеют конкурентов по сырой мощности для 4K/8K.\n\n <b>🔴 Плюсы AMD:</b>\n\n • <b>Лучшее соотношение цены и производительности:</b> Вы получаете больше FPS за каждый потраченный рубль/доллар. Конкуренты NVIDIA стоят заметно дешевле при схожей "чистой" скорости в играх.\n\n • <b>Отличный апгрейд для "народных" сегментов:</b> Карты вроде RX 9070 XT идеально подходят для 1440p-гейминга, выдавая топ-результаты без удара по бюджету.\n\n • <b>Больше видеопамяти (VRAM):</b> AMD щедрее на объем памяти. 16 ГБ против 12 ГБ у конкурента — это запас на будущее для тяжелых текстур и высоких разрешений.\n\n <b>🏆 ИТОГ: Что выбрать?</b>\n\n • <b>Выбирайте NVIDIA, если:</b>\n\n 1) У вас очень большой бюджет и вы хотите лучшее из лучшего для 4K-гейминга (RTX 5090)\n 2) Для вас критически важна максимальная трассировка лучей и качество картинки с DLSS.\n 3) Вы занимаетесь стримингом, монтажом видео или работаете с ИИ/3D-моделированием.\n\n <b>Выбирайте AMD, если:</b>\n\n 1) Вы ищете оптимальную покупку для игр (особенно в разрешении 1440p) и хотите получить максимум отдачи за свои деньги.\n 2) Вам важнее большой объем видеопамяти, чтобы компьютер не устарел через 3-4 года.\n 3) Вы не гонитесь за маркетинговыми "фишками" и предпочитаете чистую производительность за разумную цену (как в случае с RX 9070 XT).',parse_mode='html')
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='carta_nvidia')
def carta_nvidia(call):
    if call.data == 'carta_nvidia':
        markup = types.InlineKeyboardMarkup()
        zet12=types.InlineKeyboardButton(' GeForce RTX 4060🟢',url='https://www.dns-shop.ru/product/c455f512e73aed20/videokarta-palit-geforce-rtx-4060-infinity-2-ne64060019p1-1070l/')
        zet13 = types.InlineKeyboardButton(' GeForce RTX 5060🟢 ',url='https://www.dns-shop.ru/product/701949711f27d9cb/videokarta-palit-geforce-rtx-5060-dual-ne75060019p1-gb2063d/')
        zet14 = types.InlineKeyboardButton('Далее➡️',callback_data='further2')
        markup.add(zet12)
        markup.add(zet13)
        markup.add(zet14)
        bot.send_message(call.message.chat.id, 'Отилчно, отобрал для тебя пару вариантов в рамках твоего бюджета💰',reply_markup=markup)

    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='pc_amd')
def pc_amd(call):
    if call.data=='pc_amd':
        markup = types.InlineKeyboardMarkup()
        zet15 = types.InlineKeyboardButton('AMD Ryzen 5 8400F (AM5)🟥',url='https://www.dns-shop.ru/product/7c16c17ff883d582/processor-amd-ryzen-5-8400f-oem/')
        zet16 = types.InlineKeyboardButton('AMD Ryzen 5 7500F (AM5)🟥',url='https://www.dns-shop.ru/product/d4bde9994d11ed20/processor-amd-ryzen-5-7500f-oem/')
        zet17 = types.InlineKeyboardButton(' AMD Ryzen 7 5700X (AM4)🟥',url='https://www.dns-shop.ru/product/96054164afeaed20/processor-amd-ryzen-7-5700x-oem/')
        zet8 = types.InlineKeyboardButton('Далее➡️', callback_data='further')
        markup.add(zet15)
        markup.add(zet16)
        markup.add(zet17)
        markup.add(zet8)
        bot.send_message(call.message.chat.id, 'Готово! Вот несколько достойных вариантов, полностью соответствующих вашему финансовому плану💸',reply_markup=markup)
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='carta_amd')
def carta_amd(call):
    if call.data == 'carta_amd':
        markup = types.InlineKeyboardMarkup()
        zet18=types.InlineKeyboardButton('AMD Radeon RX 9060 XT🔴',url='https://www.dns-shop.ru/product/8c40b95f8a11d9cb/videokarta-asrock-amd-radeon-rx-9060-xt-challenger-oc-rx9060xt-cl-8go/')
        zet19 = types.InlineKeyboardButton('AMD Radeon RX 7600🔴', url='https://www.dns-shop.ru/product/089b26bf1369d582/videokarta-asus-amd-radeon-rx-7600-dual-evo-oc-edition-dual-rx7600-o8g-evo/')
        zet14 = types.InlineKeyboardButton('Далее➡️',callback_data='further2')
        markup.add(zet18)
        markup.add(zet19)
        markup.add(zet14)
        bot.send_message(call.message.chat.id, 'Составил список подходящих вариантов, соответствующих тво бюджету💰',reply_markup=markup)
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='further2')
def further2(call):
    if call.data=='further2':
        markup = types.InlineKeyboardMarkup()
        zet21 =types.InlineKeyboardButton('GIGABYTE B760 DDR4 (intel🔵)',url='https://www.dns-shop.ru/product/b53ec787e255ed20/materinskaa-plata-msi-b760-gaming-plus-wifi/')
        zet22 = types.InlineKeyboardButton('MSI B550 AM4 сокет DDR4 (AMD🔴)', url='https://www.dns-shop.ru/product/232aa9f9b9a11b80/materinskaa-plata-msi-mpg-b550-gaming-plus/')
        zet23 = types.InlineKeyboardButton('MSI B650 AM5 сокет DDR5 (AMD🔴)', url='https://www.dns-shop.ru/product/7d98e5645604ed20/materinskaa-plata-msi-pro-b650-s-wifi/')
        zet24 = types.InlineKeyboardButton('Далее➡️', callback_data='further3')
        markup.add(zet21)
        markup.add(zet22)
        markup.add(zet23)
        markup.add(zet24)
        bot.send_message(call.message.chat.id,'<b>Пора  определиться с выбором материнской платой</b> \n\n Отобрал для тебя несколько конкретных моделей на выбор',parse_mode='html',reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call :call.data=='further3')
def further3(call):
    if call.data == 'further3':
        markup = types.InlineKeyboardMarkup()
        zet26=types.InlineKeyboardButton(' G.Skill Aegis DDR4 32 ГБ✅(LGA1700, AM4)',url='https://www.dns-shop.ru/product/90af6f65c774ed20/operativnaa-pamat-gskill-aegis-f4-3200c16d-32gis-32-gb/')
        zet27 = types.InlineKeyboardButton('Patriot Signature DDR5 16 ГБ✅(LGA1700, AM5)', url='https://www.dns-shop.ru/product/c36e0593ed39ed20/operativnaa-pamat-patriot-signature-line-psd516g480081-16-gb/')
        zet28 = types.InlineKeyboardButton('Далее➡️', callback_data='further4')
        markup.add(zet26)
        markup.add(zet27)
        markup.add(zet28)
        bot.send_message(call.message.chat.id,'<b>Отлично!</b>\n Давай подберем нужный объем оперативной памяти подходящий под сокет  ',parse_mode='html',reply_markup=markup)
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='further4')
def further4(call):
    if call.data == 'further4':
        markup = types.InlineKeyboardMarkup()
        zet29=types.InlineKeyboardButton('Cougar GEX850 850 Вт', url='https://www.dns-shop.ru/product/2cc61ff0d0bc3332/blok-pitania-cougar-gex850-31ge085001p01-cernyj/')
        zet30 = types.InlineKeyboardButton('Cougar Atlas 750 Вт', url='https://www.dns-shop.ru/product/13ff67e71dd4ed20/blok-pitania-cougar-atlas-750-cgr-ba-750-cernyj/')
        zet31= types.InlineKeyboardButton('Далее➡️', callback_data='further5')
        markup.add(zet29)
        markup.add(zet30)
        markup.add(zet31)
        bot.send_message(call.message.chat.id, '<b>ПК почти собран.</b>\n Осталось самое важное — позаботиться о питании.\n Выберем блок, который будет граммотно питать все это дело',reply_markup=markup,parse_mode='html')
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='further5')
def further5(call):
    if call.data == 'further5':
        markup = types.InlineKeyboardMarkup()
        zet33 = types.InlineKeyboardButton('✅1000 ГБ M.2 NVMe накопитель ADATA XPG', url='https://www.dns-shop.ru/product/c154b28dd058ed20/1000-gb-m2-nvme-nakopitel-adata-xpg-gammix-s60-agammixs60-1t-cs/')
        zet34 = types.InlineKeyboardButton('✅1000 ГБ M.2 NVMe накопитель MSI SPATIUM', url='https://www.dns-shop.ru/product/0d6e10090945d9cb/1000-gb-m2-nvme-nakopitel-msi-spatium-m470-pro-s78-440l0j0-p83/')
        zet35 = types.InlineKeyboardButton('Далее➡️', callback_data='further6')
        markup.add(zet33)
        markup.add(zet34)
        markup.add(zet35)
        bot.send_message(call.message.chat.id, '<b>Осталось совсем немного</b>\n Теперь нам нужен SSD , на который будем сохранять все данные.',reply_markup=markup,parse_mode='html')
    bot.answer_callback_query(call.id)
@bot.callback_query_handler(func=lambda call :call.data=='further6')
def further6(call):
    if call.data == 'further6':
        markup = types.InlineKeyboardMarkup()
        zet36 = types.InlineKeyboardButton('⚡ID-COOLING SE-224-XTS ARGB ',url='https://www.dns-shop.ru/product/5e2127f83401ed20/kuler-dla-processora-id-cooling-se-224-xts-argb-cernyj/')
        zet37 = types.InlineKeyboardButton('⚡DEEPCOOL AG400 BK ARGB V2',url='https://www.dns-shop.ru/product/0da5fb96d9f6d9cb/kuler-dla-processora-deepcool-ag400-bk-argb-v2-r-ag400-bkammn-gjd-cernyj/')
        zet38 = types.InlineKeyboardButton('Далее➡️', callback_data='further7')
        markup.add(zet36)
        markup.add(zet37)
        markup.add(zet38)

        bot.send_message(call.message.chat.id, '<b>Установим кулер,</b> для охлаждения процессора',reply_markup=markup, parse_mode='html')
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call :call.data=='further7')
def further7(call):
    if call.data == 'further7':
        markup = types.InlineKeyboardMarkup()
        zet39 = types.InlineKeyboardButton(' 🏝️ZALMAN N4 Rev.1 черный',url='https://www.dns-shop.ru/product/f1707d8a00b9ed20/korpus-zalman-n4-rev1-cernyj/')
        zet40 = types.InlineKeyboardButton('🏝️ARDOR GAMING Rare M6 черный', url='https://www.dns-shop.ru/product/4cc7bf0f7716ed20/korpus-ardor-gaming-rare-m6-cernyj/')
        markup.add(zet39)
        markup.add(zet40)
        bot.send_message(call.message.chat.id,'<b>Финишная прямая,</b> осталось подобрать корпус, в который соберём всю систему и наконец ПК собран.',parse_mode='html',reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.message_handler(func=lambda message: message.text == 'до 200000 рублей💸')
def comp_player4_200k(message):
    markup = types.InlineKeyboardMarkup()
    zet2_200 = types.InlineKeyboardButton('AMD🔴', callback_data='pc_amd_200k')
    zet3_200 = types.InlineKeyboardButton('Intel🔵', callback_data='pc_intel_200k')
    zet4_200 = types.InlineKeyboardButton('Расскажи про оба варианта', callback_data='history_amd_or_intel_200k')
    markup.add(zet2_200, zet3_200)
    markup.add(zet4_200)
    bot.send_message(message.chat.id, 'На базе какого процессора собираем компьютер ?', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == 'history_amd_or_intel_200k')
def history_amd_or_intel_200k(call):
    if call.data == 'history_amd_or_intel_200k':
        bot.send_message(
            call.message.chat.id,
            '<b>AMD или Intel для ПК до 200к?</b>\n\n'
            '🎮 <b>Для игр</b> в этом бюджете можно брать Intel Core i5-14600K/KF или i7-13700K/KF — они обеспечат высокий FPS даже в требовательных проектах.\n\n'
            '💼 <b>Для работы</b> (рендеринг, стриминг, 3D) лучше смотреть на AMD Ryzen 7 7800X3D или 7900X — много ядер и отличная многозадачность.\n\n'
            '🔮 <b>Перспективность</b>: на AM5 (AMD) вы сможете позже обновить процессор без смены материнской платы. У Intel сокет LGA1700 уже завершает свой цикл.\n\n'
            '<b>Коротко:</b>\n'
            '✅ Максимум FPS в играх сейчас → <b>Intel (14‑е поколение)</b>\n'
            '✅ Универсальность и апгрейд → <b>AMD AM5</b>',
            parse_mode='html'
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'pc_intel_200k')
def pc_intel_200k(call):
    if call.data == 'pc_intel_200k':
        markup = types.InlineKeyboardMarkup()
        zet5_200 = types.InlineKeyboardButton('Intel Core i5-14600KF✅', url='https://www.dns-shop.ru/product/163592727233ed20/processor-intel-core-i5-14600kf-oem/')
        zet6_200 = types.InlineKeyboardButton('Intel Core i7-13700KF✅', url='https://www.dns-shop.ru/product/885e95283f99ed20/processor-intel-core-i7-13700kf-oem/')
        zet7_200 = types.InlineKeyboardButton('Intel Core i5-13600KF✅', url='https://www.dns-shop.ru/product/9d0e9a293f90ed20/processor-intel-core-i5-13600kf-oem/')
        zet8_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further_200k')
        markup.add(zet5_200)
        markup.add(zet6_200)
        markup.add(zet7_200)
        markup.add(zet8_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Отличные процессоры Intel под твой бюджет</b>\n\n'
            '(<em>актуально на 2025–2026 г.</em>)',
            parse_mode='html',
            reply_markup=markup
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'pc_amd_200k')
def pc_amd_200k(call):
    if call.data == 'pc_amd_200k':
        markup = types.InlineKeyboardMarkup()
        zet15_200 = types.InlineKeyboardButton('AMD Ryzen 7 7800X3D (AM5)🟥', url='https://www.dns-shop.ru/product/3ecad0b7a46fed20/processor-amd-ryzen-7-7800x3d-oem/')
        zet16_200 = types.InlineKeyboardButton('AMD Ryzen 9 7900X (AM5)🟥', url='https://www.dns-shop.ru/product/7a2387593941ed20/processor-amd-ryzen-9-7900x-oem/')
        zet17_200 = types.InlineKeyboardButton('AMD Ryzen 7 7700X (AM5)🟥', url='https://www.dns-shop.ru/product/75bdc52138b2ed20/processor-amd-ryzen-7-7700x-oem/')
        zet8_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further_200k')
        markup.add(zet15_200)
        markup.add(zet16_200)
        markup.add(zet17_200)
        markup.add(zet8_200)
        bot.send_message(
            call.message.chat.id,
            'Вот процессоры AMD, которые легко вписываются в бюджет до 200к 💸',
            reply_markup=markup
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further_200k')
def further_200k(call):
    if call.data == 'further_200k':
        markup = types.InlineKeyboardMarkup()
        zet9_200 = types.InlineKeyboardButton('Nvidia GeForce', callback_data='carta_nvidia_200k')
        zet10_200 = types.InlineKeyboardButton('AMD Radeon', callback_data='carta_amd_200k')
        zet11_200 = types.InlineKeyboardButton('Расскажи про оба варианта', callback_data='history_nvidia_or_amd_200k')
        markup.add(zet9_200, zet10_200)
        markup.add(zet11_200)
        bot.send_message(call.message.chat.id, 'Теперь выбери видеокарту', reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'history_nvidia_or_amd_200k')
def history_nvidia_or_amd_200k(call):
    if call.data == 'history_nvidia_or_amd_200k':
        bot.send_message(
            call.message.chat.id,
            '<b>🟢 NVIDIA для бюджета до 200к:</b>\n\n'
            '• RTX 4070 SUPER / RTX 4070 Ti — отличный выбор для 1440p, хорошая трассировка лучей, DLSS 3.\n'
            '• RTX 4080 (если найдёте по акции) — уже 4K.\n\n'
            '<b>🔴 AMD Radeon:</b>\n\n'
            '• RX 7800 XT / RX 7900 GRE — больше памяти за те же деньги, чистая производительность без переплат.\n'
            '• RX 7900 XT — конкурент RTX 4070 Ti, но с 20 ГБ VRAM.\n\n'
            '<b>Итог:</b>\n'
            'NVIDIA → если важны RTX, DLSS, стриминг, ИИ.\n'
            'AMD → если приоритет — сырая мощность и объём памяти.',
            parse_mode='html'
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'carta_nvidia_200k')
def carta_nvidia_200k(call):
    if call.data == 'carta_nvidia_200k':
        markup = types.InlineKeyboardMarkup()
        zet12_200 = types.InlineKeyboardButton('GeForce RTX 4070 SUPER 12GB🟢', url='https://www.dns-shop.ru/product/07e96c1fcf16ed20/videokarta-gigabyte-geforce-rtx-4070-super-windforce-oc-gv-n407swf3oc-12gd/')
        zet13_200 = types.InlineKeyboardButton('GeForce RTX 4070 Ti 12GB🟢', url='https://www.dns-shop.ru/product/615b9cd83dfded20/videokarta-gigabyte-geforce-rtx-4070-ti-gaming-oc-gv-n407tgaming-oc-12gd/')
        zet14_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further2_200k')
        markup.add(zet12_200)
        markup.add(zet13_200)
        markup.add(zet14_200)
        bot.send_message(call.message.chat.id, 'Держи пару отличных видеокарт от NVIDIA 💰', reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'carta_amd_200k')
def carta_amd_200k(call):
    if call.data == 'carta_amd_200k':
        markup = types.InlineKeyboardMarkup()
        zet18_200 = types.InlineKeyboardButton('AMD Radeon RX 7800 XT 16GB🔴', url='https://www.dns-shop.ru/product/390d92eb55f2ed20/videokarta-sapphire-amd-radeon-rx-7800-xt-nitro-11330-01-20g/')
        zet19_200 = types.InlineKeyboardButton('AMD Radeon RX 7900 GRE 16GB🔴', url='https://www.dns-shop.ru/product/29fa1594c0e9ed20/videokarta-asrock-amd-radeon-rx-7900-gre-challenger-oc-rx7900gre-cl-16go/')
        zet14_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further2_200k')
        markup.add(zet18_200)
        markup.add(zet19_200)
        markup.add(zet14_200)
        bot.send_message(call.message.chat.id, 'Лучшие варианты от AMD для твоего бюджета 💰', reply_markup=markup)
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further2_200k')
def further2_200k(call):
    if call.data == 'further2_200k':
        markup = types.InlineKeyboardMarkup()
        zet21_200 = types.InlineKeyboardButton('Материнская плата для Intel (Z790, DDR5)', url='https://www.dns-shop.ru/product/03c8c7125605ed20/materinskaa-plata-msi-z790-gaming-plus-wifi/')
        zet22_200 = types.InlineKeyboardButton('Материнская плата для AMD (B850, AM5, DDR5)', url='https://www.dns-shop.ru/product/ec6a873ec35ed582/materinskaa-plata-msi-b850-gaming-plus-wifi/')
        zet24_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further3_200k')
        markup.add(zet21_200)
        markup.add(zet22_200)
        markup.add(zet24_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Выбираем материнскую плату</b>\n\nПодбери под свой процессор',
            parse_mode='html',
            reply_markup=markup
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further3_200k')
def further3_200k(call):
    if call.data == 'further3_200k':
        markup = types.InlineKeyboardMarkup()
        zet26_200 = types.InlineKeyboardButton('Kingston FURY Beast Black 32 Гб 5600 МГц ', url='https://www.dns-shop.ru/product/17e2942c3953ed20/operativnaa-pamat-kingston-fury-beast-black-kf556c36bbek2-32-32-gb/')
        zet27_200 = types.InlineKeyboardButton('ADATA XPG Lancer Blade 32 Гб 5600 МГц ', url='https://www.dns-shop.ru/product/6235caf94233ed20/operativnaa-pamat-adata-xpg-lancer-blade-ax5u5600c4616g-dtlabwh-32-gb/')
        zet28_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further4_200k')
        markup.add(zet26_200)
        markup.add(zet27_200)
        markup.add(zet28_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Оперативная память</b>\nДля современных сборок лучше DDR5',
            parse_mode='html',
            reply_markup=markup
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further4_200k')
def further4_200k(call):
    if call.data == 'further4_200k':
        markup = types.InlineKeyboardMarkup()
        zet29_200 = types.InlineKeyboardButton('DEEPCOOL GamerStorm 850Вт(Gold)', url='https://www.dns-shop.ru/product/b2e39d8a5d45d9cb/blok-pitania-deepcool-gamerstorm-pq850g-r-pq850g-fd0b-wgeu-v1-cernyj/')
        zet30_200 = types.InlineKeyboardButton('Cougar GEX X2 1000Вт(Gold)', url='https://www.dns-shop.ru/product/3becd83f6bd1ed20/blok-pitania-cougar-gex-x2-1000-1000w-gex-x2-1000-cernyj/')
        zet31_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further5_200k')
        markup.add(zet29_200)
        markup.add(zet30_200)
        markup.add(zet31_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Блок питания</b>\nЗапас мощности никогда не помешает',
            reply_markup=markup,
            parse_mode='html'
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further5_200k')
def further5_200k(call):
    if call.data == 'further5_200k':
        markup = types.InlineKeyboardMarkup()
        zet33_200 = types.InlineKeyboardButton('✅ADATA LEGEND 900 1000 ГБ M.2 NVMe накопитель', url='https://www.dns-shop.ru/product/af1671ec277ced20/1000-gb-m2-nvme-nakopitel-adata-legend-900-sleg-900-1tcs/')
        zet34_200 = types.InlineKeyboardButton('✅ ADATA LEGEND 900 2000 ГБ M.2 NVMe накопитель', url='https://www.dns-shop.ru/product/af1671ec277ced20/1000-gb-m2-nvme-nakopitel-adata-legend-900-sleg-900-1tcs/')
        zet35_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further6_200k')
        markup.add(zet33_200)
        markup.add(zet34_200)
        markup.add(zet35_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Накопитель</b>\nSSD для системы и игр',
            reply_markup=markup,
            parse_mode='html'
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further6_200k')
def further6_200k(call):
    if call.data == 'further6_200k':
        markup = types.InlineKeyboardMarkup()
        zet36_200 = types.InlineKeyboardButton('Кулер DeepCool AK620', url='https://www.dns-shop.ru/product/f65523875885ed20/kuler-dla-processora-deepcool-ak620-lga1700-r-ak620-bknnmt-g-cernyj/')
        zet37_200 = types.InlineKeyboardButton('СЖО ID-COOLING DASHFLOW 240', url='https://www.dns-shop.ru/product/0b6ca609536aed20/sistema-ohlazdenia-id-cooling-dashflow-240-basic-cernaa/')
        zet38_200 = types.InlineKeyboardButton('Далее➡️', callback_data='further7_200k')
        markup.add(zet36_200)
        markup.add(zet37_200)
        markup.add(zet38_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Охлаждение</b>\nДля мощных процессоров лучше брать башню или СЖО',
            reply_markup=markup,
            parse_mode='html'
        )
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == 'further7_200k')
def further7_200k(call):
    if call.data == 'further7_200k':
        markup = types.InlineKeyboardMarkup()
        zet39_200 = types.InlineKeyboardButton('🏝️Cougar FV150 RGB черный ', url='https://www.dns-shop.ru/product/f45d1ae8046bd9cb/korpus-cougar-fv150-rgb-fv150-rgb-black-cernyj/')
        zet40_200 = types.InlineKeyboardButton('🏝️DEEPCOOL CH560 черный ', url='https://www.dns-shop.ru/product/92e705ed050eed20/korpus-deepcool-ch560-r-ch560-bkape4-g-1-cernyj/')
        markup.add(zet39_200)
        markup.add(zet40_200)
        bot.send_message(
            call.message.chat.id,
            '<b>Финал — корпус!</b>\nВыбери тот, в который всё поместится',
            parse_mode='html',
            reply_markup=markup
        )
    bot.answer_callback_query(call.id)

bot.polling(none_stop=True)
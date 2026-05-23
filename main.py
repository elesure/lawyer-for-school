import telebot
from telebot import types

# ================= НАСТРОЙКИ =================
TOKEN = '8804770159:AAGG0ZD3vxtAt-w-MukmOKG4R5KG1OB8nGQ'

ROLES = ['Я — родитель', 'Я — ученик']

PARENT_TOPICS = {
    'Как заключить договор на оказание образовательных услуг?': 'Заключить договор можно обратившись в школу. Для этого возьмите с собой документ, удостоверяющий личность, ИНН, СНИЛС, а также документы ребенка',
    'Каким способом можно оплатить образовательные услуги?': '1. Обратиться в школу для оплаты в кассе\n2. Оплатить онлайн по реквизитам счета',
    'Как вернуть средства за неоказанные услуги?': 'Написать заявление на возврат средств, обратившись в образовательное учреждение.'
}

STUDENT_TOPICS = {
    'Мои права и обязанности': 'Твои права: 1. На уважение (даже если ты получил двойку).\n2. На ошибку (пересдача — законна).\n3. На здоровье (отпустить к медсестре — обязаны).\n4. На личные вещи (телефон, рюкзак — неприкосновенны).\n\nТвои обязанности: 1. Учиться (да, это записано в Конституции).\n2. Не ломать школьное имущество.\n3. Не мешать другим учиться.',
    'Что делать, если меня буллят в школе?': '— Обратиться к классному руководителю\n— Обратиться к психологу в школе.\n— Позвонить на горячую линию психологической помощи для детей и подростков: 8 800 2000 122',
    'Как подать апелляцию на процедуру экзамена или на результаты?': 'Обратиться к классному руководителю и заполнить заявление установленного образца.',
    '🔴': None   # будет открывать подменю с Reply-кнопками
}

# Подменю для красной кнопки
SUB_TOPICS = {
    "Экстренная связь с директором": "89656172503",
    "Сообщить о драке, угрозах безопасности": "89656172503"
}

ALL_TOPICS = {**PARENT_TOPICS, **STUDENT_TOPICS}

bot = telebot.TeleBot(TOKEN)

# ================= КЛАВИАТУРЫ =================
def get_role_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    for role in ROLES:
        markup.add(types.KeyboardButton(role))
    return markup

def get_parent_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for topic in PARENT_TOPICS:
        markup.add(types.KeyboardButton(topic))
    return markup

def get_student_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for topic in STUDENT_TOPICS:
        markup.add(types.KeyboardButton(topic))
    return markup

def get_sub_keyboard():
    """Клавиатура для подменю (две кнопки + Назад)"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for topic in SUB_TOPICS:
        markup.add(types.KeyboardButton(topic))
    markup.add(types.KeyboardButton("◀️ Назад"))
    return markup

# ================= ОБРАБОТЧИКИ =================
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        'Привет! Я твой бот-помощник в школе "Арифметика". Здесь ты можешь узнать ответы на интересующие тебя вопросы.',
        reply_markup=get_role_keyboard()
    )

@bot.message_handler(func=lambda message: message.text in ROLES)
def handle_role(message):
    if message.text == 'Я — родитель':
        keyboard = get_parent_keyboard()
        msg = 'Выберите интересующую тему:'
    else:
        keyboard = get_student_keyboard()
        msg = 'Выбери интересующую тему:'
    bot.send_message(message.chat.id, msg, reply_markup=keyboard)

# Обработчик красной кнопки – показывает Reply-клавиатуру с подменю
@bot.message_handler(func=lambda message: message.text == "🔴")
def handle_red_button(message):
    bot.send_message(
        message.chat.id,
        "Выберите одну из тем:",
        reply_markup=get_sub_keyboard()   # ← заменено на Reply-клавиатуру
    )

# Обработчик кнопок из подменю
@bot.message_handler(func=lambda message: message.text in SUB_TOPICS)
def handle_sub_topic(message):
    answer = SUB_TOPICS[message.text]
    bot.send_message(message.chat.id, answer)

# Кнопка «◀️ Назад» – возврат в основное меню ученика
@bot.message_handler(func=lambda message: message.text == "◀️ Назад")
def handle_back(message):
    bot.send_message(
        message.chat.id,
        "Выбери интересующую тему:",
        reply_markup=get_student_keyboard()
    )

# Остальные темы (родительские и ученические, кроме 🔴)
@bot.message_handler(func=lambda message: message.text in ALL_TOPICS and message.text != '🔴')
def handle_topic(message):
    answer = ALL_TOPICS[message.text]
    if answer:
        bot.send_message(message.chat.id, answer)

# Всё остальное
@bot.message_handler(func=lambda message: True)
def handle_unknown(message):
    bot.send_message(
        message.chat.id,
        'Пожалуйста, используйте кнопки меню.\n'
        'Чтобы начать заново, отправьте /start'
    )

# ================= ЗАПУСК =================
if __name__ == '__main__':
    print('Бот запущен...')
    bot.infinity_polling()
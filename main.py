import os

import telebot
from telebot import types

BOT_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def main(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('EPC')
    btn2 = types.KeyboardButton('BPMN')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text='Привет! Выбери нотацию для изучения:', reply_markup=markup)


@bot.message_handler(content_types=['text'])
def func(message):
    if message.text == "EPC":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Возможности EPC')
        btn2 = types.KeyboardButton('Пример диаграммы EPC')
        back = types.KeyboardButton('Назад')
        markup.add(btn1, btn2, back)
        bot.send_message(message.chat.id, text="Выберите опцию для EPC:", reply_markup=markup)

    elif message.text == "BPMN":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Возможности BPMN')
        btn2 = types.KeyboardButton('Пример диаграммы BPMN')
        back = types.KeyboardButton('Назад')
        markup.add(btn1, btn2, back)
        bot.send_message(message.chat.id, text="Выберите опцию для BPMN:", reply_markup=markup)

    elif message.text == "Назад":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('EPC')
        btn2 = types.KeyboardButton('BPMN')
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню", reply_markup=markup)

    elif message.text == "Возможности EPC":
        bot.send_message(
            message.chat.id,
            "Нотация EPC подходит, когда необходимо детально смоделировать процесс или сделать графическую инструкцию. "
            "Часто её используют для создания подробных регламентов."
        )

    elif message.text == "Пример диаграммы EPC":
        bot.send_photo(message.chat.id, photo=open('EPC.jpg', 'rb'))
        bot.send_message(message.chat.id, "Например, схема процесса выбора поставщика может выглядеть так.")

    elif message.text == "Возможности BPMN":
        bot.send_message(
            message.chat.id,
            "Одна из самых популярных нотаций для бизнес-моделирования. "
            "У неё есть возможность визуально изобразить зоны ответственности исполнителей — "
            "по диаграмме легко понять, "
            "кто и за какие действия и события отвечает. И возможность изобразить развилки —"
            " альтернативные и параллельные процессы."
        )

    elif message.text == "Пример диаграммы BPMN":
        bot.send_photo(message.chat.id, photo=open('BPMN.jpg', 'rb'))
        bot.send_message(
            message.chat.id,
            "Например, вот как может выглядеть процесс бронирования переговорной комнаты в офисе в нотации BPMN."
        )


bot.polling(none_stop=True)

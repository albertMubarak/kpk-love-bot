import telebot

bot = telebot.TeleBot('8696855980:AAEAkbUETYlKT_L6CtWNxxgvO0dXT9d_qpE')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,'Заполни свою анкету')
    # state machine

@bot.message_handler(content_types=['photo'])
def send_photo(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    like = telebot.types.KeyboardButton(text='❤️')
    skip = telebot.types.KeyboardButton(text='👎')
    keyboard.add(like, skip)
    bot.reply_to(message, 'Красивая фотка! ', reply_markup=keyboard)


bot.polling(non_stop=True)
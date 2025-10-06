import telebot
from logic import gen_pass
from logica import sleeping
from logicb import gen_passnow
from logicc import timeng

bot = telebot.TeleBot("")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь! команды: /sleep, /start, /bye, /password, /hello, /you_are_buttefull, /super_defense_password, /time")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands={"password"})
def send_password(message):
    bot.reply_to(message, gen_pass(10))

@bot.message_handler(commands={"sleep"})
def send_sleep(message):
    bot.reply_to(message, sleeping(3500))

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['you_are_buttefull'])
def send_you_are_buttefull(message):
    bot.reply_to(message, "Ты прекрасен(на)")

@bot.message_handler(commands=['time'])
def send_times(message):
    bot.reply_to(message, timeng())

@bot.message_handler(commands={"super_defense_password"})
def send_super_defence_password(message):
    bot.reply_to(message, gen_passnow(50))

@bot.chat_join_request_handler()
def make_some(message: telebot.types.ChatJoinRequest):
    bot.send_message(message.chat.id, 'я нашел нового пользователя!')
    bot.approve_chat_join_request(message.chat.id, message.from_user.id)

bot.infinity_polling(allowed_updates=telebot.util.update_types)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()
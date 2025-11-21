import telebot

TOKEN = "8328780934:AAHFT2XCcux_ZN2NGQwbPmeKVIs49XkEuJ0"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot is online and running 24/7 😊")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "Available commands:\n/start\n/help")

bot.polling()

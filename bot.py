import telebot
import os
TOKEN = os.getenn"8057069793:AAGUfWr8OVPZKOCPX34JvMUk9eaBTf5jXHg"
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def main(message):
	bot.send_message(message.chat.id, "Бот работает бесплатно")  

bot.infinity_polling()
	

import telebot
from telebot import types
import random
import requests
import time 
import dotenv


users_log = {}


class User:
    def __init__(self):
        api = "https://randomuser.me/api/"

        response =  requests.get(api)

        rand = response.json()

        self.first_name = rand["results"][0]["name"]["first"]

        self.last_name = rand["results"][0]["name"]["last"]

        self.country = rand["results"][0]["location"]["country"]

        self.city = rand["results"][0]["location"]["city"]

        self.email = rand["results"][0]["email"]

        self.age = rand["results"][0]["dob"]["age"]

        self.pic_url = rand["results"][0]["picture"]["large"]

        
    def __str__(self):
        return f"ФИ: {self.last_name} {self.first_name}\nВозвраст: {self.age}\nСтрана и город: {self.country}, {self.city}\nПочта: {self.email}\nСсылка на фото: {self.pic_url}"

cfg = dotenv.dotenv_values(".env")
API_TOKEN = cfg["API_TG_KEY"]
bot = telebot.TeleBot(API_TOKEN)


bot.set_my_commands([
    types.BotCommand("get_random_number", "Выдает рандомное число от 1 до 10"),
    types.BotCommand("get_random_user", "Выдает рандомного пользователя"),
    types.BotCommand("help", "показывает комманды"),
    types.BotCommand("login", "позваляет войти в систему и пользоватся остальными командами"),
    types.BotCommand("logout", "выходит из системы")
])


def validate_user(id):
    if id in users_log.keys():
        if time.time() - users_log[id] > 120:
            del users_log[id]
        else:
            users_log[id] = time.time()
            return True
        
    return False


@bot.message_handler(commands=['login'])
def login(message):
    if message.chat.id in users_log.keys():
        bot.reply_to(message, "вы уже зарегстрировались гений")
    else:    
        users_log[message.chat.id] = time.time()
        bot.reply_to(message, "позд0равляем вы зарегались")


@bot.message_handler(commands=['logout'])
def logout(message):
    if message.chat.id in users_log.keys():
        bot.reply_to(message, "ну и зачем вы ывшли?")
        del users_log[message.chat.id]
    else:    
        bot.reply_to(message, 'так вы итак не тт, используйте команду "/login" чтобы войти и только потом "/logout" чтобы выйти')


@bot.message_handler(commands=['help'])
def get_help(message):
    if validate_user(message.chat.id):
        bot.reply_to(message, f"/getRandomNumber\n/getRandomUser")
    else:
        bot.reply_to(message, 'вы кто такие? я вас не звал идите и пишите команду "/login" чтобы зарегестрироватся')        


@bot.message_handler(commands=['get_random_number'])
def random_number(message):
    if validate_user(message.chat.id):
        bot.reply_to(message, str(random.randint(1, 10)))
    else:
        bot.reply_to(message, 'вы кто такие? я вас не звал идите и пишите команду "/login" чтобы зарегестрироватся')        


@bot.message_handler(commands=['get_random_user'])
def random_user(message):
    if validate_user(message.chat.id):
        ran_user = User()
        photo = ran_user.pic_url
        bot.send_photo(message.chat.id, photo, caption=ran_user) 
    else:
        bot.reply_to(message, 'вы кто такие? я вас не звал идите и пишите команду "/login" чтобы зарегестрироватся')


bot.infinity_polling()
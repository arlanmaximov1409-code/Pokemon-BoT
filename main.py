import telebot 
from config import token
import requests
from logic import Pokemon, Fighter, Wizard
from random import randint
bot = telebot.TeleBot(token) 


from io import BytesIO
@bot.message_handler(commands=['go'])
def go(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        chance = randint(1,3)
        if chance == 1:
            pokemon = Pokemon(message.from_user.username)
        elif chance == 2:
            pokemon = Wizard(message.from_user.username)
        elif chance == 3:
            pokemon = Fighter(message.from_user.username)
        pokemon = Pokemon(message.from_user.username)
        bot.send_photo(message.chat.id, pokemon.show_img())
        
        url = pokemon.cry()
        if url:
            response = requests.get(url)
            if response.status_code == 200:
                voice = BytesIO(response.content)
                voice.name = f'{pokemon.name}.ogg'
                bot.send_voice(message.chat.id, voice)
        else:
            bot.send_message(message.chat.id, "Звук не найден")

        bot.send_photo(message.chat.id, pokemon.show_berry())
        bot.send_message(message.chat.id, "Вот ягодка для покемона")
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")

@bot.message_handler(commands=['attack'])
def attack_pok(message):
    if message.reply_to_message:
        if message.reply_to_message.from_user.username in Pokemon.pokemons.keys() and message.from_user.username in Pokemon.pokemons.keys():
            enemy = Pokemon.pokemons[message.reply_to_message.from_user.username]
            pok = Pokemon.pokemons[message.from_user.username]
            res = pok.attack(enemy)
            bot.send_message(message.chat.id, res)
        else:
            bot.send_message(message.chat.id, "Сражаться можно только с покемонами")
    else:
        bot.send_message(message.chat.id, "Чтобы атаковать, нужно ответить на сообщения того, кого хочешь атаковать")

@bot.message_handler(commands=['info'])
def informer(message):
    if message.from_user.username in Pokemon.pokemons.keys():
        pok = Pokemon.pokemons[message.from_user.username]
        bot.send_message(message.chat.id, pok.info())

@bot.message_handler(commands=['feed'])
def feed(message):
    pok = Pokemon.pokemons[message.from_user.username]
    bot.send_message(message.chat.id,pok.feed())

@bot.message_handler(commands=['scare'])
def scare(message):
    if message.reply_to_message:
        pokemon_trainer = message.reply_to_message.from_user.username
        chn = randint(1,100)
        if chn == 1:
            del Pokemon.pokemons[pokemon_trainer]
            bot.send_message(message.chat.id, "Вашего покемона спугнули, его больше не вернуть")
        else:
            bot.send_message(message.chat.id,"Не получилось пропускайте ход или у человека просто нет Покемона")
    else:
        bot.send_message(message.chat.id,"Надо ответить на сообщение того чьево Покемона ты хочешь спугнуть")


bot.infinity_polling(none_stop=True)


from random import randint
import requests
from datetime import timedelta, datetime

class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer   

        self.pokemon_number = randint(1,1000)
        self.berry_number = randint(1, 50)
        self.img = self.get_img()
        self.name = self.get_name()
        self.sound = self.get_sound()
        self.berry = self.get_berry()

        self.hp = randint(75,100)
        self.power = randint(50,100)
        self.last_feed_time = datetime.now()
        

        Pokemon.pokemons[pokemon_trainer] = self
    


    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['official-artwork']['front_default'])
    
    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    def get_sound(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['cries']['legacy'])
        
    def get_berry(self):
        url = f'https://pokeapi.co/api/v2/berry/{self.berry_number}'
        response = requests.get(url)
        if response.status_code == 200:
            berry_data = response.json()
            item_url = berry_data['item']['url']
            item_response = requests.get(item_url)

            if item_response.status_code == 200:
                item_data = item_response.json()
                return item_data['sprites']['default']

    def attack(self, enemy):
        if isinstance(enemy, Wizard):
            chance = randint(1,5)
            if chance == 1:
                return "Покемон волшебник применил щит"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}"

    def feed(self, feed_interval = 20, hp_increase = 10 ):
        current_time = datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time + self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Кормление на перезарядке, следующее время кормления покемона: {(current_time+delta_time).time()}"
 

    
    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покемона: {self.name}, Кол-во его здоровья:{self.hp}, Сила:{self.power}"


    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def cry(self):
        return self.sound

    def show_berry(self):
        return self.berry

class Wizard(Pokemon):
    def feed(self, feed_interval = 20, hp_increase = 20 ):
        current_time = datetime.datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time-delta_time}"

class Fighter(Pokemon):
    def attack(self):
        buff = randint(5,15)
        self.power += buff
        result = super().attack(enemy)
        return f"/nБоец применил супер-атаку силой в{buff}"
    
    def feed(self, feed_interval = 15, hp_increase = 10 ):
        current_time = datetime.datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time-delta_time}"




import aiohttp
import random

class Pokemon:
    pokemons = {}

    def __init__(self, pokemon_trainer: str):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = random.randint(1, 1000)
        self.name = None
        self.img = None
        self.attack_points = None
        self.defense_points = None
        self.hp = None
        self.initial_hp = None

    async def get_name(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data["forms"][0]["name"]
                else:
                    return "Pikachu"

    async def get_image(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data["sprites"]["front_default"]
                else:
                    return None
                
    async def set_stats(self):
        self.name = await self.get_name()
        stats = await self.fetch_stats()
        self.attack_points = stats["attack"]
        self.hp = stats["hp"]
        self.initial_hp = stats["hp"]
        self.defense_points = stats["defense"]

    async def fetch_stats(self):
        stats = {"attack": 0, "defense": 0, "hp": 0}
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    for stat in data["stats"]:
                        name = stat["stat"]["name"]
                        if name == "attack":
                            stats["attack"] = stat["base_stat"]
                        elif name == "defense":
                            stats["defense"] = stat["base_stat"]
                        elif name == "hp":
                            stats["hp"] = stat["base_stat"]
        return stats

    async def attack(self, enemy):
        if isinstance(enemy, Pokemon):
            if enemy.hp > self.attack_points:
                enemy.hp -= self.attack_points
                return f"Pokémon eğitmeni @{self.pokemon_trainer}, @{enemy.pokemon_trainer}'ne saldırdı!\n@{enemy.pokemon_trainer}'nin sağlık durumu şimdi: {enemy.hp}"
            else:
                enemy.hp = 0
                return f"Pokémon eğitmeni @{self.pokemon_trainer}, @{enemy.pokemon_trainer}'ni yendi!"

    async def feed(self):
        heal_amount = round(self.initial_hp * 0.25)
        self.hp += heal_amount
        if self.hp > self.initial_hp:
            self.hp = self.initial_hp
        return f"Pokemonun {self.name} beslendi ve iyileşti! Mevcut Can: {self.hp}/{self.initial_hp}"

    async def info(self):
        return f"Pokemonunun ismi: {self.name}\nSaldırı: {self.attack_points}\nSavunma: {self.defense_points}\nCan: {self.hp}/{self.initial_hp}"
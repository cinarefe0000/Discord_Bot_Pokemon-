from logic import Pokemon
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv(override=True)
TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.all()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user.name} kullanıma hazır!")

@bot.command("go")
async def go(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)
        await pokemon.set_stats()
        Pokemon.pokemons[author] = pokemon
        image_url = await pokemon.get_image()
        
        if image_url:
            embed = discord.Embed(title=f"{author}'ın Pokemonu Geldi!")
            embed.set_image(url=image_url)
            await ctx.send(embed=embed)
            await ctx.send(await pokemon.info())
        else:
            await ctx.send("Pokemonunun görüntüsü yüklenemedi.")
    else:
        await ctx.send(f"Zaten bir pokemonun var!\n{await Pokemon.pokemons[author].info()}")

@bot.command("saldır")
async def attack(ctx):
    if ctx.message.mentions:
        target = ctx.message.mentions[0]
        
        if target.name in Pokemon.pokemons and ctx.author.name in Pokemon.pokemons:
            enemy = Pokemon.pokemons[target.name]
            attacker = Pokemon.pokemons[ctx.author.name]
            result = await attacker.attack(enemy)
            await ctx.send(result)
        else: 
            await ctx.send("Savaşmak için iki tarafın da bir pokemonu olmalı!")
    else:
        await ctx.send("Lütfen saldıracağın kişiyi etiketle: !saldır @kullanıcı")

@bot.command("besle")
async def feed(ctx):
    author = ctx.author.name
    
    if author in Pokemon.pokemons:
        pokemon = Pokemon.pokemons[author]
        response = await pokemon.feed() 
        await ctx.send(response)
    else:
        await ctx.send("Henüz bir pokemonun yok! Başlamak için `!go` yazabilirsin.")

bot.run(TOKEN)
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv 
import os 
import random as rand
import webscrape as ws
import download as dl
import time

load_dotenv()

token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.voice_states = True

prefix = '>'

bot = commands.Bot(command_prefix=prefix, intents=intents)


@bot.event
async def on_ready():
    MAIN_GUILD = bot.get_guild(742819190909566976)
    channel = bot.get_channel(742819193245663287)
    members = MAIN_GUILD.members
    members_names = []
    for member in members:
        members_names.append(member.name)
    random_number = rand.randint(0, 5)
    member = members[rand.randint(0, len(members))]
    print(members_names)
    
    if random_number == 2:
        string = (', '.join(members_names))
        await channel.send(f"buna {string}!")
    elif member.id == 236811500218482689:
        await channel.send("buna... andi....")
    elif member.id == 1381296925055258824:
        await channel.send(f"buna {member.name}!")
        await channel.send("stai nu")
    else:
        await channel.send(f"buna {member.name}!")
    
    print("functionez!!")
        
    
@bot.event
async def on_guild_channel_create(channel):
    await channel.send("omg canal nou!!!")
    
@bot.event
async def on_message(message):
    if message.author.bot:
        return
    
    if message.content.startswith('andi'):
        await message.channel.send("nuuuuu")
    
    await bot.process_commands(message)
    
@bot.command()
async def echo(ctx, *, message: str):
    await ctx.message.delete()
    await ctx.send(message)

@bot.command()
async def ping(ctx):
    await ctx.send(f"{int(round(bot.latency, 2)*100)} ms")
    
@bot.command()
async def review(ctx, *, film):
    film = film.lower()
    film = film.replace(" ", "-")
    await ctx.send(ws.get_movie_review(film))

@bot.command()
async def pa(ctx, user: discord.Member=None, *, reason = None):
    if user is None:
        await ctx.send("cui ii zici pa...")
    elif reason is None:
        await ctx.send("nu sunt de acord. nu mi-ai dat motiv. nu imi place")
    else:
        await user.kick(reason=reason)
        await ctx.send(f"pa {user}....")

@bot.command()
async def intra(ctx):
    author = ctx.message.author
    channel = author.voice.channel
    
    if ctx.voice_client is not None:
        await ctx.voice_client.disconnect()
        await channel.connect()
        await ctx.send("intru acum")
        
    else:
        await channel.connect()

@bot.command()
async def iesi(ctx):
    if ctx.voice_client is None:
        await ctx.send("nu sunt conectat niciunde...")
    else:
        await ctx.voice_client.disconnect()
    
@bot.command()
async def pune(ctx, link):
    await ctx.send("downloadez...")
    dl.download_mp3(link)
    await ctx.send("gata download")
    
    author = ctx.message.author
    channel = author.voice.channel
    
    if ctx.voice_client is not None:
        await ctx.voice_client.disconnect()
        await channel.connect()
        
    else:
        await channel.connect()
        
    ctx.voice_client.play(discord.FFmpegPCMAudio("temp.mp3"))


@bot.command()
async def stop(ctx):
    if ctx.voice_client.is_playing():
        await ctx.voice_client.stop()
        await ctx.send("gata")
    else:
        await ctx.send("nu am pus nimic...")

@bot.command()
async def sterge(ctx):
    dl.delete_temp()
    
@bot.command()
async def joaca(ctx, optiune: str = None):
    optiuni = ["foarfeca", "hartie", "piatra"]
    random_bot = rand.choice(optiuni)
    if optiune is None:
        await ctx.send("nu ai pus nicio optiune.")
    elif optiune not in optiuni:
        await ctx.send("bad option")
    else:
        await ctx.send(f"am ales {random_bot}")
        if random_bot == "hartie":
            if optiune == "foarfeca":
                await ctx.send("m-ai batut. nuuu")
            elif optiune == "hartie":
                await ctx.send("hahaha egal")
            elif optiune == "piatra":
                await ctx.send("AI PIERDUT! PA")
                
        elif random_bot == "foarfeca":
            if optiune == "foarfeca":
                await ctx.send("hahaha egal")
            elif optiune == "hartie":
                await ctx.send("AI PIERDUT! PA")
            elif optiune == "piatra":
                await ctx.send("m-ai batut. nuuu")
        
        elif random_bot == "piatra":
            if optiune == "foarfeca":
                await ctx.send("AI PIERDUT! PA")
            elif optiune == "hartie":
                await ctx.send("m-ai batut. nuuu")
            elif optiune == "piatra":
                await ctx.send("hahaha egal")
                
    
bot.run(token, log_handler=handler, log_level=logging.DEBUG)
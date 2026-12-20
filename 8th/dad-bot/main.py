from discord.ext import commands
from keep_alive import keep_alive
import aiohttp, requests, shutil
from stuff import *
import discord
import os

from discord import app_commands

# other things: 
# - keep_alive.py
# - ADD THE URL TO UPTIMEROBOT

# If trying to add slash commands, use https://discord-py-slash-command.readthedocs.io/en/latest/quickstart.html
# interactions.py
# not discord.py though. diff format
# actually maybe not

# OR, use this thing
# https://stackoverflow.com/questions/71165431/how-do-i-make-a-working-slash-command-in-discord-py

# guild=discord.Object(id=895156131247304765) is not needed

keep_alive() 

TOKEN = os.environ['DISCORD_TOKEN'] 
prefix = '.' 

bot = commands.Bot(prefix, intents=discord.Intents.all())
client = discord.Client(intents=discord.Intents.all())
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
  #os.system('clear')
  await tree.sync()
  print('Logged in as '+client.user.name)

@tree.command(name = "hello", description = "hello")
async def hello(interaction):
    await interaction.response.send_message("hello")

'''
@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if basicStrip(message.content).startswith("im") or basicStrip(message.content).startswith("i'm"):
      user = getContent(basicStrip(message.content))
      await message.channel.send(message.author.mention + " Hi**{}**, I'm dad!".format(user))

    await bot.process_commands(message) #hwat?

'''
      
@tree.command(name = "joke", description = "generates a sfw or nsfw joke")
async def joke(interaction):
  #username = client.get_user(ctx.author.id)
  #await ctx.send(ctx.author.mention, "sup")

  async with aiohttp.ClientSession() as session:
    request = await session.get('https://some-random-api.com/others/joke')
    json = await request.json()
    joke = json['joke']

  await interaction.response.send_message(joke)

@tree.command(name = "simp", description = "simp card")
async def simp(interaction, avatar : str):
  #await ctx.trigger_typing() 

  #if avatar == "":
  #  avatar = interaction.author.avatar.url
  #  what??
  
  r = requests.get('https://some-random-api.ml/canvas/simpcard', data={'avatar': avatar}, stream=True)
  
  with open('simp.png', 'wb') as lolsimp:
    shutil.copyfileobj(r.raw, lolsimp)
  
  await interaction.response.send_message(file=discord.File("simp.png"))
  
client.run(TOKEN)

# https://discord.com/api/oauth2/authorize?client_id=1029476450086158466&permissions=2048&scope=bot
from discord.ext import commands
from keep_alive import keep_alive
import discord #if you need embeds
import os

# other things: 
# - keep_alive.py
# - ADD THE URL TO UPTIMEROBOT
# - enable all intents on discord developer portal

keep_alive() 

TOKEN = os.environ['DISCORD_TOKEN'] 
prefix = '.' 
intents = discord.Intents.all()
bot = commands.Bot(prefix, intents = intents)

@bot.event
async def on_ready():
  os.system('clear')
  print('Logged in as '+bot.user.name)

@bot.command()
async def hello(ctx):
  # triggers when the user types .hello
  await ctx.send(ctx.author.mention + " hi!")

bot.run("TOKEN")
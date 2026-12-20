from discord.ext import commands
from discord import app_commands

from keep_alive import keep_alive
import discord #if you need embeds
import os

# other things: 
# - keep_alive.py
# - ADD THE URL TO UPTIMEROBOT

#this template uses client
#if you want to use bot then change it ig

keep_alive() 

TOKEN = os.environ['DISCORD_TOKEN'] 
prefix = '.' 
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
  os.system('clear')
  print('Logged in as '+client.user.name)

@tree.command(name = "commandname", description = "My first application Command", guild=discord.Object(id=12417128931))
async def hello(interaction):
    await interaction.response.send_message("hi!")

client.run(TOKEN)
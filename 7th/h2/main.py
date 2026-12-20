import discord
from discord.ext import commands
import os
from stuff import *
import asyncio
from blessed import Terminal
import time as ti

t = Terminal()

prefix = 'bot'

client = discord.Client()
bot = commands.Bot(prefix, intents = discord.Intents.all())

runstart()

###!!!!!!!!!!!!
channeldefault = 954524012187377734

username = input("Input name: ")

print("")

sentmessages = 0


@client.event
async def on_ready():
  print('{0.user} ready to start'.format(client))
  print("connecting...")

  channel_id = channeldefault
  channel = await client.fetch_channel(channel_id)

  ti.sleep(0.0)
  
  await channel.send("User "+username+" has connected to "+str(channel)+" ["+str(channel_id)+"]")
  print("Connected to "+t.blue(str(channel)+" ["+str(channel_id)+"]"))

@client.event
async def on_message(message):
  e = None
  channel_id = channeldefault
  channel = await client.fetch_channel(channel_id)
  
  while e != 'exit':

    ti.sleep(1)
    e = input(t.blue("Message to send: "))
    
    await channel.send(username+": "+e)

    try:
      print(t.green("Sent")+" to "+str(channel)+" ✅")
    except Exception as msg:
      print("code has error :( "+str(msg))

client.run(os.environ['DISCORD_TOKEN'])

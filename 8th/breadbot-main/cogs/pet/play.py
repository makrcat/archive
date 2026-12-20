import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

import aiohttp, requests, shutil, time

class play(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def play(self, ctx):

    # get author id
    authorid = str(ctx.author.id)

    # if author had account
    if authorid in db.keys():

      # weird cooldown  thingies
      cooldown = 10 * 60
      #seconds
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()

      # if {first time running cmd} OR {cooldown is over}
      if "play" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["play"], format)).total_seconds() >= cooldown:

        # error handling, data get
        if db[authorid]["pets"] == {}:
          await ctx.send("You don't have a pet yet.")
          return
        pet = db[authorid]["pets"]["pet1"]

        # add happiness and whatever
        
        if pet["happiness"] + 10 > 100: pet["happiness"] = 100
        else: pet["happiness"] += 10
        if pet["trust"] + 10 > 100: pet["trust"] = 100
        else: pet["trust"] += 10

        # update pet stats
        pet["last play"] = str(datetime.datetime.utcnow())
        pet["plays this week"] += 1

        await ctx.send("Generating...")
        
        # bird
        if pet["type"] == "Breb birb":
          
          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/bird')
            json = await request.json()
            fact = json['fact']

          time.sleep(0.1)

          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/bird')
            json = await request.json()
            fact2 = json['fact']

        if pet["type"] == "Breb cat":
          
          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/cat')
            json = await request.json()
            fact = json['fact']

          time.sleep(0.1)

          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/cat')
            json = await request.json()
            fact2 = json['fact']

        if pet["type"] == "Breb doggo":
          
          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/dog')
            json = await request.json()
            fact = json['fact']

          time.sleep(0.1)

          async with aiohttp.ClientSession() as session:
            request = await session.get('https://some-random-api.com/animal/dog')
            json = await request.json()
            fact2 = json['fact']
            
        fe = simpleembed(
          "You flip through a book of animal facts",
          f"```{fact}``````{fact2}```",
        )
        
        fe.set_footer(text="Interesting. +10 trust, +10 happiness (capped at 100)")
        await ctx.send(embed = fe)
        
        # reset cooldowns
        db[authorid]["cooldowns"]["play"] = str(datetime.datetime.utcnow())
        return

      #what if author is in cooldown?:
      else:

        #calculatte time until next cmd can be run
        nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["play"], format) + datetime.timedelta(seconds = cooldown)
        difference = nexttime - datetime.datetime.utcnow()

        #send 
        e = simpleembed("The pet is tired", "Please wait {} to run this command again.".format(str(difference)))
        await ctx.send(embed = e)

    #if the user isnt in databse
    else: 
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    #update database text for visual whatever
    
    updatedatabase()

async def setup(bot): 
  await bot.add_cog(play(bot))
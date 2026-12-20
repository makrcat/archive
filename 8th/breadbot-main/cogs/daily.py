import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

class daily(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def daily(self, ctx):
    
    authorid = str(ctx.author.id)
    if authorid in db.keys():
      
      cooldown = 24 #hours
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()
  
      if "daily" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["daily"], format)).total_seconds() >= cooldown * 3600:

        bb = random.randint(10, 30)
        e = simpleembed("You've claimed your daily!", "You earned {} breadbucks and 5 xp.".format(bb))
        db[authorid]["balance"] += bb
        db[authorid]["xp"] += 5

        if random.randint(1,5) == 1:
          e.set_footer(text = "You found a `Bag of 5 Croissants`! This will help you gain `5` days of existence")
          try: db[authorid]["inventory"]["food storage"]["Bag of 5 Croissants"] += 5
          except: db[authorid]["inventory"]["food storage"]["Bag of 5 Croissants"] = 5
            
        await ctx.send(embed = e)
          
        db[authorid]["cooldowns"]["daily"] = str(datetime.datetime.utcnow())
        
  
      else:
        nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["daily"], format) + datetime.timedelta(hours = cooldown)
        difference = nexttime - datetime.datetime.utcnow()
        e = simpleembed("You've already claimed your daily rewards today!", "Please wait {} to run this command again.".format(str(difference)))
        await ctx.send(embed = e)

    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()
      

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(daily(bot))
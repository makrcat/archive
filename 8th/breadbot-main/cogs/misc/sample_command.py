import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

class sample_command(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command(aliases=["sc", "sample"]) #commands in category
  async def sample_command(self, ctx):

    authorid = str(ctx.author.id)
  
    if authorid in db.keys():
      
      cooldown = 6 #seconds
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()
  
      if "sample_command" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["sample_command"], format)).total_seconds() >= cooldown:

        db[authorid]["balance"] += 100

        embed = simpleembed("Hi!", "Sample command initiated :0")
        file = discord.File('images/minibirbs/brebbirb-love-baguette.png', filename="brebbirb-love-baguette.png")
        embed.set_thumbnail(url='attachment://brebbirb-love-baguette.png')
        await ctx.send(embed = embed, file = file)
  
        db[authorid]["cooldowns"]["sample_command"] = str(datetime.datetime.utcnow())
  
      else:
  
        nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["sample_command"], format) + datetime.timedelta(seconds = cooldown)
        difference = nexttime - datetime.datetime.utcnow()
        e = simpleembed("Sample cooldown", "Please wait {} to run this command again.".format(str(difference)))
        await ctx.send(embed = e)

    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(sample_command(bot))
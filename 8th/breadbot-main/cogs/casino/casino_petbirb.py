import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

class casino_petbirb(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def petbirb(self, ctx):
    
    authorid = str(ctx.author.id)
  
    result, xp = random.choice(list(petbirb_data.items()))
    text = '''{}
    You earned {} xp.'''.format(result, xp)
    print(xp)
  
    if authorid in db.keys():
      
      cooldown = 10 #seconds
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()
  
      if "petbirb" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["petbirb"], format)).total_seconds() >= cooldown:
  
        result, datalist = random.choice(list(petbirb_data.items()))
        xp = datalist[0]
        imagename = datalist[1]
        text = '''{}
        You earned {} xp.'''.format(result, xp)
        print(xp)
        
        db[authorid]['xp'] += xp
        embed = simpleembed("🫳 You pet a random birb...", text)

        file = discord.File('./images/colorbirbs/{}'.format(imagename), filename=imagename)
        embed.set_thumbnail(url='attachment://{}'.format(imagename))
        await ctx.send(embed = embed, file = file)
  
        db[authorid]["cooldowns"]["petbirb"] = str(datetime.datetime.utcnow())
  
      else:
  
        nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["petbirb"], format) + datetime.timedelta(seconds = cooldown)
  
        difference = nexttime - datetime.datetime.utcnow()
  
        print("user on cooldown")
        
        e = simpleembed("The birb wants a break!", "Please wait {} to run this command again.".format(str(difference)))
  
        await ctx.send(embed = e)

    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()
      

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(casino_petbirb(bot))
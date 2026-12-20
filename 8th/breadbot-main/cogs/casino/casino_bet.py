import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random
import time, asyncio

class casino_bet(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def bet(self, ctx, money = 50):

    authorid = str(ctx.author.id)
  
    if authorid in db.keys():

      if isinstance(money, str) and money.lower() == "all":
        money = db[authorid]["balance"]
      
      if db[authorid]["balance"] >= money:
      
        cooldown = 60 #seconds
        format = '%Y-%m-%d %H:%M:%S.%f'
        nowtime = datetime.datetime.utcnow()

        db[authorid]["balance"] -= money
    
        if "bet" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["bet"], format)).total_seconds() >= cooldown:

          embed = simpleembed("You bet {} breadbucks.".format(money), "You have a 49.5% chance of winning twice your money back, and 50.5% chance of losing it all. Good luck!".format(money))
          msg = await ctx.send(embed = embed)
          await msg.add_reaction("🔴")

          def check(reaction, u):
            return u == ctx.author and str(reaction.emoji) == "🔴"
    
          try:
            reaction, u = await self.bot.wait_for('reaction_add', timeout=10.0, check=check)

            r = random.randint(1, 1000)
            if r <= 505: result = "lost"
            else: result = "won"
              
            await msg.edit(embed = simpleembed("Flipping the coin...", "..."))
            time.sleep(1)

            if result == "won":
              db[authorid]["balance"] += 2 * money 
              await msg.edit(embed = simpleembed(
                "You won!", 
                "You put in {} breadbucks, and recieved {} back!".format(money, money * 2)
              ))

            else:
              await msg.edit(embed = simpleembed("You lost :(", "better luck next time~"))
        
          except asyncio.TimeoutError:
            await ctx.send("No reaction was detected.")
            
          db[authorid]["cooldowns"]["bet"] = str(datetime.datetime.utcnow())
    
        else:
    
          nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["bet"], format) + datetime.timedelta(seconds = cooldown)
          difference = nexttime - datetime.datetime.utcnow()
          e = simpleembed("You're on cooldown", "Please wait {} to run this command again.".format(str(difference)))
          await ctx.send(embed = e)

      else:

        await ctx.send("You don't have enough breadbucks to use bet!\n You have {}, but you need {}.".format(db[authorid]["balance"], money))

    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()

async def setup(bot):
  await bot.add_cog(casino_bet(bot))
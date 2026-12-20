import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *

class stats(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def stats(self, ctx, user="self"):
    
    if user == "self":
      profile_name = await self.bot.fetch_user(ctx.author.id)
      user_str = str(ctx.author.id)
    else:
      profile_name = await self.bot.fetch_user(user)
      user_str = str(user)
    #avatar = ctx.author.avatar_url
    
    if user_str not in db.keys():
      await ctx.send("You don't seem to have have a Bread Empire citizenship yet. Type `b-start` to get started!")
      return
      
    level, xp, balance = db[user_str]["level"], db[user_str]["xp"], db[user_str]["balance"]

    fooditems = ""
    inventoryitems = ""
    
    for item, dayslast in db[user_str]["inventory"]["food storage"].items():
      #amount = 0
      foodamount = 1
      
      if item in bakery_data_raw:
        defaultdayslast = bakery_data_raw[item]
        if defaultdayslast < dayslast:
          foodamount = dayslast // defaultdayslast 
        
      fooditems += "{} (x{}) - Lasts {} days \n".format(item, foodamount, dayslast)

    for item, data in db[user_str]["inventory"].items():
      if item != "food storage":
        #currently, "item" is item name, and "data" is just the amount (integer format)
        #example: {"Bread Item":3}
        if item != "Bread Crumb Crunch":
          inventoryitems += "{} (x{}) \n".format(item, data)
        else:
          inventoryitems += "{} (x{} pieces) - (for pets)".format(item, data)
    
    e = discord.Embed(title = "{}'s Profile".format(profile_name), description = "", color = 15844367,)
    e.add_field(name = "Stats", value = "```fix\nLEVEL : {} | XP : {} | BAL : {}```".format(level, xp, balance))
    e.add_field(name = "Food Storage", value = "```{}```".format(fooditems), inline = False)
    
    if inventoryitems:
      e.add_field(name = "Inventory", value = "```{}```".format(inventoryitems), inline = False)

    try:
      await ctx.send(embed = e)  
    except Exception as e: #just in case invnetory overflows.
      await ctx.send(e)

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(stats(bot))
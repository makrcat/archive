from replit import db
from stuff import *
from functions import *
from discord.ext import commands

class nopet(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def nopet(self, ctx):

    authorid = str(ctx.author.id)
  
    if authorid in db.keys():
      if "pet1" in db[authorid]["pets"].keys():
        db[authorid]["pets"] = {}
        await ctx.send("ok")
        return
      await ctx.send("you have no pet")
      
    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(nopet(bot))
from discord.ext import commands
from stuff import *
from functions import *

class smol_commands(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def test(self, ctx):
    await ctx.send("The bot is **not** down :)")

  @commands.command()
  async def help(self, ctx):
    await ctx.send(embed = helpembed())

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(smol_commands(bot))
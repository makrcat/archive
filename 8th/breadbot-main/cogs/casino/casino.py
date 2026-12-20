from discord.ext import commands
import discord
from stuff import *
from functions import *
from replit import db
from functions import *
import asyncio

store_emojis = ["🍞", "🖥️", "📽", "👕", "🍵", "💼"]


class gamble(commands.Cog):  #Category

  def __init__(self, bot):
    self.bot = bot

  @commands.command(aliases=["casino"])  #commands in category
  async def gamble(self, ctx):

    authorid = str(ctx.author.id)

    if authorid in db:

      e = discord.Embed(
        title="You've entered the casino!",
        description=
        '''The casino is filled with upbeat music and dancing lights. We hope you have some breadbucks to spend!

        Our most popular sites:
        
        > [casino] `b-casino` - casino.
        > [casino] `b-bet []` - bet some breadbuck
        > [casino] `b-deathkitchen` - cut stuff :0
        > [casino] `b-game` - play a cool memorization game!
        > [casino] `b-lottery` - try your luck on spinning this wheel.
        > [casino] `b-petbirb` - pet a birb. be careful!
        ''',
        color=15844367)

      await ctx.send(embed=e)

    else:
      await ctx.send(
        "You don't seem to have have a Bread Empire citizenship yet. Type `b-start` to get started!"
      )

    updatedatabase()


async def setup(bot):  
  await bot.add_cog(gamble(bot))
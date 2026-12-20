from discord.ext import commands, tasks
import discord
from stuff import *
from functions import *
from replit import db
from functions import *
import asyncio
'''
- whole grain store
- device store
- cinema
- designer store
- cafe
- job application
'''

store_emojis = ["🍞", "🖥️", "📽", "👕", "🍵", "💼"]


class shop(commands.Cog):  #Category

  def __init__(self, bot):
    self.bot = bot

  @commands.command()  #commands in category
  async def shop(self, ctx):

    authorid = str(ctx.author.id)

    if authorid in db:

      e = discord.Embed(
        title="You've entered the Breadland Mall!",
        description=
        '''Here we offer many things of great quality. Will you head over get fresh bread from #whole-grain-produce? Or pick up a iBread tablet from #bread-brand-devices? Let's find out! 
        
        > Bakery - `b-bakery`
        > Petshop - `b-petshop`''',
        color=15844367)

      await ctx.send(embed=e)

    else:
      await ctx.send(
        "You don't seem to have have a Bread Empire citizenship yet. Type `b-start` to get started!"
      )

    updatedatabase()


async def setup(bot):  
  await bot.add_cog(shop(bot))
import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random
import asyncio

class gift(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def gift(self, ctx, user=None, amount=None):

    if user == None or amount == None:
      await ctx.send("You need to include a user and an amount.\nThe format is `b-gift <@user> <amount>`")
      return

    authorid = str(ctx.author.id)
  
    if authorid not in db.keys():
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)
      return
      
    cooldown = 60 #seconds
    format = '%Y-%m-%d %H:%M:%S.%f'
    nowtime = datetime.datetime.utcnow()

    if "gift" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["gift"], format)).total_seconds() >= cooldown:

      giftuserid = str(user)[2:-1]
      amount = int(amount)
      
      if giftuserid not in db:
        return await ctx.send("That user doesn't exist in the database yet!")

      #else
      if db[authorid]["balance"] < amount:
        return await ctx.send("You don't have enough breadbucks! You only have {}".format(db[authorid]["balance"]))

      #else
      #other user exists in db, has enough bb
      embed = discord.Embed()
      embed.add_field(name = "Confirm?", value="Confirm the transfer of {} breadbucks to {}.".format(amount, user))

      msg = await ctx.send(embed = embed)
      await msg.add_reaction("✅")
      await msg.add_reaction("❌")

      def check(reaction, u):
        return u == ctx.author and str(reaction.emoji) in ["❌", "✅"]

      try:
        reaction, u = await self.bot.wait_for('reaction_add', timeout=10.0, check=check)

        if reaction.emoji == "✅":
          db[authorid]["balance"] -= amount
          db[giftuserid]["balance"] += amount

          embed = discord.Embed()
          embed.add_field(name = "Confirmed", value = "Successfully transferred {} to {}! Your balance is now {}.".format(amount, user, db[authorid]["balance"]))
          await ctx.send(embed = embed) 
          return

        elif reaction.emoji == "❌":
          await ctx.send("Action cancelled")
          return

      except asyncio.TimeoutError:
        await ctx.send("No response, action cancelled")
        return
      
      db[authorid]["balance"] -= amount
      db[giftuserid]["balance"] += amount

      db[authorid]["cooldowns"]["gift"] = str(datetime.datetime.utcnow())

    else:

      nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["gift"], format) + datetime.timedelta(seconds = cooldown)
      difference = nexttime - datetime.datetime.utcnow()
      e = simpleembed("Sample cooldown", "Please wait {} to run this command again.".format(str(difference)))
      await ctx.send(embed = e)
      return

    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(gift(bot))
from discord.ext import commands, tasks
import discord
from stuff import *
from functions import *
from replit import db
import random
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


class shop_bakery(commands.Cog):  #Category

  def __init__(self, bot):
    self.bot = bot

  @commands.command()  #commands in category
  async def bakery(self, ctx):

    authorid = str(ctx.author.id)
    if authorid in db.keys():

      e = bakery_embed()
      #msg = await ctx.send(embed = simpleembed("test", 'e'))
      shop = await ctx.send(embed=e)
      numbers = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "✅", "❌"]
      for num in numbers:
        await shop.add_reaction(num)

      e = simpleembed("🛒 Shopping Cart (max 6)", "None")
      msg = await ctx.send(embed=e)

      i = 0
      contents = {}
      totalmoney = 0

      while True:
        i += 1

        def check(reaction, u):
          return u == ctx.author and str(reaction.emoji) in numbers

        try:
          reaction, u = await self.bot.wait_for('reaction_add',
                                                timeout=10.0,
                                                check=check)

          if reaction.emoji not in ["✅", "❌"]:

            bread_data = bakery_data[reaction.emoji]
            bb = bread_data[0]
            extradays = bread_data[0]

            breadname = bread_data[1]

            totalmoney += bb

            if i <= 6:

              try:
                contents[breadname] += 1
              except:
                contents[breadname] = 1

              shoppingcart = ""
              for b, d in contents.items():
                shoppingcart += "{} (x{})\n".format(b, d)

            await msg.edit(
              embed=simpleembed("🛒 Shopping Cart (max 6)", shoppingcart))

          else:
            if reaction.emoji == "✅":
              if db[authorid]["balance"] >= totalmoney:
                db[authorid]["balance"] -= totalmoney  #pay for the food

                for food, amount_of_food in contents.items():
                  food_last_days = bakery_data_raw[food] * amount_of_food

                  print(food, amount_of_food, food_last_days)

                  if food != "Bread Crumb Crunch":

                    try:
                      db[authorid]["inventory"]["food storage"][
                        food] += food_last_days
                    except:
                      db[authorid]["inventory"]["food storage"][
                        food] = food_last_days

                  else:

                    try:
                      db[authorid]["inventory"][food] += food_last_days
                    except:
                      db[authorid]["inventory"][food] = food_last_days

                return await msg.edit(embed=simpleembed(
                  "🛒 You successfully bought these items!", shoppingcart))

              else:
                return await ctx.send("You have {}, it costs {}".format(
                  db[authorid]["balance"], totalmoney))

            elif reaction.emoji == "❌":
              return await ctx.send("OK! I discarded those items.")

          await reaction.remove(u)

        except asyncio.TimeoutError:
          print("Shopping cart empty")

    else:
      await ctx.send(
        "You don't seem to have have a Bread Empire citizenship yet. Type `b-start` to get started!"
      )

    updatedatabase()


async def setup(bot):
  await bot.add_cog(shop_bakery(bot))

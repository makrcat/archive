import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

import aiohttp, requests, shutil, time


class image(commands.Cog):  #Category

  def __init__(self, bot):
    self.bot = bot

  @commands.command()  #commands in category
  async def image(self, ctx, type=""):

    # get author id
    authorid = str(ctx.author.id)

    # if author had account
    if authorid in db.keys():

      # weird cooldown  thingies
      cooldown = 2 * 60
      #seconds
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()

      # if {first time running cmd} OR {cooldown is over}
      if "image" not in db[authorid]["cooldowns"] or (
          nowtime -
          datetime.datetime.strptime(db[authorid]["cooldowns"]["image"],
                                     format)).total_seconds() >= cooldown:

        haspet = True

        # error handling, data get
        if db[authorid]["pets"] == {}:
          # await ctx.send("You don't have a pet yet.")
          haspet = False
          # return

        if haspet:

          pet = db[authorid]["pets"]["pet1"]

          # add happiness and whatever

          if pet["happiness"] + 10 > 100: pet["happiness"] = 100
          else: pet["happiness"] += 10
          if pet["trust"] + 10 > 100: pet["trust"] = 100
          else: pet["trust"] += 10

          # update pet stats
          pet["last play"] = str(datetime.datetime.utcnow())
          pet["plays this week"] += 1

          # oh god
          # if "last image" in pet:
          #  del pet["last image"]

        if type == "" and haspet == False:  # user nas no pet and didn't provide animal
          type = "birb"

        msg = await ctx.send("Generating...")

        # bird
        if (haspet and pet["type"] == "Breb birb"
            ) or type.lower() == "birb" or type.lower() == "bird":

          async with aiohttp.ClientSession() as session:
            request = await session.get(
              'https://some-random-api.com/animal/bird')
            json = await request.json()
            img = json['image']

        if (haspet and pet["type"] == "Breb cat") or type.lower() == "cat":

          async with aiohttp.ClientSession() as session:
            request = await session.get(
              'https://some-random-api.com/animal/cat')
            json = await request.json()
            img = json['image']

        if (haspet and pet["type"] == "Breb doggo"
            ) or type.lower() == "doggo" or type.lower() == "dog":

          async with aiohttp.ClientSession() as session:
            request = await session.get(
              'https://some-random-api.com/animal/dog')
            json = await request.json()
            img = json['image']

        await msg.edit(content = "You generated an animal image!")
        await ctx.send(img)

        if random.randint(1, 10) == 1:
          await ctx.send(
            "Tip: You can specify `doggo`/`cat`/`birb` to view other animals! `b-image doggo`"
          )

        # reset cooldowns
        db[authorid]["cooldowns"]["image"] = str(datetime.datetime.utcnow())
        return

      #what if author is in cooldown?:
      else:

        #calculatte time until next cmd can be run
        nexttime = datetime.datetime.strptime(
          db[authorid]["cooldowns"]["image"],
          format) + datetime.timedelta(seconds=cooldown)
        difference = nexttime - datetime.datetime.utcnow()

        #send
        e = simpleembed(
          "Cooldown",
          "Please wait {} to run this command again.".format(str(difference)))
        await ctx.send(embed=e)

    #if the user isnt in databse
    else:
      e = simpleembed(
        "You don't seem to have have a Bread Empire citizenship yet.",
        "Type `b-start` to get started!")
      await ctx.send(embed=e)

    #update database text for visual whatever

    updatedatabase()


async def setup(bot):
  await bot.add_cog(image(bot))

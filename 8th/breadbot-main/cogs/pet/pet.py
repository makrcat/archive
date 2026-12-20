import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random


class pet(commands.Cog):  #Category

  def __init__(self, bot):
    self.bot = bot

  @commands.command()  #commands in category
  async def pet(self, ctx, authorid=""):

    if authorid == "":
      authorid = str(ctx.author.id)

    if authorid in db.keys():

      cooldown = 60  #seconds
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()

      if "pet" not in db[authorid]["cooldowns"] or (
          nowtime -
          datetime.datetime.strptime(db[authorid]["cooldowns"]["pet"],
                                     format)).total_seconds() >= cooldown:

        if db[authorid]["pets"] == {}:

          await ctx.send(embed=simpleembed(
            "Sorry, you don't have a pet yet",
            "You can buy a pet at the petshop (`b-petshop`)."))
          return

        # i need to use return statements more ;v;;

        user = db[authorid]
        pet_data_1 = user["pets"]["pet1"]  # no other pets right now

        pet_type = pet_data_1["type"]
        pet_image_idle_thumbnail = pet_images[pet_type]["idle"]

        pet_embed = discord.Embed(title=pet_data_1["name"],
                                  description="A `LVL {}` `{}`.".format(
                                    pet_data_1["level"], pet_data_1["type"]))

        pet_embed.set_thumbnail(url=pet_image_idle_thumbnail)

        pet_embed.add_field(
          name="STATS",
          value=
          "```fix\nTRUST : {} | SATIETY : {}\nHAPPINESS : {} | ENERGY : {}```".
          format(pet_data_1["trust"], pet_data_1["satiety"],
                 pet_data_1["happiness"], pet_data_1["energy"]),
          inline=False)

        time_from_play = (nowtime - datetime.datetime.strptime(
          pet_data_1["last play"], format)).total_seconds()
        print(time_from_play)
        show_time = ""
        if time_from_play >= 60 and time_from_play < 3600:
          show_time = "{} minute(s) ago".format(int(time_from_play // 60))
        elif time_from_play >= 3600 and time_from_play < 86400:
          show_time = "{} hour(s) ago".format(int(time_from_play // 3600))
        else:
          show_time = "{} day(s) ago".format(int(time_from_play // 86400))

        pet_embed.add_field(
          name="INFO",
          value="```Last play : {}\nTimes played with this week : {}```".
          format(show_time, pet_data_1["plays this week"]),
          inline=False,
        )

        pet_embed.set_footer(
          text="Adopted on {}".format(pet_data_1["adoption date"][:16]))

        await ctx.send(embed=pet_embed)

        db[authorid]["cooldowns"]["pet"] = str(datetime.datetime.utcnow())

      else:

        nexttime = datetime.datetime.strptime(
          db[authorid]["cooldowns"]["pet"],
          format) + datetime.timedelta(seconds=cooldown)
        difference = nexttime - datetime.datetime.utcnow()
        e = simpleembed(
          "Wait",
          "Please wait {} to run this command again.".format(str(difference)))
        await ctx.send(embed=e)

    else:  #if the user isnt in databse
      e = simpleembed(
        "You don't seem to have have a Bread Empire citizenship yet.",
        "Type `b-start` to get started!")
      await ctx.send(embed=e)

    updatedatabase()


async def setup(bot):  #first person didnt include async asdlgkjsdl
  await bot.add_cog(pet(bot))
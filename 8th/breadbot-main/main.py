from discord.ext import commands, tasks
import discord  #if you need embeds
from replit import db
from keep_alive import keep_alive
from stuff import *
from functions import *
import os

keep_alive()

TOKEN = os.environ['DISCORD_TOKEN']
prefix = 'b-'
intents = discord.Intents.all()
bot = commands.Bot(prefix, intents=intents)

bot.remove_command("help")


@bot.event
async def on_ready():
  update_food_balance.start()
  daily_pet_check.start()  #trust value
  weekly_pet_check.start()

  #update_pet_stats.start()

  i = 0
  print(f'Logged in as: {bot.user.name}')
  print(f'With ID: {bot.user.id}')
  print("")

  for f in os.listdir("./cogs"):

    if f.endswith(".py"):
      await bot.load_extension("cogs." + f[:-3])
      c_index = i % len(ANSI_escape_codes)
      color = ANSI_escape_codes[c_index]
      i += 1
      print("Loaded extension {}{} \033[0m".format(color, f))

    elif f != "__pycache__":
      print("Loading extensions in subdirectory {} \n".format(f))
      for subfile in os.listdir("./cogs/{}".format(f)):

        if subfile.endswith(".py"):
          await bot.load_extension("cogs." + f + "." + subfile[:-3])
          c_index = i % len(ANSI_escape_codes)
          color = ANSI_escape_codes[c_index]
          i += 1
          print("--> Loaded extension {}{} \033[0m".format(color, subfile))

      print("")


@bot.command()
async def needmoneyfortestingpurposes(ctx):
  db[str(ctx.author.id)]["balance"] += 1000
  await ctx.reply("okf")


@tasks.loop(hours=24 * 7 / 4) # it aint stayin online
# it's fine though it has a check so it's not gonna duplicat
async def weekly_pet_check():
  cooldown = 24 * 60 * 60 * 7  #every week
  format = '%Y-%m-%d %H:%M:%S.%f'
  nowtime = datetime.datetime.utcnow()

  if "last weekly pet check" not in db or (
      nowtime - datetime.datetime.strptime(
        db["last weekly pet check"], format)).total_seconds() >= cooldown:

    for authorid, data in db.items():
      if authorid.isdigit():

        print("Checking pets for {}".format(authorid))
        pet_data = db[authorid]["pets"]

        if pet_data != {}:
          #they have a pet!
          pet_data_1 = db[authorid]["pets"]["pet1"]
          print(pet_data_1)
          plays_week = pet_data_1["plays this week"]
          alarm = True

          if plays_week < 3 and alarm == True:
            #no more pet lol
            db[authorid]["pets"] = {}
            user = await bot.fetch_user(authorid)
            e = simpleembed("You didn't play with the pet enough this week :(",
                            "The pet ran away. Remember to play with it!")
            #db[authorid]["pets"] = {}

            await user.send("Hello {}".format(user.mention), embed=e)

          pet_data_1["plays this week"] = 0

    db["last weekly pet check"] = str(datetime.datetime.utcnow())
    #db["763899955672645632"]["pets"]["pet1"]["trust"] += 40

    print("[weekly pet check] All done.")

  else:
    print("Looks like it's not time to check the pets [weekly] yet.")


#@tasks.loop(hours=24)
#we can set two counters, one for the daily food and one for the weekly check


@tasks.loop(hours=6) # this is because it might do the annoying offline thing. should be 24 if this thing would actually stay online
async def daily_pet_check():
  cooldown = 24 * 60 * 60  #every day
  format = '%Y-%m-%d %H:%M:%S.%f'
  nowtime = datetime.datetime.utcnow()

  if (nowtime - datetime.datetime.strptime(
      db["last daily pet check"], format)).total_seconds() >= cooldown:

    for authorid, data in db.items():
      if authorid.isdigit():

        print("Checking pets for {}".format(authorid))
        pet_data = db[authorid]["pets"]

        if pet_data != {}:
          #they have a pet!
          pet_data_1 = db[authorid]["pets"]["pet1"]
          print(pet_data_1)
          last_action_command = pet_data_1["last play"]

          time_between = (nowtime - datetime.datetime.strptime(
            last_action_command, format)).total_seconds()

          if time_between > 24 * 60 * 60:
            db[authorid]["pets"]["pet1"]["trust"] -= 10

          if pet_data_1["trust"] <= 0 or pet_data_1["satiety"] <= 0:
            #no more pet lol
            alarm = True  ###

            if alarm == True:
              db[authorid]["pets"] = {}
              user = await bot.fetch_user(authorid)

              e = simpleembed("Your pet was not happy.",
                              "The pet ran away. Remember to play with it!")

              await user.send("Hello {}".format(user.mention), embed=e)

    #db["last daily pet check"] = str(datetime.datetime.utcnow())
    #db["763899955672645632"]["pets"]["pet1"]["trust"] += 40

    #print("[pet check] All done.")

    ## AUTOFEED BEACSUE I LAZY

    for authorid, data in db.items():
      if authorid.isdigit():

        print("AUTOFEED for {}".format(authorid))
        pet_data = db[authorid]["pets"]

        if pet_data != {}:
          #they have a pet!
          pet_data_1 = db[authorid]["pets"]["pet1"]

          time_between = (nowtime - datetime.datetime.strptime(
            last_action_command, format)).total_seconds()

          # BCC
          if "Bread Crumb Crunch" not in data[
              "inventory"] or data["inventory"]["Bread Crumb Crunch"] <= 0:
            del data["inventory"]["Bread Crumb Crunch"]

          else:
            data["inventory"]["Bread Crumb Crunch"] -= 1

          # STATIETY DECREASE
          if pet_data_1["satiety"] - 20 >= 0:
            pet_data_1["satiety"] -= 20
          else:
            pet_data_1["satiety"] = 0

          # RUN AWAY DETECTION
          if pet_data_1["satiety"] <= 0:
            #no more pet lol
            alarm = True  ###

            if alarm == True:
              db[authorid]["pets"] = {}
              user = await bot.fetch_user(authorid)

              e = simpleembed(
                "Your pet was very hungry.",
                "The pet ran away. You didn't buy enough bread crumb crunch, did you? :("
              )

              await user.send("Hello {}".format(user.mention), embed=e)

    db["last daily pet check"] = str(datetime.datetime.utcnow())
    #db["763899955672645632"]["pets"]["pet1"]["trust"] += 40

    print("[autofeed][pet check] All done.")

  else:
    print("Looks like it's not time to check the pets yet.")


@tasks.loop(hours=24)
async def update_food_balance():

  cooldown = 24 * 60 * 60  #every day
  format = '%Y-%m-%d %H:%M:%S.%f'
  nowtime = datetime.datetime.utcnow()

  if (nowtime - datetime.datetime.strptime(db["last food withdrawal"], format)
      ).total_seconds() >= cooldown:  #has it been a day yet?

    #If yes, notify people who have their acc expiring
    for authorid, data in db.items():

      if authorid.isdigit():

        if data["inventory"]["food storage"]:  #if not empty
          print("UPdating for", authorid)
          food_storage = data["inventory"]["food storage"]

          firstitem = list(food_storage.keys())[0]
          data["inventory"]["food storage"][firstitem] -= 1

          if data["inventory"]["food storage"][firstitem] == 0:  #only one item
            del data["inventory"]["food storage"][firstitem]  #item is gone.

          updatedatabase()

          daysleft = sum(data["inventory"]["food storage"].values())
          print("Days left", daysleft)

          if len(food_storage) == 1 and daysleft <= 7 and daysleft > 0:  #if

            user = await bot.fetch_user(authorid)
            e = simpleembed(
              "Your bread citizenship will expire soon!",
              "You only have a `{}` in your inventory, which will last `{}` days before your account is removed from the bread bank :("
              .format(firstitem, daysleft))

            await user.send("Hi {}!".format(user.mention), embed=e)

          elif daysleft == 0:
            del db[authorid]

            user = await bot.fetch_user(authorid)
            e = simpleembed(
              "Your bread citizenship has expired.",
              "You ran out of food! You can buy food with `b-shop`.")
            e.add_field(
              name="What happened to my account?",
              value=
              "The account is no longer part of the bread bank, and all pets affliated with the account would disappear. In the future, if you have a few special items in your inventory, you can avoid this!",
              inline=False)

            await user.send("Hi {}!".format(user.mention), embed=e)

          elif daysleft < 0:
            await user.send(
              "Hi! Apparently, you have a negative amount of days left before your account expires. This should not happen. Please spam ping the developer. Thank you!"
            )

        else:
          del db[authorid]

          user = await bot.fetch_user(authorid)
          e = simpleembed(
            "Your bread citizenship has expired.",
            "You ran out of food! You can buy food with `b-shop`.")
          e.add_field(
            name="What happened to my account?",
            value=
            "The account is no longer part of the bread bank, and all pets affliated with the account would disappear. In the future, if you have a few special items in your inventory, you can avoid this!",
            inline=False)

          await user.send("Hi {}!".format(user.mention), embed=e)

      else:  #food withdrawal counter
        pass

    #reset food withdrawal
    db["last food withdrawal"] = str(datetime.datetime.utcnow())

  else:
    print("Looks like it's not time to collect foods yet.")


bot.run(TOKEN)

import discord
from discord.utils import get
from replit import db
from stuff import *
import datetime


def simpleembed(name, value):
  e = discord.Embed()
  e.add_field(name=name, value=value)
  return e


def updatedatabase():
  file = open("database.txt", "w")
  file.write("~database visualization~")

  for key, value in db.items():
    file.write("\n----------{}----------\n".format(key))
    file.write("\n")
    #print(key) u pesky little print I searched for you for 5 minutes

    try:
      for subkey, subvalue in value.items():
        file.write(str(subkey) + " " + str(subvalue))
        file.write("\n")

    except:  #it doesnt have sub values
      file.write(str(key) + " " + str(value))
      file.write('\n')

  file.write("\n---------------------\n")
  file.close()


def helpembed():
  e = discord.Embed(
    title="Breadbot help",
    description=
    "Begin your Bread Empire journey! \n[] - optional parameter, <> mandatory parameter",
    color=15844367)

  e.add_field(name="Misc",
              value='''`b-help` - Menu with all commands, aka this :)
  `b-test` - Is the bot down?''',
              inline=False)

  e.add_field(name="Casino",
              value='''`b-casino` - casino.
  `b-bet []` - bet some breadbuck
  `b-deathkitchen` - cut stuff :0
  `b-game` - play a cool memorization game!
  `b-lottery` - try your luck on spinning this wheel.
  `b-petbirb` - pet a birb. be careful!''', inline = False)

  e.add_field(name="(View) economy",
              value='''`b-start` - start (make an account)
  `b-stats` - View your stats: balance, xp, level, and inventory!
  `b-changejob` - Change your job!
  `b-daily` - Collect daily rewards of $10 and 5 XP!
  `b-gift` - Gift some breadbucks to someone!
  `b-work`- Work for some bread bucks! Can be run once every 12 hours.''', inline = False)

  e.add_field(
    name="Shops",
    value=
    '''`b-shop` - Explore various shops where you can purchase helpful items!
  `b-petshop` - view the pet shop! With a pet, you can view cool animal facts (and possibly more)
  `b-bakery` - bakery, so that your account doesn't expire. buy some bread from #◈-whole-grain-produce!''', inline = False)

  e.add_field(
    name="Pets",
    value=
    '''`b-image []` generate funny pet image. You can also specify which pet! (has to be a pet in the petshop.)
  `b-nopet` it removes your pet, I think.
  `b-pet` view pet stats.
  `b-play` play with pet! View cool animal facts.''', inline = False)

  return e


def bakery_embed():
  e = discord.Embed(
    title="Whole Grain Produce Shop",
    description=
    '''Welcome to the Whole Grain Produce Shop! Here you will find a variety of bread. Bread is needed in one's inventory to ensure survival, and Bread Crumb Crunch is necessary for pets. By default, everyone survives for up to a week without any bread, and pets survive for 5 days.

    **Today's menu**
    1️⃣ • Bag of 5 Croissants:`$5.00` - Gives five days of free existence. 
    2️⃣ • Pita Bread:`$10.00` Bread Bucks - Gives you 10 days of free existence. 
    3️⃣ • Baguette Loaf:`$15.00` Bread Bucks - Gives you 15 days of free existence. 
    4️⃣ • Sourdough Bread:`$20.00` Bread Bucks - Gives you 20 days of free existence. 
    5️⃣ • Bread Crumb Crunch:`$25.00` Bread Bucks - Pet food for 25 days [humans cannot eat]. 
    6️⃣ • White Bread Loaf:`$30.00` Bread Bucks - Gives you 30 days of free existence.
    ''',
    color=15844367)

  return e
  #idk if this is correct


#help????
def futurecommandsembed():
  e = discord.Embed(title="Future Commands", description="", color=15844367)
  e.add_field(name="Coming Soon!",
              value='''
  🐾 Pets:
    •`b-petshop` - Buy a companion to explore the bread world with you, whether it be a cat, dog, or dragon!
    •`b-petprofile` - See your pet's stats!
    •`b-petpet` - Pet your pet! Increases Affection Points.
    •`b-feedpet` - Feed your pet! Maybe it need something to eat. Increases Hunger Points
  🏖 Tourist Attrations:
    •`b-tour` - check out some amazing places in breadland! Increases pet Happiness Points and gain some XP!
  🎁 Gifting and Transferring Items:
    •`b-gift` - Give some breadbucks to a friend! Ex: _b-gift`@breadisyum#6753` 100_
  🦜 Birb Casino:
    •`b-gamble` - game menu
      •`b-russian roulette` - either win a bountiful fortune of $500 bread bucks or face a gruesome demise... losing 69 XP
      •`b-death kitchen` - test your skill in the kitchen... and win a tasty treat if you do it right
      •`b-bet` - bet any amount of breadbucks, as long as you can afford it. 50% of winning or losing that amount.
      •`b-birbfight` - play with a friend! control your birb's moves to defeat your opponent and win some breadbucks!
  ''')


def add_pet_to_user(user_id, pettype):
  #given that user id is already in db
  #gievn that pet name is in shop
  #given that user already has enough moeny

  print("NO")


def add_pet_to_user(userid, user_name, pet_data):

  pettype = pet_data["type"]
  #petimage = pet_data["image"]
  #petdesc = pet_data["description"]
  petcost = pet_data["cost"]
  #petxpreq = pet_data["xp_requirement"]
  #petabilities = pet_data["abilities"]

  db[userid]["balance"] -= petcost

  db[userid]["pets"] = {
    "pet1": {
      "name": "{}'s {}".format(user_name, pettype),
      #customize in future
      "type": pettype,
      "trust": 100,  #max 100
      "satiety": 100,
      "happiness": 100,
      "energy": 100,
      "adoption date": str(datetime.datetime.utcnow()),
      "last play": str(datetime.datetime.utcnow()),
      "plays this week": 0,  #is cleared weekly. :) hopefully.
      "level": 1,
    }
  }

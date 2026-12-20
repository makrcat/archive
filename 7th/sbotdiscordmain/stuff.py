#from discord.ext import commands
import random
import discord

import operator
from replit import db
import discord.utils
from datetime import datetime

nsfwlist = []
#nvm

ballresponses = ["Of course <:cody_happy:860641592955371553>","That's obvious","Hmm I'm not sure", "How should I know", "Yeah","Eventually","Never","Sometimes","In 3 seconds yeah","Yes","Nope","No", "Idk and idc :P", "Mhm...", "I'M TAKING A FUDGING NAP WAKE ME UP LATER", "Probably", "If yes then that would be a problem wouldn't it", "Why would I tell you", "Potato <:thonkouo:897887831903596554>","I'll tell you after I play foosball", "I'm in the middle of eating practice","Yes yes yes", "Nooooo.", "Yupp", "Shut up, ur being annoying","wtf <:cody_ded:860641393596432405>", "How do you expect me to answer *that*???", "You are weird, and NO", "Duh", "As if it hasn't happened already", "possibly"]

greetings = ["hai :D","hi","bye","hello", "why are you here"]

cost = {"sr":6998, "fp":500, "nothing":5}

workjob = ["You help the birbs", "You moderate this server", "You bake a cake", "You do some serious thinking in r/thinking on reddit <:thinkexplode:901625448373579806>", "You play a game", "You bake a cupcake", "You make ice cream", "You read a story", "You teach someone something"]

fishlist = {"pog fish":100, "smol fish":10, "large fish":50, "weird fish":69, "dead fish":1, "tattered old shoe":5, "troll fish":96, "lunchbox":20, "pencil": 5, "hsif":2}

sellable = ["pog fish", "smol fish", "large fish", "weird fish", "dead fish", "tattered old shoe", "lunchbox", "pencil", "lunchbox", "hsif"]

rip_you = ["tattered old shoe", "dead fish", "hsif"]
rarecollectables = ["figurine", "screenshot"]

unicodeemojidice = {"1": "⚀", "2":"⚁", "3":"⚂", "4": "⚃", "5": "⚄", "6":"⚄"}

def eightball(message):
  
  eightballresult = random.choice(ballresponses)

  embedVar = discord.Embed()
  embedVar.add_field(name=message, value=eightballresult)
  embedVar.set_thumbnail(url = "https://i.ibb.co/8csD3xv/imageedit-3-7954601321.png")

  return embedVar

desc = '''
This bot can now filter out swear words! Even if you substitute letters, repeat letters, or add characters inbetween, Spammybot can see. We use the python profanity-filter library plus some extra stuff to detect swear words

`add current server` to add your server
`del current server` to remove your server

`ignore swear pls` remove personal text censoring (whitelisted people & admins)
`don't ignore swear pls` add back personal text censoring (whitelisted people & admins)

`unwhitelist id <id>` the user with that id can't swear until you turn it off
`whitelist id <id>` (and they can swear now)

`view whitelisted words`

Found a bug? `add bug <bug>`

(for troll functions, do `troll functions help`)

Alternatively, you can type `normal functions help` for this to pop up again.
'''
#troll function is in other thing

def modhelp():
  return discord.Embed(title="MOD FEATURE", description = desc, color=15844367)

def spamhelp():
  embedVar = discord.Embed(title = "Spammybot Help", description="Hi! Thanks for using spammybot!\n`<>` is a mandatory parameter, and `[]` means the parameter is optional.\n\nTotal commands: `22`", color=0x008200, timestamp=datetime.utcnow())

  embedVar.add_field(name = "Game commands", value = "`s-8ball` — 8ball command\n`s-dice [number of dice]` — dice command \n`s-roll <sides>` — Basically the same as 's-dice' but you get to choose the number of sides", inline = False)

  embedVar.add_field(name = "✨ Annoying commands ✨", value = "`s-spam <spam> <number of times>` — What's a SpammyBot without spam?\n`s-ping <@someone> <number of times>` — If they get mad do not blame me", inline = False)

  embedVar.add_field(name="Currency commands", value = "`s-work` — earn some levelpoints <:levelpoint:908896856573104138> by working\n`s-fish` — fish\n`s-inv` — view your inventory!\n`s-sell <item> <amount>` — sell the random things you've gotten while fishing\n`s-shop` — viw spammybot shop\n`s-buy <item> <amount>` — buy items from the shop\n`s-lb` — view levelpoint leaderboard", inline = False)

  embedVar.add_field(name="Settings", value = "`s-settings` — view and manage settings, like ping and spam rate!\n`s-set_setting <thing> <what you want to set it as>` — set your settings\n`s-resetprofile` — reset your profile...be careful with this command; it resets your economy stats too!", inline = False)

  embedVar.add_field(name="Reactions", value = "`s-giveup` — utterly give up.\n`s-fdance` — summon a fortnight dance\n`s-taketheL <user>` — haha take the L", inline = False)

  embedVar.add_field(name="Other stuff", value = "`s-invite` — Sends the link to invite the bot :3\n`s-say <what you the bot to say>`  — make the bot say stuff\n`s-status <words> <game/song/show>`  — (only for one server to use)\n||`s-rr` [user id] — Your trusty rickroll 😏||\n`s-resetall` — only for the devs to use lol\n`s-viewbadge` — If you bought the grinder badge in s-shop, you get a special badge", inline = False)

  embedVar.set_footer(text="Never gonna give you up", icon_url = "https://sbotdiscordmain.leshui.repl.co/rickroll.gif")

  return embedVar
  

def binary(thing):
  #num = the entered number, is already int
  #listnum = the first num used to create the   multiples or two list (multiples)
  x = thing
  multiples = []
  used = []

  listnum = 1
  num = x

  sentmessage = ""

  if x == "0":
    return str(thing)+" in binary is 0. It's kind of obvious"

  else: 
    while num >= listnum:
      multiples.append(listnum)
      listnum = listnum*2

      #so far so good. now do num - [each of the numbers] until it is a negative

    for i in range(len(multiples)):
      maxrightnow = max(multiples)
      multiples.pop()
    
      if num - maxrightnow >= 0:
        num = num - maxrightnow
        used.append("1")
        
      else:
        used.append("0") 
    
    for digit in used:
      sentmessage += digit

    return sentmessage

def splitt(x):
  return [char for char in x]


def ae(user, serverid):
  if user in db:
    pass
  else:
    db[user] = {"levelpoints":0, "serverid":serverid, "settings":{"spam_rate":1, "ping":"True"}, "inventory items":{}, "last_message":"d"}

def lbsort(): #smol - large
  leaderb = {}
  
  for i in db:
    key = i
    value = db[i]
    
    lvlpts = value["levelpoints"]
    leaderb[key] = lvlpts

  new_d = dict(sorted(leaderb.items(), key=operator.itemgetter(1), reverse=True)[:10])
  return new_d

def sortedfull():
  leaderb = {}

  for i in db:
    key = i
    value = db[i]
            
  leaderb[key] = value
  new_d = dict(sorted(leaderb.items(), key=operator.itemgetter(1), reverse=True))
  return new_d
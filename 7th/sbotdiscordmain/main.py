from discord.ext import commands
import discord, os, random, time, keep_alive, asyncio
from replit import db

from stuff import *

TOKEN = os.environ['DISCORD_TOKEN']

prefix = "s-"

bot = commands.Bot(prefix)
bot.remove_command('help')

client = discord.Client()

##################

#### BOT EVENTS ####

@bot.event
async def on_ready():
  print('ready')




@client.event
async def on_message(message):
  if message.author == client.user:
    return

  elif message.content.startswith("I'm"):
    a = message.split()
    del a[0]
    msg2send = ""
    for thing in a:
      msg2send += " "+thing

    message.channel.send("Hi "+msg2send+", I'm a spam bot!")


#### CMDS ####

#invite
@bot.command()
async def invite(ctx):
  await ctx.send("Invite the bot with this link: https://discord.com/api/oauth2/authorize?client_id=870159595119718450&permissions=274945402944&scope=bot")
#invite

@bot.command()
async def say(ctx, *args):
  # args contains all arguments written after the command 
  await ctx.message.delete()
  await ctx.send(" ".join(args[:]))

@bot.command(aliases=['8ball'])
async def eball(ctx, *args):
  # args contains all arguments written after the command 
  try:
    e = eightball(" ".join(args[:]))
    await ctx.send(embed = e)
  except Exception as e:
    await ctx.send(e)

@bot.command()
async def settings(ctx):
  #0948029844354: {"levelpoints":0, "settings":{"spam_rate":1, "ping":"False"}, "inventory items":{}}

  userid = ctx.author.id

  ae(str(userid), ctx.message.guild.id)
    
  userprofile = db[str(userid)]
  usersettings = userprofile["settings"]
    
  spam_rate = usersettings["spam_rate"] #int
  ping = usersettings["ping"] #stor

  settings = "Spam rate: "+str(spam_rate)+"\nPing: "+ping

  embedVar = discord.Embed(title = ctx.author.name+"'s settings", description = settings, color = 0x008200)
  embedVar.set_footer(text = "Use `s-set_setting [setting] [thing]` to set your settings!")

  await ctx.send(embed = embedVar)

@bot.command()
async def verify(ctx):
  print("yeah")
  
@bot.command()
async def spam(ctx, *args):
  splitted = [char for char in args] #splitt

  #yay 5 0.5

  user = ctx.author.id

  ae(str(user), ctx.message.guild.id)
  userprofile = db[str(user)]
  usersettings = userprofile["settings"]
    
  spam_rate = usersettings["spam_rate"] #int
  ping = usersettings["ping"] #str

  if len(splitted) == 1:
    await ctx.send("The format is `s-spam [stuff] [number of times]`.")

  else:
    if splitted[-1].isdigit():
      if int(splitted[-1]) < 1000:

        spamtimes = int(splitted[-1])

        message2send = ""

        for i in range(len(splitted)-1):
          message2send = message2send+" "+str(splitted[i])
          i = i+1
        message2send = message2send.strip()

        if message2send.strip().lower() not in nsfwlist:
          for i in range(spamtimes):
            await ctx.send(message2send)
            await asyncio.sleep(delay = int(spam_rate))
        else:
          await ctx.send("That seems to be nsfw")
      else:
        await ctx.send("Don't you think `"+str(splitted[-1])+"` messages is more spam than you need?")
    else:
      if ping == "True":

        await ctx.send("Hey "+ctx.author.mention+",\nHow am I supposed to spam your message `"+str(splitted[len(splitted)-1])+"` times?!?!")
      
      elif ping == "False":
        await ctx.send("Hey "+ctx.author.name+" how am I supposed to spam your message `"+str(splitted[len(splitted)-1])+"` times")

      else:
        await ctx.send("something went very wrong... this message is supposed to NEVER show up")

@bot.command()
async def help(ctx):
  await ctx.send(embed = spamhelp())
  #await ctx.send(embed = modhelp())

#### BOT COin #### bot

@bot.command()
async def bal(ctx):
  user = str(ctx.author.id)
  ae(user, ctx.message.guild.id)

  userprofile = db[user]
  userinv = userprofile["inventory items"]

  e = "Levelpoints: "+str(userprofile["levelpoints"])+" <:levelpoint:908896856573104138>"

  embedVar = discord.Embed()
  if "Spammybot grinder badge <:grinderbadge:927075568351051786>" in userinv:
    embedVar.add_field(name=ctx.author.name+" <:grinderbadge:927075568351051786> 's balance", value=e, inline=False)
  else:
    embedVar.add_field(name=ctx.author.name+"'s balance", value=e, inline=False)

  await ctx.send(embed = embedVar)

@bot.command()
async def inv(ctx):
  user = str(ctx.author.id)

  ae(user, ctx.message.guild.id)
  userprofile = db[user]
  userinv = userprofile["inventory items"]
  a = ""

  if not userprofile["inventory items"] == {}:
    
    for key, value in userprofile["inventory items"].items():
      a = a+key+" x"+str(value)+"\n"
      
  else:
    a = "RIP you don't have anything here"

  embedVar = discord.Embed()
  
  if "Spammybot grinder badge <:grinderbadge:927075568351051786>" in userinv:
    embedVar.add_field(name=ctx.author.name+"<:grinderbadge:927075568351051786>'s inventory", value="\n"+a, inline=False)

  else:
    embedVar.add_field(name=ctx.author.name+"'s inventory", value="\n"+a, inline=False)
    
  await ctx.send(embed = embedVar)

@bot.command()
async def set_setting(ctx, *args):
  user = str(ctx.author.id)

  ae(user, ctx.message.guild.id)

  #0948029844354: {"levelpoints":0, "settings":{"spam_rate":1, "ping":"False"}, "inventory items":{}}

  user = ctx.author.id

  splitted = [char for char in args] #splitt

  userprofile = db[str(user)]
  
  userlevel = userprofile["levelpoints"]
  usersettings = userprofile["settings"]
  userinv = userprofile["inventory items"]
  serverid = userprofile["serverid"]

  spam_rate = usersettings["spam_rate"] #int
  ping = usersettings["ping"] #stor

  #ping False
  #spam_rate 5

  #db[user] = {"levelpoints":0, "serverid":ctx.message.guild.id, "settings":{"spam_rate":1, "ping":"True"}, "inventory items":{}, "last_message":time.time()}

  if str(user) in db:
    #settings

    want_to_set_var_as = splitted[len(splitted)-1]

  if len(splitted) != 3 and len(splitted) != 2:
    await ctx.send("The format is `s-set_setting [thing] [what you want it to set as]`")

  else:
    
    if len(splitted) == 3:
      thingtoset = splitted[0] +" "+ splitted[1]

    else: #lensplitted == 2:
      thingtoset = splitted[0]

    if thingtoset == "spam rate":
      if want_to_set_var_as.isdigit():
          
        if int(want_to_set_var_as) >= 1 and int(want_to_set_var_as) <= 10:
          
          resetprofileas = db[user] = {"levelpoints":userlevel, "serverid":serverid, "settings":{"spam_rate":want_to_set_var_as, "ping":ping}, "inventory items":userinv}

          db[str(user)] = resetprofileas

          await ctx.send("I've set your `"+thingtoset+"` setting as `"+want_to_set_var_as+"`.")

        else: 
          await ctx.send("The spam rate setting is supposed to have it's rate set at 1 to 10, 1 being the fastest and 10 being the slowest")

      else:
        await ctx.send("So I'm supposed to put your spam rate to "+want_to_set_var_as+". Very funny ok now gimme a positive digit please") 

    elif thingtoset == "ping":
      if want_to_set_var_as == "True" or want_to_set_var_as == "False":

        resetprofileas = db[user] = {"levelpoints":userlevel, "serverid":serverid, "settings":{"spam_rate":spam_rate, "ping":want_to_set_var_as}, "inventory items":userinv}

        db[str(user)] = resetprofileas

        if want_to_set_var_as == "True":
          await ctx.send("I've set your `"+thingtoset+"` setting as `"+want_to_set_var_as+"`<:onswitch:912417826093027401>.")

        elif want_to_set_var_as == "False":
          await ctx.send("I've set your `"+thingtoset+"` setting as `"+want_to_set_var_as+"` <:offswitch:912417865863426089>.")

      else:
        await ctx.send("Put `True/False` in your argument please (so basically like `s-set_setting ping True`)")

    else:

      await ctx.send("Oi what setting are you setting :/")


@bot.command()
async def resetall(ctx):
  if str(ctx.author.id) == os.environ['myid']:
    db.clear()
    await ctx.send("Done! ☑️ I reset the whole database lmfao")
  else:
    await ctx.send("🤔 this is not for you 🤔")
      

@bot.command()
async def work(ctx):
  user = str(ctx.author.id)
  ae(user, ctx.message.guild.id)

  a = random.randint(1,100)

  userprofile = db[user]
  userprofile["levelpoints"] += a

  embedVar = discord.Embed()
  embedVar.add_field(name=random.choice(workjob), value="And you got "+str(a)+" <:levelpoint:908896856573104138>!", inline=False)

  if a <= 20:
    embedVar.set_footer(text = "You should probably work harder though, considering you only got "+str(a))

  await ctx.send(embed = embedVar)

@bot.command()
async def resetprofile(ctx):
  user = str(ctx.author.id)
  ae(user, ctx.message.guild.id)

  embedVar = discord.Embed()
  embedVar.add_field(name = "🤔 Are you sure?", value ="This action is irreversible- do you want to delete your profile? React with ✅ if you are sure\nThis message will become inactive after 10 seconds")

  msg = await ctx.send(embed = embedVar)

  await msg.add_reaction('\N{WHITE HEAVY CHECK MARK}')
  await msg.add_reaction('\N{CROSS MARK}')

  def check(reaction, u):
    return u == ctx.author and str(reaction.emoji) in ['✅', '❌']

  try:
    reaction, u = await bot.wait_for('reaction_add', timeout=10.0, check=check)

    if reaction.emoji == "✅":
      del db[user]
        
      await msg.edit(content="Profile cleared.")

    elif reaction.emoji == "❌":
      await msg.edit(content="Action canceled.")

  except asyncio.TimeoutError:
    await ctx.send("You didn't click anything :/")


@bot.command()
async def fish(ctx):
  user = str(ctx.author.id)
  ae(user, ctx.message.guild.id)

  fish, cost = random.choice(list(fishlist.items()))

  userprofile = db[str(user)]
  
  userlevel = userprofile["levelpoints"]
  usersettings = userprofile["settings"]
  newuserinv = userprofile["inventory items"]
  serverid = userprofile["serverid"]

  spam_rate = usersettings["spam_rate"] #int
  ping = usersettings["ping"]

  if fish in newuserinv:
    newuserinv[fish] = newuserinv[fish]+1

  else:
    newuserinv[fish] = 1

  embedVar = discord.Embed()
  embedVar.add_field(name=ctx.author.name+"'s fishing trip", value="You caught a "+fish+", worth "+str(cost)+" <:levelpoint:908896856573104138>", inline=False)

  if fish in rip_you:
    embedVar.set_footer(text = "RIP 💀")

  await ctx.send(embed = embedVar)

  if "fishing pole" in newuserinv and random.randint(1,2) == 1:
    collectableitem = random.choice(rarecollectables)
                                    
    embedVar = discord.Embed()
    embedVar.add_field(name = "And~", value = "You also found.. a "+collectableitem, inline = False)

    await ctx.send(embed = embedVar)

    if collectableitem in newuserinv:
      newuserinv[collectableitem] = newuserinv[collectableitem]+1

    else:
      newuserinv[collectableitem] = 1

@bot.command()
async def sell(ctx, *args):

  user = str(ctx.author.id)
  ae(user, ctx.message.guild.id)
  
  item = " ".join(args[:])
  
  listitem = item.split()

  howmanythings = int(listitem[-1])
  #how many fish = 2

  listitem.pop()
  
  whattosell = ' '.join(listitem)
  print(whattosell)

  user = ctx.author.id

  userprofile = db[str(user)]
  
  usersettings = userprofile["settings"]
  newuserinv = userprofile["inventory items"]

  ping = usersettings["ping"]

  if whattosell.lower() in newuserinv:
    if whattosell.lower() in sellable:
      if newuserinv[whattosell] >= howmanythings: #prob
        if newuserinv[whattosell] == 1:
          del newuserinv[whattosell]
          userprofile["levelpoints"] += fishlist[whattosell]

        else:
          if newuserinv[whattosell] == howmanythings:
            del newuserinv[whattosell]
            userprofile["levelpoints"] += fishlist[whattosell] * howmanythings
          else:
            newuserinv[whattosell] += -howmanythings
            userprofile["levelpoints"] += fishlist[whattosell]*howmanythings
      
        await ctx.send("You sold "+str(howmanythings)+" "+whattosell+"s for "+str(fishlist[whattosell])+" <:levelpoint:908896856573104138>")

      else:
        if ping == "False":
          await ctx.send("You only have "+str(newuserinv[whattosell])+" of those")

        elif ping == "True":
          await ctx.send(ctx.author.mention+", "+"You only have "+str(newuserinv[whattosell])+" of those")
          
    else:
      if ping == "False":
        await ctx.send(whattosell+" is not sellable")

      elif ping == "True":
        await ctx.send(ctx.author.mention+", "+whattosell+" is not sellable")

  else:
    await ctx.send("You don't even have that??")




######################

#simple stuff
@bot.command()
async def roll(ctx, item):

  if item == "infinity":
    await ctx.send("Stawp")
    time.sleep(1)
    await ctx.send("also stop trolling I know what you're up to and I will now stalk you for the rest of the night just like Duolingo when you don't finish a spanish lesson")
    time.sleep(0.5)

  if item.isdigit():
    dicesides = int(item)

    if item == "":
      await ctx.send("Look, the format should be `s-roll [number of sides] `.")

    else:

      if dicesides == 0:
        await ctx.send("*And then the world explodes*")

      elif dicesides < 0:
        await ctx.send("What the heck...?")

      elif dicesides > 0:

        rollednumber = random.randint(1,dicesides)
        luckypercent = round(rollednumber/dicesides*100, 2)
  
        embedVar = discord.Embed()
        embedVar.add_field(name = "You roll a "+str(dicesides)+" sided dice", value ="And get a "+str(rollednumber))
        embedVar.set_footer(text="You are "+str(luckypercent)+"% lucky!")

        await ctx.send(embed = embedVar)

  else:
    await ctx.send("`"+item+"` is not a valid number")

@bot.command()
async def binary(ctx, item):
  if item.isdigit():
    
    a = binary(int(item))
    await ctx.send(a)

  else:
    await ctx.send("Don't try to break me :(")

@bot.command()
async def shop(ctx):
  user = ctx.author.id
  ae(str(user), ctx.message.guild.id)

  userprofile = db[str(user)]
  lvlpts = userprofile["levelpoints"]
  
  e = discord.Embed(title = "Spammybot Shop", description="You have: "+str(lvlpts)+" <:levelpoint:908896856573104138>", color=0x008200)
  
  e.add_field(name = "Nothing", value = "Waste your money on this amazing nothing!!1!\nCost: `5`\nId: `nothing`", inline = False)
  
  e.add_field(name = "Fishing pole", value = "Gives you better luck when fishing for collectables\nCost: `500`\nId: `fp`", inline = False)

  e.add_field(name = "Spammer role", value = "Gives you a special grinding badge\nCost: `6998`\nId: `sr`", inline = False)
  e.set_footer(text="Have a good day")
  #add_more
  #checklist:
  #sr has a pbrlem

  await ctx.send(embed = e)

@bot.command()
async def hehe(ctx):
  user = ctx.author.id
  if user == 838458143121604639:
    ae(str(user), ctx.message.guild.id)
    userprofile = db[str(user)]
    newuserinv = userprofile["inventory items"]

    userprofile["levelpoints"] += 1000
    await ctx.send("haha done")
  else:
    await ctx.send("rip ur not a dev")
    
@bot.command(pass_context = True)
async def buy(ctx, item, am):
  amount = int(am)
  user = ctx.author.id
  ae(str(user), ctx.message.guild.id)
  
  userprofile = db[str(user)]
  newuserinv = userprofile["inventory items"]
  
  if str(amount).isdigit():
    if userprofile["levelpoints"] > cost[item]*amount:
      
      if item.lower() == "sr":
        userprofile["levelpoints"] += -cost[item]
        if "Spammybot grinder badge <:grinderbadge:927075568351051786>" in newuserinv:
          newuserinv["Spammybot grinder badge <:grinderbadge:927075568351051786>"] = newuserinv["Spammybot grinder <:grinderbadge:927075568351051786>"]+amount
        else:
          newuserinv["Spammybot grinder badge <:grinderbadge:927075568351051786>"] = amount

        await ctx.send("You purchased "+str(amount)+" `grinder's badge`, wowowowow. Thanks for your purchase :D Also, thank you for using Spammybot")
        
      elif item.lower() == "fp":
        userprofile["levelpoints"] += -cost[item]
        if "fishing pole" in newuserinv:
          newuserinv["fishing pole"] = newuserinv["fishing pole"]+amount
        else:
          newuserinv["fishing pole"] = amount

        await ctx.send("You purchased "+str(amount)+" `fishing pole`. Thanks for your purchase :D")

      elif item.lower() == "nothing":
        userprofile["levelpoints"] += -5
        await ctx.send("Congrats, you bought `nothing` for some <:levelpoint:908896856573104138> and wasted your time, good job")
        
      else:
        await ctx.send("That isn't even in the shop what are you doing lmao")
    else:
      await ctx.send("That costs `"+str(cost[item])+"` <:levelpoint:908896856573104138> but you only have `"+str(userprofile["levelpoints"])+"` <:levelpoint:908896856573104138>")
  else:
    await ctx.send("`"+amount+"` is not a digit")

@bot.command()
async def ping(ctx, item, ping):

  if ping.isdigit():

    pingtimes = int(ping)

    if pingtimes >= 20:

      if "@eucatastrophe" in item.lower().split():
        await ctx.send("Nah")

      else:
        embedVar = discord.Embed()
        embedVar.add_field(name = "Holup", value ="That's a lot of pings! Are you sure you want to do that? React with ✅ if you do\nThis message will become inactive after 10 seconds")

        msg = await ctx.send(embed = embedVar)

        await msg.add_reaction('\N{WHITE HEAVY CHECK MARK}')
        await msg.add_reaction('\N{CROSS MARK}')

        def check(reaction, user):
          return user == ctx.author and str(reaction.emoji) in ['✅', '❌']

        try:
          reaction, user = await bot.wait_for('reaction_add', timeout=10.0, check=check)

          if reaction.emoji == "✅":
            for i in range(pingtimes):
              await ctx.send(item)
              await asyncio.sleep(1)

          elif reaction.emoji == "❌":
            await msg.edit(content="Action canceled.")

        except asyncio.TimeoutError:
          await ctx.send(content="Ok guess you don't wanna ping them after all...or you are REALLY slow at clicking")

    #elif len(splitted) != 3:
      #await ctx.send("The format is `s-ping [user] [number of times]`.")

    else:
      for i in range(pingtimes):
        await ctx.send(item)
        await asyncio.sleep(1)

  else:
    await ctx.send("`"+ping+"` is not a number")

@bot.command()
async def dice(ctx, d=1):

  if not d or d == 1:
    rollednumber = random.randint(1,6)
    diceunicode = unicodeemojidice[str(rollednumber)]

    embedVar=discord.Embed()
    embedVar.add_field(name="You rolled a standard 6 sided die...", value="...And got a "+str(rollednumber)+" "+diceunicode, inline=False)

  elif d > 500:
    embedVar = discord.Embed()
    embedVar.add_field(name = "That's more than you need, don't you think..?", value = "Hey "+ctx.author.name+", do you really need "+str(d)+" die????\nIf I try to render that many die, I'll break. So yeah, cut down on the die, please~")

  else:
    stringofdice = ""
    for i in range(d):
      rollednumber = random.randint(1,6)
      stringofdice += unicodeemojidice[str(rollednumber)] + " "

      embedVar=discord.Embed()
      embedVar.add_field(name="You rolled "+str(d)+" standard 6 sided die...", value="...And got: \n"+stringofdice, inline=False)

  await ctx.send(embed = embedVar)

@bot.command()
async def rr(ctx, item):
  if "@" not in splitt(item):
    embedVar = discord.Embed()
    embedVar.add_field(name = ctx.author.name+" sent you a GIF!", value="Surprise!", inline=False)
    #rickrolllinks = ["https://c.tenor.com/UnA0tbTf0DMAAAAd/flushed-rickroll.gif", "https://c.tenor.com/jS57nL77MNgAAAAd/spongebob-rick-astley.gif", "https://c.tenor.com/LIJVfqGBMVUAAAAd/rickroll-meme.gif", "https://c.tenor.com/AaJj7EJzzdAAAAAd/challenge-find-out-when-this-gif-ends.gif"]
    randomnum = random.randint(1,4)
    if  randomnum == 1:
      embedVar.set_image(url = "https://c.tenor.com/UnA0tbTf0DMAAAAd/flushed-rickroll.gif")
    elif randomnum == 2:
      embedVar.set_image(url = "https://c.tenor.com/jS57nL77MNgAAAAd/spongebob-rick-astley.gif")
    elif randomnum == 3:
      embedVar.set_image(url = "https://c.tenor.com/LIJVfqGBMVUAAAAd/rickroll-meme.gif")
    elif randomnum == 4:
      embedVar.set_image(url = "https://c.tenor.com/AaJj7EJzzdAAAAAd/challenge-find-out-when-this-gif-ends.gif")
    await ctx.message.delete()
    await ctx.send("<@!"+item+">", embed = embedVar)

  else:
    await ctx.send("Pls use user id")

#NEVERGONNAGIVE U UP
#NEVERGONNALET U OWN
#NEVERGONNA RUN AROUN
#AND DESERT YOU
#NEVER GONNA MAKE U CRY
#NEVER GONNA SAYYYY GOODBYE
#NEVER GONNA TELL A LIE
#AND HURT YOU

@bot.command()
async def fdance(ctx):
  embedVar = discord.Embed()
  embedVar.add_field(name = "Fortnight dance", value="memes be like", inline=False)

  randomnum = random.randint(1,3)
  if  randomnum == 1:
    embedVar.set_image(url = "https://c.tenor.com/96Bv_LHB0uAAAAAM/oof-fortnite.gif")
  elif randomnum == 2:
    embedVar.set_image(url = "https://c.tenor.com/vJ0y5eoKpgQAAAAM/among-us-dance.gif")
  elif randomnum == 3:
    embedVar.set_image(url = "https://c.tenor.com/woog9FdsHDYAAAAC/duck-dance.gif")
    
  await ctx.send(embed = embedVar)

@bot.command()
async def giveup(ctx):
  embedVar = discord.Embed()
  embedVar.add_field(name = ctx.author.name+" gives up.", value = "Oof.", inline = False)
  embedVar.set_image(url = "https://cdn.discordapp.com/attachments/895115732805877770/902419672362782740/rick-roll.gif")
  await ctx.send(embed = embedVar)

@bot.command()
async def taketheL(ctx, *args):
  stuff = " ".join(args[:])
  if stuff == "Leshui":
    await ctx.send("No 😏")
  
  else:
    embedVar = discord.Embed()
    embedVar.add_field(name = "TAKE THE L", value = stuff+" takes the L", inline = False)
    embedVar.set_image(url = "https://c.tenor.com/An47sSGJoKQAAAAi/take-the-rob-rob.gif")
    
    if stuff == "Leon":
      await ctx.send("Lol yes get rekt", embed = embedVar)
    else:
      await ctx.send(embed = embedVar)

@bot.command()
async def startcolorchange(ctx):
  #member = ctx.message.author
  #await ctx.add_roles(member, "TESTING")

  keepchanging = True

  await ctx.send("Started the color changing on the TESTING role.\nIf you don't have the TESTING role, ask an admin to give it to you! (Will fix command later)")

  while keepchanging == True:
    role = discord.utils.get(ctx.guild.roles, name='TESTING')
    await role.edit(colour=discord.Colour.random())
    await asyncio.sleep(5)
  
  await ctx.send("Stopped changing the color of the TESTING role")

@bot.command()
async def stopcolorchange(ctx):
  keepchanging = False

@bot.command()
async def no_u(ctx):
  await ctx.send("<:annoyingfinger:914716930328367104>")
  await ctx.send(file=discord.File("confusion.png"))

@bot.command()
async def createembed(ctx, *args):
  ae(str(ctx.author.id), ctx.message.guild.id)
  
  userprofile = db[str(ctx.author.id)]
  
  usersettings = userprofile["settings"]
  ping = usersettings["ping"] #stor
  
  splitted = [char for char in args]
  
  e = discord.Embed()
  e.add_field(name=splitted[0], value=splitted[1], inline=False)
  await ctx.message.delete()
  await ctx.send(embed = e)



@bot.command()
async def status(ctx, *args):
  e = " ".join(args[:])
  listofe = e.split()

  what = listofe[-1]
  #online = blah

  listofe.pop()
  #e.pop?
  statuswords = ' '.join(listofe)

  if what.lower() == "game":
    await bot.change_presence(status=discord.Status.online, activity=discord.Game(statuswords))

  elif what.lower() == "song":
    await bot.change_presence(status=discord.Status.online, activity=discord.Activity(type=discord.ActivityType.listening, name=statuswords))

  elif what.lower() == "watch" or what.lower() == "show":
    await bot.change_presence(status=discord.Status.online, activity=discord.Activity(type=discord.ActivityType.watching, name=statuswords))

  elif what.lower() == "stream":

    await bot.change_presence(activity=discord.Streaming(name=statuswords, url="https://twitch.tv/youvebeentrolled"))
    
  await ctx.send("Right now I should be doing: "+what+"\nThe words that show up: "+statuswords)

@bot.command(aliases=['leaderb', 'leaderboard'])
async def lb(ctx):
  sorted = lbsort()
  
  i = 1
  string = ""
  
  for key in sorted.keys():
    username = bot.get_user(key) #get username
    if username is None: # Maybe the user isn't cached?
        username = await bot.fetch_user(key)
      
    string += "> {} -- {}<:levelpoint:908896856573104138>\n".format(username,sorted[key])
    i += 1
    if i == 11:
      break

  e = discord.Embed()
  e.add_field(name = "**｡❅\*⋆⍋ Top 10 Leaderboard ⍋⋆\*❅｡**\n\n", value = string, inline = False)
  await ctx.send(embed = e)

@bot.command()
async def viewbadge(ctx):

  user = ctx.author.id
  ae(str(user), ctx.message.guild.id)
  
  userprofile = db[str(user)]
  
  newuserinv = userprofile["inventory items"]

  if "Spammybot grinder badge <:grinderbadge:927075568351051786>" in newuserinv:
    file = discord.File("sb.png")
    await ctx.send("Nice badge :ok_hand:",file=file)
  else:
    await ctx.send("You don't have that lol, you can buy it in the shop")

@bot.command()
async def kick(ctx, user=None):
  if user:
    print("yeet this is where you kick ")
  else:
    await ctx.send("Please tag a user")
    
keep_alive.keep_alive()
bot.run(TOKEN)
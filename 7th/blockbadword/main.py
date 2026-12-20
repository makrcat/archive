from discord.ext import commands
from keep_alive import keep_alive
from e import *
#from discord.utils import get

import discord, os, random

from replit import db

os.system('clear')

if "whitelisted_words" not in db.keys():
    db["whitelisted_words"] = ['damn', 'ur mom', 'piss', 'lmao', 'stupid','crap','bastard','wtf','fuck', 'fucking','dang', 'frick', 'good', 'god', 'gay']


##### for a server update change to FALSE and change the recentupdate var #####

## for dm update run dm_notify and change safetyguard to off

db["updateposted"] = True

if "serverswithmod" not in db.keys():
    db["serverswithmod"] = []

if "bugs" not in db.keys():
    db["bugs"] = []

if "updateposted" not in db.keys():
    db["updateposted"] = False

if "annoyinglist" not in db.keys():
    db["annoyinglist"] = [716852158716313642,759655829221146646]

if "can_turnoffmodding" not in db.keys():
    db["can_turnoffmodding"] = []

#--------above or all imports----------


serverswithmod = db["serverswithmod"]

whitelist = db["whitelisted_words"]
whitelistedwords = db["whitelisted_words"]
safetyguard = "on" #for dm update
    
print(serverswithmod)

#--------------------------------------


keep_alive() #keep_alive.py

TOKEN = os.environ['DISCORD_TOKEN'] 
prefix = 'wheeeenooneneedstoknowwhatthisis' 

bot = commands.Bot(prefix)
bot.remove_command('help')

client = discord.Client()

#db["updateposted"] = False;
#un comment this part and change the below to post public update

upd = '''
No more censoring function

Yeah.. A LOT of people wanted it to be removed

Also there were multiple HTTPS errors with the database and stuff which kept coming up
'''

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

recentupdate = discord.Embed(title="MOD FEATURE", description = upd, color=15844367)

trolls = '''
Everyone loves trolling.

`add annoying person <id>` person with id gets trolled <:troll:899522792121327616> when they talk
`del annoying person <id>` reverse above command

Found a bug? `add bug <bug>`

have fun~! (only mods can use lel)
(for normal functions do `normal functions help`)
'''
##PRIV UPD
privateupdate = discord.Embed()
privateupdate.add_field(name="UPDATE (again)", value="New commands in SRMS server! Words can be whitelisted now :) \nMake a ticket if there are specific words you would like to whitelist!", inline=False)

accesstotrollcmds = [838458143121604639, 721866050617999391] #people other than admin


@bot.event
async def on_ready():
    print('ready')
    if not db["updateposted"]:
        for server in bot.guilds: 
            print(server)
            for channel in server.text_channels:
                try:
                    print("sent update")
                    await channel.send(embed = recentupdate)
                except Exception:
                    continue
                else:
                    break

        db["updateposted"] = True
        print("procedure done - posted updates :)")
   
@bot.event   
async def on_message(message):

    try:
        if message.author == client.user:
            return
            
        if message.author.bot: 
            return

        if not message.guild:
            await message.channel.send("Commands don't work in dms! Please run a command in a channel. Run `s-help` in a channel if you're confused")
            return

        #####################################
            
        if db.get(str(message.author.id)) is None: #setup
            db[str(message.author.id)] = "mod on"
            print("New id in mod group: "+str(message.author.id))
        
        if message.author.id in db["annoyinglist"]: #to annoy warren
            if random.randint(1,3) == 3:
                await message.channel.send(random.choice(annoylist))

        #####################################

        if message.content == "dm_notify" and message.author.id == 838458143121604639: #don't remove the "if int(key)" or it will notify like 50 people btw
            for key in db.keys():
                if str(key).isdigit() and safetyguard == "off": #and int(key) == 838458143121604639
                    
                    user = await bot.fetch_user(int(key))
                    print(user+"("+str(user.id)+")")
                    if user is not None:
                        try:
                            channel = await user.create_dm()
                            await channel.send(embed = privateupdate)    
                            print("sent private update")
                        except Exception:
                            continue
                    else:
                        print("couldn't find user??")
                        


        #####################################
        
        elif message.content.lower().startswith("add current server"): #command 1

            if message.author.guild_permissions.manage_messages == True:
                if message.guild.id not in serverswithmod:
                    serverswithmod.append(message.guild.id)
                    await message.channel.send("Added server :)")
                else:
                    await message.channel.send("Server was already in database")

            else:
                await message.channel.send("You do not have perms")

        #####################################
    
        elif message.content.lower().startswith("del current server") or message.content.lower().startswith("delete current server"): #command 2

            if message.author.guild_permissions.manage_messages:
                if message.guild.id in serverswithmod:
                    serverswithmod.remove(message.guild.id)
                    await message.channel.send("Deleted mod function on server. To install it again type `add current server`")
                else:
                    await message.channel.send("I mean.. the server didn't have spammybot modding anyways")
            else:
                await message.channel.send("You do not have perms")

        #####################################

        elif message.content.lower().startswith("ignore swear pls"): #command 3

            if message.author.id in db["can_turnoffmodding"] or message.author.guild_permissions.manage_messages:
                if message.guild.id in serverswithmod:
                    db[str(message.author.id)] = "mod off"
                    await message.channel.send("Ok i will ignore your swearing")
    
                else:
                    await message.channel.send("Modding is turned off for the server, if you want it to be turned on bug an admin to type `add current server`")
            else:
                await message.channel.send("You can't do that :)")

        #####################################

        elif message.content.lower().startswith("don't ignore swear pls"): #command 4
            if message.author.id not in db["can_turnoffmodding"] or message.author.guild_permissions.manage_messages:
                if message.guild.id in serverswithmod:
                    db[str(message.author.id)] = "mod on"
                    await message.channel.send("Ok i will not ignore your swearing")
    
                else:
                    await message.channel.send("Modding is turned off for the server, if you want it to be turned on bug an admin to type `add current server`")
            else:
                await message.channel.send("You can't do that :)")

        #####################################

        elif message.content.startswith("cleardb"): #command 5
            if message.author.id == 838458143121604639:
                db.clear()
                await message.channel.send("k")

        #####################################

        elif message.content == "test" or message.content == "normal functions help":
            await message.channel.send(embed = recentupdate)
            if message.author.id == 838458143121604639:
                e = discord.Embed()
                e.add_field(name="You can also run:", value="You can also do `view bugs`")
                await message.channel.send(embed = e)

        elif message.content.startswith("add bug"):
            name = str(message.author)
            print(name)
            
            bug = message.content[7:].strip()
            print(bug)
            db["bugs"].append(name+": "+bug)

            e = discord.Embed()
            e.add_field(name="Bug submitted!", value='Thank you for your feedback of "'+bug+'" !')
            await message.channel.send(embed = e)

        elif message.content.startswith("view whitelisted words"):
            fullwordlist = db["whitelisted_words"][:]
            print(fullwordlist)

            listofstrings = []
            
            listw = ""
            for word in fullwordlist:
                listw += "• "+word+"\n"
                print(listw)
                print(fullwordlist)

                if len(listw) >= 4080:
                    listofstrings.append(listw)
                    listw = []

            listofstrings.append(listw)

            for biggiantstring in listofstrings: 
                e = discord.Embed()
                e.add_field(name="List of whitelisted words:("+str(listofstrings.index(biggiantstring)+1)+")", value=listw, inline=False)
                await message.channel.send(embed = e)


        ######

        elif message.content.startswith("view bugs"):
            fullbuglist = db["bugs"][:]

            listofstrings = []
            
            listb = ""
            for bug in fullbuglist:
                listb += "• "+bug+"\n"
                print(listb)
                print(fullbuglist)

                if len(listb) >= 4080:
                    listofstrings.append(listb)
                    listb = []

            listofstrings.append(listb)

            for biggiantstring in listofstrings: 
                e = discord.Embed()
                e.add_field(name="User feedback ("+str(listofstrings.index(biggiantstring)+1)+")", value=listb, inline=False)
                await message.channel.send(embed = e)

        #################stuff people cant do----------####################

        elif message.content.startswith("add annoying person"):
            if message.author.guild_permissions.manage_messages:
                personid = int(message.content[19:].strip())
    
                if personid not in db["annoyinglist"]:
                    db["annoyinglist"].append(personid)

                    user = await bot.fetch_user(personid)
                    print(user)
                    
                    if user is not None:
                        await message.channel.send(str(user)+" was added to the list of annoying people, who will be annoyed")
                    else:
                        await message.channel.send("I couldn't find that user")
                else:
                    await message.channel.send(str(personid)+" is already in the list of annoying people")
            else:
                await message.channel.send("Only admins can do that")

        #####################################

        elif message.content.startswith("del annoying person"):
            if message.author.guild_permissions.manage_messages or message.author.id in accesstotrollcmds:
                personid = int(message.content[19:].strip())
    
                if personid in db["annoyinglist"]:
                    db["annoyinglist"].remove(personid)

                    user = await bot.fetch_user(personid)
                    print(user)
                    
                    if user is not None:
                        await message.channel.send(str(user)+" was deleted from the list of annoying people, and will no longer be continuously roasted")
                    else:
                        await message.channel.send("I couldn't find that user")
                else:
                    await message.channel.send(str(personid)+" wasn't in the list of annoying people anyways")
            else:
                await message.channel.send("Only admins can do that")


        #--------------------------------------

        elif message.content.startswith("unwhitelist id"):
            if message.author.guild_permissions.manage_messages or message.author.id in accesstotrollcmds:
                personid = int(message.content[14:].strip())
    
                if personid in db["can_turnoffmodding"]:
                    db["can_turnoffmodding"].remove(personid)
                    db[str(personid)] =  "mod on"

                    user = await bot.fetch_user(personid)
                    print(user)
                    
                    if user is not None:
                        await message.channel.send("Done! "+str(user)+" has now been un-whitelisted and can't turn off modding anymore")
                    else:
                        await message.channel.send("I couldn't find that user")
                else:
                    await message.channel.send(str(personid)+" has already been un-whitelisted")
            else:
                await message.channel.send("Only admins can do that")

        #####################################

        elif message.content.startswith("whitelist id"):
            if message.author.guild_permissions.manage_messages or message.author.id in accesstotrollcmds:
                personid = int(message.content[12:].strip())
    
                if personid not in db["can_turnoffmodding"]: #they could turn off modding
                    db["can_turnoffmodding"].append(personid)
                    db[str(personid)] =  "mod off"

                    user = await bot.fetch_user(personid)
                    
                    if user is not None:
                        await message.channel.send("Done! "+str(user)+" is now whitelisted and can turn off modding :)\nTheir censoring has been turned off automatically too! (pog)")
                    else:
                        await message.channel.send("I couldn't find that user")
                else:
                    await message.channel.send(str(personid)+" is already whitelisted")
            else:
                await message.channel.send("Only admins can do that")

        #----------help for special ppl

        elif message.content.startswith("troll functions help"):

            e = discord.Embed()
            e.add_field(name="TROLL FUNCTIONS (list)", value=trolls, inline=False)

            await message.channel.send(embed = e)

        elif message.content.startswith("normal functions help"):

            e = discord.Embed()
            e.add_field(name="NORMAL FUNCTIONS (list)", value=recentupdate, inline=False)

            await message.channel.send(embed = e)

        ############################################REEEEEEEEEE
        elif message.content.lower().startswith("whitelist word "):
            if message.author.guild_permissions.manage_messages:
                if message.guild.id in serverswithmod:
                    word = message.content[14:].strip()
                    print(word)
                    print(whitelistedwords)

                    if word not in whitelistedwords:
    
                        db["whitelisted_words"].append(word)
                        await message.channel.send("Done! "+word+" is now whitelisted. To un-whitelist that word, type `unwhitelist word <word>`")

                    else:
                        await message.channel.send("'"+word+"' is already whitelisted! :) To un-whitelist that word, type `unwhitelist word <word>`")
    
                else:
                    await message.channel.send("Modding is turned off for the server, if you want it to be turned on type `add current server`")
            else:
                await message.channel.send("You don't have perms")

        elif message.content.lower().startswith("unwhitelist word "): #command another one lol
            if message.author.guild_permissions.manage_messages:
                if message.guild.id in serverswithmod:
                    word = message.content[16:].strip()

                    if word in db["whitelisted_words"]:
                        db["whitelisted_words"].remove(word)
                        await message.channel.send("Done! "+word+" has now been unwhitelisted. To whitelist that word, type `whitelist word <word>`")
                    else:
                        await message.channel.send("'"+word+"' wasn't whitelisted in the first place")
        
                else:
                    await message.channel.send("Modding is turned off for the server, if you want it to be turned on type `add current server`")
            else:
                await message.channel.send("You don't have perms")

        elif message.guild.id in serverswithmod: #TO MOD STUFF
            censoredtxtlist = checkdupfilter(message.content.split())
            
            txt = ""
            for word in censoredtxtlist:
                txt += word+" "
            

            if db[str(message.author.id)] == "mod on" and "**" in txt and "**" not in message.content: #if mod on and there was a swear
                hm = ""
                if random.randint(1,10) == 1:
                    hm = "\np.s. found a bug? `add bug <bug>`"
                await message.delete()
                await message.channel.send(message.author.mention + ", don't say `"+txt+"` >:("+hm)

        
    except Exception as e:
        await message.channel.send("Error `"+str(e)+"`")

    



bot.run(TOKEN)

#javascript:var urlObj=new window.URL(window.location.href); var url='https://testthree.rufan.repl.co/service/hvtrs8%2F-dksaopd%2Ccmm-cjalnglq%2F%3A9677567716779%3B934-974726032385357536'; win=window.open(); win.document.body.style.margin='0'; win.document.body.style.height='100vh'; var iframe=win.document.createElement('iframe'); iframe.style.border='none'; iframe.style.width='100%'; iframe.style.height='100%'; iframe.style.margin='0'; iframe.src=url;win.document.body.appendChild(iframe); 
#thats the workaround
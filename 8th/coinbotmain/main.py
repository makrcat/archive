from discord.ext import commands
import discord, os, random, time, keep_alive, asyncio
from discord.utils import get
import time

from stuff import *    
from discord.ext import tasks
import pickledb
from keep_alive import keep_alive
#--------above or all imports----------
keep_alive() #keep_alive.py
os.system('clear')


TOKEN = os.environ['DISCORD_TOKEN'] 


prefix = 'c-' 

bot = commands.Bot(prefix, intents = discord.Intents.all())
bot.remove_command('help')

client = discord.Client()
@bot.event
async def on_ready():
    os.system('clear')
    print('ready')

    
@bot.event   
async def on_message(message):
    if message.author == client.user:
        return
        
    if message.author.bot: 
        
        return
    blacklist = [895115942202327061, 923317180571975710,  894757059638210590, 895515420373692436, 923750644043640902, 898585641250598942, 923107890364047420, 895542590584291338, 933081906386464868, 934651818384973914, 934896170747166730] 
    if message.channel.id == 965754140707938314:
        role = discord.utils.get(message.guild.roles, name="announcement")

        if role in message.author.roles:
            await message.author.remove_roles(role)
    if message.channel.id in blacklist:
        await bot.process_commands(message)
        return
    db  = pickledb.load('database.db', False)
    
    if message.content.startswith('c-'):
        pass
    else:   
        if db.exists(str(message.author.id)+'timeout'):
            await bot.process_commands(message)
            return
        if db.exists(str(message.author.id)):
            currenttickets = db.get(str(message.author.id))
            if db.exists(str(message.author.id)+'boost'):
                db.set(str(message.author.id), round(random.randint(0, 5)*db.get(str(message.author.id)+'boost'))+currenttickets)
                
            else:
                db.set(str(message.author.id), random.randint(0, 5)+currenttickets)
            db.set(str(message.author.id)+'timeout', 10)    
        else: 
            db.set(str(message.author.id), random.randint(0, 5))
        db.dump()
    await bot.process_commands(message)

@tasks.loop(seconds = 1)
async def timeoutUpdate():
    db  = pickledb.load('database.db', False)
    olist = db.getall()
    list = []
    for item in olist:
        list.append(item)
    for key in list:
        if 'timeout' in key:
            timeout = db.get(key)
            if timeout == 1:
                if 'lvlb' in key or 'cb' in key:
                    
                    server = await bot.fetch_guild(894755475147599914)
                    user = await server.fetch_member(key.split("*")[0])
                    channel = await bot.fetch_channel(933487727884779560)
                    role = discord.utils.get(server.roles,id=902748447352967190)
                    if role in user.roles and 'lvlb' in key:
                        await user.remove_roles(role)
                        print("removed"+str(user))
                        await channel.send(user.mention + ", your level boost has been expired! Buy more with `c-buy lvlb`!")
                        db.rem(key)
                    elif 'cb' in key and db.exists(str(user.id)+'*cbtimeout'):
                        db.rem(key)
                        db.rem(key.split("*")[0]+'boost')
                    
                else:
                    db.rem(key)
            else:
                db.set(key, timeout-1)
    db.dump()

timeoutUpdate.start()


@bot.command()
async def bal(ctx):
    
    db  = pickledb.load('database.db', False)
    
    if db.exists(str(ctx.author.id)): 
        await ctx.send('You have '+str(db.get(str(ctx.author.id))) + ' :tickets:') 
    else:
        await ctx.reply("You have no tickets! Send some messages to get started!")     
@bot.command()
async def shop(ctx):

    db  = pickledb.load('database.db', False)
    
    if db.exists(str(ctx.author.id)):
        tickets = db.get(str(ctx.author.id))
        
    else:
        tickets = 'You have no tickets!'      
                        
    e = discord.Embed(title='SHOP', description='Buy stuff here with tickets! You have: '+str(tickets)+' :tickets:', color=16705372)

    e.add_field(name='Arcane Level boost (8 hours)', value='40% level boost (Arcane) - 200 tickets `c-buy lvlb`', inline=False)
    e.add_field(name='Ticket boost (8 hours)', value='25% coin boost (this bot) - 100 tickets `c-buy cb`', inline=False)
    e.add_field(name='Raffle Ticket', value='For prizes during events - 400 tickets `c-buy ticket`', inline=False)
    e.add_field(name='Announcement', value='Access to post one message in the community announcement channel - 250 tickets `c-buy announcer`', inline=False)
    e.set_footer(text='More coming soon')
    await ctx.send(embed = e)

shop = {'lvlb':200, 'cb':100, 'ticket':400, 'silver': 300, 'pl': 400, 'bs': 500, 'plog': '400', 'face': 690, 'announcer': 250}
fullthing = {'lvlb':'Arcane Level Boost', 'cb':'Coin Boost', 'ticket':'Raffle Ticket', 'silver': 'The @sliver role', 'pl': 'The @pale lilac role', 'plog': 'The  @POG LOG 🪵 role', 'face': 'The @( ͡° ͜ʖ ͡°) role', 'announcer': 'Access to post one message in the community announcement channel'}

@bot.command(pass_context=True)
async def buy(ctx, *args):
    item = " ".join(args[:])
        
    db = pickledb.load('database.db', False)
    
    if db.exists(str(ctx.author.id)):
        
        tickets = int(db.get(str(ctx.author.id)))
        print(tickets)

        if item in shop and item:
            if tickets >= shop[item]:
                currenttickets = db.get(str(ctx.author.id))
                db.set(str(ctx.author.id), currenttickets-shop[item])
                db.dump()
                if item == 'lvlb':
                    role = discord.utils.get(ctx.guild.roles,name="Level Boost")
                    db.set(str(ctx.author.id)+'*lvlbtimeout', 28800)
                    db.dump()
                    
                    await ctx.author.add_roles(role)
                elif item == 'cb':
                    db.set(str(ctx.author.id)+'boost', 1.25)
                    db.set(str(ctx.author.id)+'*cbtimeout', 28800)
                    db.dump()
                    
                elif item == 'ticket':
                    currentEntries = db.get("raffleticketentries")
                    currentEntries.append(ctx.author.id)
                    db.set("raffleticketentries", currentEntries)
                    db.dump()
                elif item == 'announcer':
                    role = discord.utils.get(ctx.guild.roles, name='announcement')
                    await ctx.author.add_roles(role)
                    
                e = discord.Embed()
                e.add_field(name='You bought a `'+fullthing[item]+'`', value='Thank you for your purchase!', inline=False)
                await ctx.send(embed = e)
                
            else:
                await ctx.reply("That "+fullthing[item]+" costs "+str(shop[item])+", but you only have "+str(tickets))

        else:
            await ctx.reply("That item doesn't exist in the shop!")
            
    else:
        await ctx.reply('You have no tickets')
    
@bot.command()
async def slot(ctx, amount):
    db = pickledb.load('database.db', False)
    try:
        amount = int(amount)
        
    except:
        return await ctx.reply("Please enter a number")
        
    tickets = db.get(str(ctx.author.id))
    
    if int(amount)> tickets:
        return await ctx.reply("You can't slot more tickets than you have!")
    if int(amount)<10:
        return await ctx.reply("Minimum slot is 10")
    
    chances = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3]
    
    do = random.choice(chances)
    user = str(ctx.author.id)

    db.set(user, tickets-round(amount))
    db.dump()
    
    if do == 0:
        wonBack = 0
        db.set(user, tickets-amount)
        db.dump()
        
    elif do == 1:
        diff = round(int(amount)*0.25)
        wonBack = round(int(amount))-diff
        db.set(user, tickets-diff)
        db.dump()
        
    elif do == 2:
        wonBack = round(int(amount)*2)
        db.set(user, tickets+(wonBack-amount))
        db.dump()

    elif do == 3:
        wonBack = round(int(amount)*3)
        db.set(user, tickets+(wonBack-amount))
        db.dump()

    else:
        wonBack = do
        db.set(user, tickets+wonBack)
        db.dump()

        
    await ctx.reply("You spent **" + str(amount) + "** tickets and won back **"+str(wonBack)+"** tickets!\nYou now have "+str(db.get(str(ctx.author.id)))+' :tickets:')
  
@bot.command()
@commands.has_permissions(administrator=True)
async def modbal(ctx, user: discord.Member, operator, val: int):
    db = pickledb.load('database.db', False)
    if not db.exists(str(user.id)):
        return await ctx.reply('User does not exists')
    if operator == '+':
        current = db.get(str(user.id))
        db.set(str(user.id), current + val)
    elif operator == '-':
        current = db.get(str(user.id))
        db.set(str(user.id), current - val)
    else:
        return await ctx.reply('Usage is `c-modbal <user> <operator: +/-> <value>`')
    db.dump()
    await ctx.reply('Done!')

  
@bot.command(aliases=['lb', 'leaderb'])
async def leaderboard(ctx):
    await ctx.trigger_typing() #STOP DELETING THIS ALREADY it looks gud also it tells the user that the bot is doing stuff
    userid = ctx.author.id
    sorted = lb()
    i = 1
    string = ""
    
    for key in sorted.keys():
        username = bot.get_user(key)
        if username is None:
            username = await bot.fetch_user(key)
      
        string += str(i)+". {} **--** {} :tickets:\n".format(username,sorted[key])
        i += 1
        if i == 11:
            break

    print(get(bot.get_all_members(), id=userid)) #this is for getting name and tag, keep this here if we need to use it sometime
    new_d = sortedfull()
    
    myt = new_d[str(userid)]
    #key,value is userid,myt
    u = 1
    
    for i in new_d:
        key = i
        value = new_d[i]

        if key == str(userid):
            res = u
            break
        else:
            u = u+1
        

    e = discord.Embed(title = "LEADERBOARD (top 10)", description = "__Your position: **"+str(res)+"**__\n> "+string, color = 16705372)
    if res == 1:
        e.set_thumbnail(url="https://i.ibb.co/XbtVgTG/Screenshot-2022-01-20-8-40-12-PM.png")
    if res == 2:
        e.set_thumbnail(url="https://i.ibb.co/tYNMjxv/Screenshot-2022-01-20-8-40-18-PM.png")
    if res == 3:
        e.set_thumbnail(url="https://i.ibb.co/gtb1Whn/Screenshot-2022-01-20-8-40-25-PM.png")
        
    await ctx.send(embed = e)
    

@bot.command()
@commands.has_permissions(administrator=True)
async def resetbooster(ctx):
    server = await bot.fetch_guild(894755475147599914)
    print(server.name)
    channel = await bot.fetch_channel(933487727884779560)
    role = discord.utils.get(server.roles,id=902748447352967190)
    for guild in bot.guilds:
        for user in guild.members:
            if role in user.roles:
                await user.remove_roles(role)
                print("removed "+str(user))
                await channel.send("removed "+str(user))
    await channel.send("**Cleared boosters!**")
    
@bot.command()
@commands.has_permissions(administrator=True)
async def raffle(ctx, *args):
    #await ctx.send("Sorry, this command is quite broken")
    try:
        get=args[0]
    except:
        return await ctx.reply("Please provide a description")
    db = pickledb.load('database.db', False)
    entries = db.get('raffleticketentries')
    try:
        winner = random.choice(entries)
    except:
        return await ctx.send("There are no raffle tickets")
    e = discord.Embed(title = 'RAFFLE', description = " ".join(args))
    e.add_field(name = 'Winner', value = 'The winner is... **<@'+str(winner) + '>**!!!', inline=False)
    await ctx.send(embed = e)
    
@bot.command()
async def help(ctx):
    await ctx.reply(embed = chelp())

@bot.command()
async def viewbal(ctx, item):
    db  = pickledb.load('database.db', False)
    
    if item.isdigit():
        if db.exists(str(ctx.author.id)):
            tickets = db.get(item) #the user tickets
            await ctx.reply("They have "+str(tickets)+" :tickets:")
                
        else:
            await ctx.reply("That user doesn't exist on this server, or doesn't have an account yet.")
    else:
        await ctx.send("Please tag a user, using user id.")

@bot.command()
async def game(ctx):

    user_ = await ctx.message.guild.fetch_member(str(ctx.author.id)) #fake snowflake will not work
    if not user_:
        await ctx.send("That's strange...we couldn't find your user...")

    userAvatarUrl = user_.avatar_url
    print(userAvatarUrl)

    user = ctx.author
    db  = pickledb.load('database.db', False)
    tik = db.get(str(ctx.author.id))
    n = get(bot.get_all_members(), id=ctx.author.id)

    if db.exists(str(ctx.author.id)):
    
        embedVar = discord.Embed()
        embedVar.set_author(name=n, icon_url=userAvatarUrl)
        embedVar.add_field(name = 'Game!', value ='Play a game to earn tickets! Picking a game to load...', inline=False)
        time.sleep(1) #why do we ned this idk
        msg = await ctx.send(embed = embedVar)

        games = ['pattern']
        gamereactions = {'pattern':['✅', '❌']}
    
        gametoplay = random.choice(games)
        print(gametoplay)

        def check(reaction, user):
            return user == ctx.author and str(reaction.emoji) in gamereactions[gametoplay]

        try:
            if gametoplay == 'pattern':

                patternlist = gamereactions['pattern']
                patterntoclick = []
                otherlist = ['⬛','⬛','⬛','⬛','⬛']

                for i in range(5):
                    patterntoclick.append(random.choice(patternlist))
                print(patterntoclick)

                embedVar = discord.Embed()
                embedVar.set_author(name=n, icon_url=userAvatarUrl)
                embedVar.add_field(name = 'Game!', value ='Loaded! Game: **pattern**\nYou have 10 seconds to memorize this list of emojis:\n\n'+''.join(patterntoclick))
            
                await msg.edit(embed = embedVar)

                time.sleep(10)

                embedVar = discord.Embed()
                embedVar.set_author(name=n, icon_url=userAvatarUrl)
                embedVar.add_field(name = 'Game!', value ='Now, click the reactions to input that pattern shown!\n\n'+''.join(otherlist)+'\n\n*In addition, please do not spam reactions*')
                await msg.edit(embed = embedVar)

                await msg.add_reaction('\N{WHITE HEAVY CHECK MARK}')
                await msg.add_reaction('\N{CROSS MARK}')

                tic = time.perf_counter()
                
                for i in range(1,6):
                    print("right now we are on the "+str(i)+" emoji")
                    reaction, user = await bot.wait_for('reaction_add', timeout=20.0, check=check)
                
                    if reaction.emoji == patterntoclick[i-1]:
                        otherlist[i-1] = patterntoclick[i-1]
                        i += 1
                        await reaction.remove(user)
                    
                        embedVar = discord.Embed()
                        embedVar.set_author(name=n, icon_url=userAvatarUrl)
                        embedVar.add_field(name = 'Game!', value ='Now, click the reactions to input that pattern shown!\n\n'+''.join(otherlist)+'\n\n*In addition, please do not spam reactions*')
                    
                        await msg.edit(embed = embedVar)

                    else:
                        f = random.randint(10, 30)
                        db.set(str(ctx.author.id), tik-f)
                        db.dump()
                        return await msg.edit(embed = None, content="Oh no! You clicked the wrong emoji! You lost "+str(f)+" :tickets:")

                        if db.get(str(ctx.author.id)) < 0:
                            db.set(str(ctx.author.id), 0)
                            db.dump()
                        
                toc = time.perf_counter()
                spenttime = round(toc-tic)
                print(spenttime)
                
                ticketsget = 14-spenttime 
                if ticketsget < 0:
                    ticketsget = 2

                if db.exists(str(ctx.author.id)+'boost'):
                    db.set(str(ctx.author.id)+'boost', ticketsget*round(random.randint(0, 5)))

                else:
                    db.set(str(ctx.author.id), tik+ticketsget)
                    
                db.dump()

                e = discord.Embed()
                embedVar.set_author(name=n, icon_url=userAvatarUrl)
                e.add_field(name="You won the game!", value="You earned "+str(ticketsget)+" :tickets:")
                return await msg.edit(embed = e)
                
        except asyncio.TimeoutError:
            await msg.reply(content="User timed out on game")
            
    else:
        await ctx.reply("Sorry, you currently don't have a ticket bot account! Make on by typing a message in the correct channels (like ticket bot, or basic chat. Spam channels are blacklisted.)")
    
@bot.command()
async def helpcmd(ctx, command):
    await ctx.send(embed=chelpcmd(command))
try:
    bot.run(TOKEN)
except discord.errors.HTTPException:
    os.system("kill 1")

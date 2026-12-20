from discord.ext import commands
from discord.utils import get
from replit import db
from stuff import *
from functions import *
import discord, random, time, asyncio

class casino_game(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def game(self, ctx):

    user = ctx.author
    userAvatarUrl = user.avatar.url
    print(userAvatarUrl)
    n = get(self.bot.get_all_members(), id=ctx.author.id)
    
    authorid = str(ctx.author.id)
    print(authorid)

    if authorid in db.keys():

      print("FOUND PLAYER")
    
      embedVar = discord.Embed()
      embedVar.set_author(name=n, icon_url=userAvatarUrl)
      embedVar.add_field(name = 'Game!', value ='Play a game to earn tickets! Picking a game to load...', inline=False)
      time.sleep(1)
      
      msg = await ctx.send(embed = embedVar)
      games = ['pattern']
      gamereactions = {'pattern':['✅', '❌']}
      
      gametoplay = random.choice(games)

      def check(reaction, user):
        return user == ctx.author and str(reaction.emoji) in gamereactions[gametoplay]

      try:
        if gametoplay == 'pattern':

          patternlist = gamereactions['pattern']
          patterntoclick = []
          otherlist = ['⬛','⬛','⬛','⬛','⬛']

          for i in range(5):
            patterntoclick.append(random.choice(patternlist))
          print("Generated pattern: ")
          print(patterntoclick)

          embedVar = discord.Embed()
          embedVar.set_author(name=n, icon_url=userAvatarUrl)
          embedVar.add_field(name = 'Game: **pattern**', value ='You have `5` seconds to memorize this list of emojis:\n\n'+''.join(patterntoclick))
      
          await msg.edit(embed = embedVar)

          time.sleep(5)

          embedVar = discord.Embed()
          embedVar.set_author(name=n, icon_url=userAvatarUrl)
          embedVar.add_field(name = 'Game!', value ='Now, click the reactions to input that pattern shown!\n\n'+''.join(otherlist)+'\n\n*In addition, please do not spam reactions*')
          await msg.edit(embed = embedVar)

          await msg.add_reaction('\N{WHITE HEAVY CHECK MARK}')
          await msg.add_reaction('\N{CROSS MARK}')

          tic = time.perf_counter()
          
          for i in range(1,6):
            print("right now we are on the "+str(i)+" emoji")
            reaction, user = await self.bot.wait_for('reaction_add', timeout=20.0, check=check)
        
            if reaction.emoji == patterntoclick[i-1]:
              otherlist[i-1] = patterntoclick[i-1]
              i += 1
              await reaction.remove(user)
          
              embedVar = discord.Embed()
              embedVar.set_author(name=n, icon_url=userAvatarUrl)
              embedVar.add_field(name = 'Game!', value ='Now, click the reactions to input that pattern shown!\n\n'+''.join(otherlist)+'\n\n*In addition, please do not spam reactions*')
          
              await msg.edit(embed = embedVar)

            else:
              a = random.randint(10, 30)
              db[authorid]["balance"] -= a
              e = simpleembed("You clicked the wrong emoji!", "You lost {} breadbucks.".format(a))
              return await msg.edit(embed = e)
                  
          toc = time.perf_counter()
          spenttime = round(toc-tic)
          print(spenttime)
          
          bb = 14-spenttime 
          if bb < 0:
            bb = 2
            
          db[authorid]["balance"] += bb * 5
          db[authorid]["xp"] += round(bb/2) * 5
          
          e = simpleembed("You won the game!", "You earned {} xp and {} breadbucks.".format(bb * 5 , round(bb/2) * 5))
          e.set_author(name=n, icon_url=userAvatarUrl)
          return await msg.edit(embed = e)
                
      except asyncio.TimeoutError:
        await msg.reply(content="User timed out on game")
            
    else:
      await ctx.send("You don't seem to have have a Bread Empire citizenship yet. Type `b-start` to get started!")
      
async def setup(bot):
  await bot.add_cog(casino_game(bot))
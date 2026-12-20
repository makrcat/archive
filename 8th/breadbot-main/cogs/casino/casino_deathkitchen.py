import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random
import asyncio
import time

class casino_deathkitchen(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command(aliases = ["kitchen"]) #commands in category
  async def deathkitchen(self, ctx):
    
    authorid = str(ctx.author.id)
  
    if authorid in db.keys():
      
      cooldown = 6 #10 min
      format = '%Y-%m-%d %H:%M:%S.%f'
      nowtime = datetime.datetime.utcnow()
  
      if "deathkitchen" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["deathkitchen"], format)).total_seconds() >= cooldown:

        board_objects = []
        cut_items = ""
        for i in range(3): #generates random objects into board_objects
          obj = random.choice(list(deathkitchen_safe.keys()))
          while obj in board_objects: obj = random.choice(list(deathkitchen_safe.keys()))
          board_objects.append(obj)
          
        for i in range(3): #generates random objects into board_objects
          obj = random.choice(list(deathkitchen_unsafe.keys()))
          while obj in board_objects: 
            obj = random.choice(list(deathkitchen_unsafe.keys()))
          board_objects.append(obj)

        board_objects = random.sample(board_objects, len(board_objects)) #shuffle. random.shuffle is like weird
        
        board_objects_safety = []
        for obj in board_objects:
          if obj in deathkitchen_safe:
            board_objects_safety.append("🟢")
          else:
            board_objects_safety.append("🔴")

        txt = f'''
        ```{" ".join(board_objects)}\n{" ".join(board_objects_safety)}```
        You've cut these items: {cut_items}'''
        
        e = simpleembed("Cutting board time!", txt)
        #joins all the keys (emojis) in board_objects with a space

        msg = await ctx.send(embed = e)
        numlist = {"1️⃣":1, "2️⃣":2, "3️⃣":3, "4️⃣":4, "5️⃣":5, "6️⃣":6}
        numbers = list(numlist.keys())
        numbers = random.sample(numbers, len(numbers)) 
        #hard coded numbers right now, need better solution

        for n in numbers: await msg.add_reaction(n)

        def check(reaction, u):
          return u == ctx.author and str(reaction.emoji) in numbers

        tic = time.perf_counter()
        
        while board_objects:
          try:
            reaction, u = await self.bot.wait_for('reaction_add', timeout=10.0, check=check)

            print(cut_items)
            matching_food = board_objects[numlist[reaction.emoji] - 1]
            if reaction.emoji in numbers and matching_food not in cut_items:
              clicked_obj_safety = board_objects_safety[numlist[reaction.emoji] - 1]
              
              if clicked_obj_safety == "🟢":
                #await ctx.send("Clicked correct one")
                cut_items += board_objects[numlist[reaction.emoji] - 1]
                #await ctx.send(f'Updated cut_items: {" ".join(cut_items)}')

                txt = f'''
                ```{" ".join(board_objects)}\n{" ".join(board_objects_safety)}```
                You've cut these items: {cut_items}'''
        
                e = simpleembed("Cutting board time!", txt)
                await msg.edit(embed = e)

                if len(cut_items) == 3: #also hard coded ahaha
                  
                  toc = time.perf_counter()
                  spenttime = round(toc-tic)
                  
                  if spenttime >= 50:
                    bb = 2
                    xp = 2
                  else:
                    bb = 50 - spenttime
                    xp = round((50 - spenttime)/2)
                  
                  db[authorid]["balance"] += bb
                  db[authorid]["xp"] += xp
                  await ctx.send(f"You cut the correct dishes, and survived the death kitchen. Here are your rewards: \n```+{bb} breadbucks\n+{xp} xp```")          
                  
                  break
                
              elif clicked_obj_safety == "🔴":
                db[authorid]["balance"] -= 30
                thing = board_objects[numlist[reaction.emoji] - 1]
                await ctx.send(f"You cut the {thing}! You had to pay 30 breadbucks for hospital services")
                break
              
          except asyncio.TimeoutError:
            return await ctx.send("You waited too long and the knife decided to melt (it's made of gallium) :)")
      
        db[authorid]["cooldowns"]["deathkitchen"] = str(datetime.datetime.utcnow())
      else:
        nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["deathkitchen"], format) + datetime.timedelta(seconds = cooldown)
  
        difference = nexttime - datetime.datetime.utcnow()
  
        #print("user on cooldown")
        
        e = simpleembed("You've been running too many risks", "Please wait {} to run this command again.".format(str(difference)))
  
        await ctx.send(embed = e)

    else: #if the user isnt in databse
      e = simpleembed("You don't seem to have have a Bread Empire citizenship yet.", "Type `b-start` to get started!")
      await ctx.send(embed = e)

    updatedatabase()
      

async def setup(bot): 
  await bot.add_cog(casino_deathkitchen(bot))
import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random
import asyncio
import os

class shop_petshop(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command()
  async def petshop(self, ctx):
    authorid = str(ctx.author.id)
  
    if authorid not in db.keys():
      await ctx.send("You don't seem to have a Bread Empire citizenship yet. Type `b-start` to get started!")
      return
      
    petshop_embed = discord.Embed(
      title = "Petshop", 
      description = "Welcome to the petshop, where you can adopt pets! Keep in mind that if you already have a pet, you will be unable to get a different pet unless you return your pet to the shop (a command which might be added in the future).", 
      color = 15844367
    )

    msg = await ctx.send(embed = petshop_embed)
    await msg.add_reaction("⬅️")
    await msg.add_reaction("➡️")
    await msg.add_reaction("✅")

    menu_num = 0
    last_page = len(petshop_data)

    while True:
      
      def check(reaction, u):
        return u == ctx.author and str(reaction.emoji) in ["⬅️", "➡️", "✅"]

      try:
        reaction, u = await self.bot.wait_for('reaction_add', timeout=20.0, check=check)

        await reaction.remove(u)
        
        if reaction.emoji == "➡️":
          if menu_num == last_page:
            menu_num = 1
          else:
            menu_num += 1

        elif reaction.emoji == "⬅️":
          if menu_num == 0 or menu_num == 1: 
            menu_num = last_page
          else:
            menu_num -= 1

        page_zero_indexing = menu_num - 1

        pet_data = petshop_data[page_zero_indexing] #pet_data is a dictionary

        pettype = pet_data["type"]
        petimage = pet_data["image"] #lAter
        petdesc = pet_data["description"]
        petcost = pet_data["cost"]
        petxpreq = pet_data["xp_requirement"]
        petabilities = pet_data["abilities"]

        pet_page = discord.Embed(
          title = pettype,
          description = petdesc,
        )

        pet_page.add_field(
          name = "Cost" ,
          value = petcost,
          inline = True,
        )

        pet_page.add_field(
          name = "XP requirement",
          value = petxpreq,
          inline = True,
        )

        pet_page.add_field(
          name = "Abilities",
          value = petabilities,
          inline = False,
        )
        
        if reaction.emoji == "✅":
          if menu_num == 0:
            await ctx.send("You're not allowed to buy the entire shop")
            
          elif db[authorid]["pets"] != {}:
            await ctx.send("You already have a pet!")

          elif db[authorid]["balance"] < petcost or db[authorid]["xp"] < petxpreq:
            await ctx.send("You don't have enough xp or breadbucks.")

          else:

            user_name = get(self.bot.get_all_members(), id=ctx.author.id) 
            print(user_name) #must be int!!
            add_pet_to_user(authorid, user_name, pet_data)
            
            await ctx.send(
              embed = simpleembed(
                "You've adopted a {}!".format(pettype),
                '''Make sure to do the following: 

1 - Buy enough bread crumb crunch from the shop. Currently, it will autofeed. 
2 - Play with pet at least three times a week. If pet happiness is too low, then the pet might run away!
                
Have fun with your new friend :3''')
            )
            return

        #for b in os.listdir("./"):
        #  print(b)
        pet_page.set_image(url=petimage)
        await msg.edit(embed = pet_page) #no filte atachment like that :()

      except asyncio.TimeoutError:
        break
        return #?
      
      #break if no reaction, or if check reaction

    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(shop_petshop(bot))

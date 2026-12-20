import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

class start(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command() #commands in category
  async def start(self, ctx):
    authorid = str(ctx.author.id)
    if authorid not in db.keys():
  
      db[authorid] = {
        'level':1, 
        'balance':0, 
        'xp': 0, 
        'inventory': {
          'food storage':{
            'White Bread Loaf':20,
          }
        }, 
        'pets': {}, #
        #'jobs': [], #no job at beginning 
        #would be 'jobs':['vet':<daysworked>]
        'cooldowns':{}
      }
      
      print('''Account made! ID: {}'''.format(authorid))
      e = simpleembed("✅ Congrats!", "Welcome to the Bread Empire. Remember to make sure you have food in your inventory, to prevent your acc from expiring! (`b-stats`)")
      await ctx.send(embed = e)
      
    else:
      
      e = simpleembed("❗ You seem to have an account already", "Use `b-stats` to see your stats!")
      #e = simpleembed("❗ You seem to have an account already", "Use `b-help` to explore all possible commands!")
      await ctx.send(embed = e)

    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(start(bot))
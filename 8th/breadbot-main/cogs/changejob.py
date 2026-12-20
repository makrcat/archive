import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random, asyncio

class changejob(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command()
  async def changejob(self, ctx):
    authorid = str(ctx.author.id)
  
    if authorid in db.keys():
      
      jobs = discord.Embed(title="list of jobs", description = "Click a reaction to claim that job! (please wait until reactions load)\nPicking a new job will reset the amount of days you have worked, so if you want to keep your job, ignore this embed.", color=15844367)
  
      for key in jobs_data.keys():
        value = jobs_data[key]
        emoji = value[0]
        desc = value[1]
        starting_salary = value[2]
        jobs.add_field(name="{} {}".format(emoji, key), value="Description: {} \nSalary (starting): {}".format(desc, starting_salary), inline=True)
        
      msg = await ctx.send(embed = jobs)
      #generate a dictionary with {emoji:desc}
      newdataset = {}
      reactionemojis = []
      
      for job, job_data in jobs_data.items():
        emoji = job_data[0]
        newdataset[emoji] = job
        reactionemojis.append(emoji)
        await msg.add_reaction(emoji)
        
      print(newdataset)
      
      def check(reaction, u):
        return u == ctx.author and str(reaction.emoji) in reactionemojis
    
      try:
        reaction, u = await self.bot.wait_for('reaction_add', timeout=10.0, check=check)
        
        if reaction.emoji in reactionemojis: 
          job = newdataset[reaction.emoji]  
          print("USER PICKED JOB {}".format(job))
          
        db[authorid]["job"] = [job, 0] #0 is the days worked
        desc = jobs_data[job][1]
        
        e = simpleembed("Congrats!", '''You've claimed your job as a **{}** {}
        People with this job {}.'''.format(job, reaction.emoji, desc))
        
        await ctx.send(embed = e)
    
      except asyncio.TimeoutError:
        await ctx.send("No reaction was detected.")
  
    else:
      e = simpleembed("You don't seem to have a Bread Empire citizenship yet. Type `b-start` to get started!")
      await ctx.send(embed = e)

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(changejob(bot))

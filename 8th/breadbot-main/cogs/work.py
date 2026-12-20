import discord, datetime
from replit import db
from discord.ext import commands
from stuff import *
from functions import *
import random

class work(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command()
  async def work(self, ctx):
    authorid = str(ctx.author.id)
  
    if authorid in db.keys():
      
      if "job" in db[authorid] and db[authorid]["job"]: #exists and list not empty
        #user:
        #{"job":["vet", 0]} 
        #0 <- times worked
        #more times = a multiplier or something
        cooldown = 6 #hours
  
        nowtime = datetime.datetime.utcnow()
        format = '%Y-%m-%d %H:%M:%S.%f'
        
        #takes the datetime oejbect of the string stored in db
        if "work" not in db[authorid]["cooldowns"] or (nowtime - datetime.datetime.strptime(db[authorid]["cooldowns"]["work"], format)).total_seconds() >= cooldown * 3600:
          
          joblist = db[authorid]["job"]
          jobname = joblist[0]
          timesworked = joblist[1]
          
          emoji = jobs_data[jobname][0]
          starting_salary = jobs_data[jobname][2]
          
          moneyearned = round(starting_salary * (1 + 0.01 * timesworked))
          db[authorid]["balance"] += moneyearned
          
          e = simpleembed("You worked as a {} {}".format(jobname, emoji), "You earned {} Bread Bucks for your service! You now have {} !".format(moneyearned, db[authorid]["balance"]))
          
          if random.randint(1,10) == 1:
            e.set_footer(text = "Tip: to change your job, use `b-changejob` !")
            
          await ctx.send(embed = e)
          db[authorid]["cooldowns"]["work"] = str(datetime.datetime.utcnow())
  
        else:
          nexttime = datetime.datetime.strptime(db[authorid]["cooldowns"]["work"], format) + datetime.timedelta(hours=cooldown)
          difference = nexttime - datetime.datetime.utcnow() 
          e = simpleembed("Your shift is over!", "Please wait {} to run this command again.".format(str(difference)))
          await ctx.send(embed = e)
  
      else:  
        e = simpleembed("You don't have a job yet", "Use `b-changejob` to change your job!") 
        await ctx.send(embed = e)
      
    else:
      e = simpleembed("You don't seem to have a Bread Empire citizenship yet. Type `b-start` to get started!")
      await ctx.send(embed = e)
    
    updatedatabase()

async def setup(bot): #first person didnt include async asdlgkjsdl
  await bot.add_cog(work(bot))

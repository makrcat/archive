from discord.ext import commands
from replit import db
import time, random
from stuff import *
from functions import *

class casino_lottery(commands.Cog): #Category
  def __init__(self, bot):
    self.bot = bot

  @commands.command(aliases=["slots"]) #commands in category ☄️ look this cool emoji :0
  async def lottery(self, ctx, bb = 20):
    emojislists = [
      ["🍋", "🍒", "7️⃣"],
      ["🪸", "🌊", "🐟"],
      ["🪅", "🎉", "🥂"],
      ["🎐", "🌬️", "❄️"],
      ["☄️", "🔥", "❤️‍🔥"]
    ]
    emojis = random.choice(emojislists)
    shuffleemoji = "?"
    authorid = str(ctx.author.id)

    if authorid in db.keys():

      if db[authorid]["balance"] >= bb:
        db[authorid]["balance"] -= bb
        lotterylist = [shuffleemoji, shuffleemoji, shuffleemoji]
        
        e = discord.Embed(
          title = "Slots game",
          description = "You spent {} bread bucks. \nRolling...\n\n```{}```".format(bb, " ".join(lotterylist)),
          color=15844367
        )
        msg = await ctx.send(embed = e)
        time.sleep(1)

        for i in range(3):
          emoji = random.choice(emojis)
          lotterylist[i] = emoji
          
          e = discord.Embed(
            title = "Slots game",
            description = "You spent {} bread bucks. \nRolling...\n\n```{}```".format(bb, " ".join(lotterylist)),
            color=15844367
          )
          
          await msg.edit(embed = e)
          time.sleep(1)

        if lotterylist[0] == lotterylist[1] == lotterylist[2]:
          db[authorid]["balance"] += bb * 3
          message = "You got all matching emojis!! Congrats! You got {} bread bucks.".format(bb*3)
          
        elif lotterylist[0] == lotterylist[1] or lotterylist[1] == lotterylist[2] or lotterylist[2] == lotterylist[0]:
          db[authorid]["balance"] += bb * 2
          message = "You got two matching emojis! You earned {} bread bucks.".format(bb*2)

        else:
          message = "No matching emojis... no bread bucks."
        
        await ctx.send(message)

      else:
        await ctx.send("You don't have enough breadbucks to gamble! You have `{}`, but you need `{}`.".format(db[authorid]["balance"], 20))
    
    else:
      await ctx.send("You don't seem to have a Bread Empire citizenship yet. Type `b-start` to get started!")
    

async def setup(bot): 
  await bot.add_cog(casino_lottery(bot))
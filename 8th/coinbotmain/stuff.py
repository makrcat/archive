import discord
import operator
import pickledb
from discord.utils import get
from collections import OrderedDict

cmds = {"c-bal":"__Usage:__ `c-bal`\n __Function:__ View balance in tickets.",
    "c-shop":"__Usage:__ `c-shop`\n __Function:__ View shop, buy boosts and more!",
    "c-lb":"__Usage:__ `c-lb`\n __Function:__ View leaderboard (top 10), and your current position on it.",
    "c-viewbal":"__Usage:__ `c-viewbal <user>`\n __Function:__ View the balance of another user (with user id)",
    "c-raffle":"__Usage:__ `c-raffle`\n __Function:__ Buy a raffle ticket, and hope you get lucky!",
    "c-slot":"__Usage:__ `c-slots`\n __Function:__ Play with slots... you might get 2x or 3x of your money back!",
    "c-game":"__Usage:__ `c-game`\n __Function:__ Play a fun memory game, to get tickets!! But beware, if you click wrong, tickets get taken away..."}


def chelp():
    embedVar = discord.Embed(title = "Ticket bot help", description="This is a custom bot coded by NitrogenDioxide#2553 and Eucatastophe#6358, for an event. Send messages to earn tickets (in the correct channels)! Collect tickets and get on the leaderboard. Get more raffle tickets so you have a higher chance of being the winner at the monthly event! Tip: boosts and prizes can be bought in the shop.", color=16705372)

    embedVar.add_field(name="All non-dev commands:", value="`c-bal` `c-shop` `c-buy` `c-slot` `c-raffle` `c-lb` `c-viewbal` `c-game`", inline=False)

    embedVar.set_footer(text="More commands may be added soon! Tip: `c-helpcmd <cmd>` for help on a specific command. ")
    
    return embedVar

def chelpcmd(cmd):
    if cmd in cmds:
        e = discord.Embed(title = 'Command Help', description = cmds[cmd])

        return e
        
    else:
        e = discord.Embed(title = 'Command Help')
        e.add_field(name=cmd+" doesn't exist!", value="Please check again.", inline=False)
        return e
        
def lb():
    leaderb = {}
    db  = pickledb.load('database.db', False)

    for i in db.getall():
        key = i
        if "timeout" in key:
            pass
        else:
            
            value = db[i]
            
            leaderb[key] = value
    new_d = dict(sorted(leaderb.items(), key=operator.itemgetter(1), reverse=True)[:10])
    return new_d
    

def sortedfull():
    leaderb = {}
    db  = pickledb.load('database.db', False)

    for i in db.getall():
        key = i
        if "timeout" in key:
            pass
        else:
            value = db[i]
            
            leaderb[key] = value
    new_d = dict(sorted(leaderb.items(), key=operator.itemgetter(1), reverse=True))
    return new_d
import discord
import os
from time import gmtime, strftime
import replit
from replit import db
from blessed import Terminal

from stuff import *

t = Terminal()

client = discord.Client()
moreoption = None

runstart()

while True:
  print(t.purple("🖧 --> Discord message tracker starting!!"))
  print("")
  print("Type "+t.blue("e")+" to continue to the public tracker.")
  print("Type "+t.blue("a")+" to create an account or login.")
  print("You can also type "+t.blue("credits")+" to view credits.")


  moreoption = input("")

  if moreoption.lower().strip() == "e":
    run()

  elif moreoption.lower().strip() == "a":

    #login or create acc? 
    print("Do you want to:")
    print("➡️  "+t.blue("login"))
    print("➡️  "+t.blue("create an account"))

    an = input("")

    if an.lower().strip() == "create an account":
    #create acc: func
      newacc()

    elif an.lower().strip() == "login":
      
      toconnect = login()
      print(toconnect)
      if toconnect == "exitstatus1":
        print("Exit Status 1")
      else:
        run(toconnect)

    else:
      print("🚫  You didn't pick an option.\n")

  elif moreoption.lower().strip() == "credits":
    print("Created over the long weekend by Eucatastrophe#6358")
    print("Also thx Hᴇʟʟғɪʀᴇ#0001 and Whoozy#2388 for helping with debugging/testing")

  elif moreoption.lower().strip() == "del":
    db.clear()
    print("lol")

  else:
    print("🚫  You didn't pick an option.\n")




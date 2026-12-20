import os
import discord
import time as ti

from discord.ext import commands
from time import gmtime, strftime

from replit import db
from blessed import Terminal

t = Terminal()
client = discord.Client()

bot = commands.Bot('e')
bot.remove_command('help')

## CMD 1: AFTER THE LOGIN
## RETURNS ID TO CONNECT

def runstartold():
  
  print("████████████████████████████████████████████████████")
  print("█▄─▄▄▀███▄─▄███─▄▄▄▄███─▄▄▄─███─▄▄─███▄─▄▄▀███▄─▄▄▀█")
  print("██─██─████─████▄▄▄▄─███─███▀███─██─████─▄─▄████─██─█")
  print("▀▄▄▄▄▀▀▀▀▄▄▄▀▀▀▄▄▄▄▄▀▀▀▄▄▄▄▄▀▀▀▄▄▄▄▀▀▀▄▄▀▄▄▀▀▀▄▄▄▄▀▀")

  print("")

  print("█▀▄▀█ █▀▀ █▀ █▀ ▄▀█ █▀▀ █▀▀")
  print("█░▀░█ ██▄ ▄█ ▄█ █▀█ █▄█ ██▄")

  print("")


  print("▀▀█▀▀ █▀▀█ █▀▀█ █▀▀ █─█ █▀▀ █▀▀█ ")
  print("──█── █▄▄▀ █▄▄█ █── █▀▄ █▀▀ █▄▄▀ ")
  print("──▀── ▀─▀▀ ▀──▀ ▀▀▀ ▀─▀ ▀▀▀ ▀─▀▀")

  print("DISCmt")

  print("")

def runstart():


  print("·"+t.pink("▄▄▄▄")+t.orange("  ▪ ")+t.wheat1(" .▄▄ ")+t.lemonchiffon3("·  ▄▄·")+t.lightblue2(" • ▌ ")+t.paleturquoise2("▄ ·. ")+t.plum("▄▄▄▄▄"))
  ti.sleep(0.2)
  print(t.pink("██▪ ██")+t.orange(" ██ ")+t.wheat1("▐█ ▀.")+t.lemonchiffon3(" ▐█ ▌")+t.lightblue2("▪·██")+t.paleturquoise2(" ▐███")+t.plum("▪•██  "))
  ti.sleep(0.2)
  print(t.pink("▐█· ▐█▌")+t.orange("▐█·")+t.wheat1("▄▀▀▀█▄")+t.lemonchiffon3("██ ▄▄")+t.lightblue2("▐█ ▌")+t.paleturquoise2("▐▌▐█·")+t.plum(" ▐█.▪"))
  ti.sleep(0.2)
  print(t.pink("██. ██")+t.orange(" ▐█▌")+t.wheat("▐█▄▪▐█")+t.lemonchiffon3("▐███▌")+t.lightblue2("██ ██▌▐█▌")+t.plum(" ▐█▌·"))
  ti.sleep(0.2)
  print(t.pink("▀▀▀▀▀•")+t.orange(" ▀▀▀")+t.wheat(" ▀▀▀▀ ")+t.lemonchiffon3("·▀▀▀ ")+t.lightblue2("▀▀  █▪▀▀▀")+t.plum(" ▀▀▀ "))
  ti.sleep(0.2)

  print("")
  print("DiscordMessageTracker - DISCmt")
  print("MESSAGE RECIEVER CONSOLE")
  print("")

  input(t.green_reverse("PRESS ENTER TO START"))
  print("")
  

def afterlogin(username, password):

  servers = db[username]["servers"]

  if not servers:
    print("You don't have any servers connected to your account. Please "+t.magenta("add")+" some servers, or "+t.magenta("exit"))

    e = input("")

    while e.strip().lower() == "add":
      print("You may add these servers:")

      all_servers = db["allservers"]

      i = 0
      
      for server in all_servers:
        print(t.magenta(server), end="")
        #print(db["allservers_id"])
        print(" ID "+t.magenta(str(db["allservers_id"][i])))
        i = i + 1

      serverid = input("Please input a server id: ") 

      db[username]["servers"].append(int(serverid))

      print("Added "+t.magenta(""))
      print("to your account. Press enter again to connect")

      input("") #ok i think i found the bug
      return serverid
      #break

  else:
    e = None
    listofserv = []

    print("Would you like to connect to :")

    for serverid in db[username]["servers"]:
      #print(t.magenta(str(serverid)))
      listofserv.append(serverid)

    loopingvar = 0

    for server in listofserv:
      print(str(loopingvar+1),"--> server ",server)

    print("\nPlease pick a server of the ones above.")
    e = input("(Type the number in front- e.g. 1, 2, 3, etc.): ")
    
    while not str(e).isdigit() and listofserv[int(e)]:
      print("Would you like to connect to :")

      for serverid in db[username]["servers"]:
        listofserv.append(serverid)

      loopingvar = 0
      
      for server in listofserv:
        print(t.magenta(str(loopingvar+1))," id ",server)

      e = input("Please pick the server you would like to connect to: ")
    idofinput = listofserv[int(e)-1]
    
    return idofinput
      

  #if servers, then: connect, add
    #connect
    #add -> if exist blah blah

        
## 2 - LOGIN COMMAND
## LOGIN, USE ABOVE TO CONNECT
def login():
  username = input("please enter "+t.magenta("username")+" for replit discord tracker: \n")
  password = input("please enter "+t.magenta("password")+" for replit discord tracker: \n")

  if username not in db or db[username]["password"] != password:
    print("That user doesn't exist, or the password is invalid. Please")
    print(t.magenta("try again"))
    print(t.magenta("exit"))

    e = input("")

    if e.lower().strip() == "exit":
      return "exitstatus1"

    elif e.lower().strip() != "try again":
      print("You didn't type any of the options")
      return "exitstatus1"
      
    while e.lower().strip() == "try again":
      username = input("please enter "+t.magenta("username")+" for replit discord tracker: \n")
      password = input("please enter "+t.magenta("password")+" for replit discord tracker: \n")
      if username not in db:
        print("That user doesn't exist, or the password is incorrect. Please")
        print(t.magenta("try again"))
        print(t.magenta("exit"))

        e = input("")

      if username in db and db[username]["password"] == password:
        print("Logged in!")
        return afterlogin(username, password)

      elif e.lower().strip() == "exit":
        print("bye")
        return "exitstatus1"

    else:
      return "exitstatus1"

  elif db[username]["password"] == password:
    print("--> Login successful!!\nYou have logged in as "+t.blue(username)+".\n")
    return afterlogin(username, password)

##CREATE A NEW ACCOUNT
##
def newacc():
  
  while True:
    username = input("please enter "+t.magenta("username")+" for replit discord tracker: \n")
    password = input("please enter "+t.magenta("password")+" for replit discord tracker: \n")
  
    if username in db: #already have acc
      print("the user "+t.magenta(username)+" already exists in replit discord tracker. Please choose a different username") #back to username... etc

    else:
      db[username] = {"password":password, "servers":[]}
      print("Account created!! Your username is "+t.magenta(username)+", and your password is "+t.magenta(password))
      print("Now you can go login.")

      return


#RUN PUBLIC
def run(id=None):
  #print(id)

  print("⚡ Connecting ...")

  @client.event
  async def on_ready():
    print('All Spammybot servers:\n')
    print('\n'.join(guild.name for guild in client.guilds))
    
    db["allservers"] = []
    db["allservers_id"] = []
    
    for guild in client.guilds:
      db["allservers"].append(guild.name)
      db["allservers_id"].append(guild.id)
    #print(db["allservers"])
    
    #print(client.guilds)
    print("\n✔️  Logged in; listening for messages! \n(If you provided an ID: if the ID isn't valid, we cannot connect to your desired server.)")

  @client.event
  async def on_message(message):
    #print(id)
    user = message.author
    user_id = message.author.id
    message_id = message.id
    content = message.content
    message_channel = message.channel.id
    ch_name = message.channel.name
    guild = message.guild
    guildid = message.guild.id
    #if user.bot:
      #return

    if id == None:

      print("┎┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈>")
  
      print(f"Message {message_id} in "+t.blue(str(guild))+", channel "+t.blue(ch_name)+" at "+t.blue(strftime("%Y-%m-%d %H:%M:%S", gmtime())))
      if content:
        print(f">> "+t.blue(str(user))+" says: "+t.green(content))
      else:
        print(f">> {user}[{user_id}] sends "+t.green("an embed or image"))

      print("┖┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈>")

    elif id == "exitstatus1":
      return "exitstatus1"

    elif id != "exitstatus1":
      #print(guildid)
      #print(id)
      if int(guildid) == int(id):
        print("┎┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈>")
  
        print(f"Message {message_id} in "+t.blue(str(guild))+", channel "+t.blue(ch_name)+" at "+t.blue(strftime("%Y-%m-%d %H:%M:%S", gmtime())))
        if content:
          print(f">> "+t.blue(str(user))+" says: "+t.green(content))
        else:
          print(f">> {user}[{user_id}] sends "+t.green("an embed or image"))

        print("┖┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈>")
      
      #await client.process_commands(message)

  client.run(os.environ['DISCORD_TOKEN'])


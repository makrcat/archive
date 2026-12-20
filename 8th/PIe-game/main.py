import math_pi, time
from osconsolecmds import clearAboveLine
from cool_effects import *
from replit import db

i = 2

difficulty = {
  "easy":2,
  "medium":1,
  "hard":0.5,
}
selectspeed1 = input("Input a difficulty (easy/medium/hard)").lower().strip()
selectspeed = float(difficulty[selectspeed1])

input(makeBold(makeColor("Pi Game","blue"))+makeColor("\n[Press ENTER]\n","reset"))
input("Try to memorize as many digits of pi as possible :) \nAs you keep playing, the "+makeColor("length of pi", "blue")+resetColors()+" will get longer, and the numbers will get faster. \n\nTry to beat your own (and the global) score. Have fun!\n[Press ENTER]")

username = os.environ['REPL_OWNER']

if username not in db.keys():
  db[username] = 0

while True:
  time.sleep(2)
  os.system("clear")
  time.sleep(1)
  
  pi = math_pi.pi(b=i)
  textBlinkSeperate(pi, fancy=True, speed=selectspeed)
  # ascii or not
  
  print(makeBold("Repeat the digits! "), end="")
  userinput = input(makeColor("", "blue"))
  if userinput != str(pi):
    break
  i = i+1
  print(makeColor("Correct!", "green"))
  print(resetColors(), end="")
  time.sleep(1)

  selectspeed = selectspeed * 0.9

print(makeColor("Incorrect","red"))
time.sleep(2)
print(resetColors(), end="")
print("You got everything up to "+str(i)+" digits of pi! ")



if i > db[username]:
  db[username] = i

print("Current score: "+str(i))
print("Your best: "+str(db[username]))
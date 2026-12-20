import os, time

colorlist = {"red":"\u001b[31m", "magenta":"\u001b[35m", "cyan":"\u001b[36m","green":"\033[1;32m", "blue":"\u001b[34;1m", "black":"\u001b[30m","reset":"\u001b[0m"}

def textBlinkSeperate(text, fancy=False, speed=1):
  for letter in list(text):
    if fancy == True:
      try:
        f = open("numbers/"+str(letter)+".txt")
        txt = f.read()
        f.close()
        print(txt)
      except FileNotFoundError:
        f = open("numbers/dot.txt")
        txt = f.read()
        f.close()
        print(txt)
    else:
      print(letter)
    time.sleep(speed)
    os.system("clear")

def makeBold(text):
  return '\033[1m'+text

def makeColor(text, color):
  return colorlist[color]+text

def resetColors():
  return "\u001b[0m"
  
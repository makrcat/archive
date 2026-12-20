from functions import *
import time, os, threading
from replit import db

from pynput import keyboard
from pynput.keyboard import Key

print("Loading..")

def printScores():
  try:
    global db
    a = dict(sorted(db.items(), key=lambda item: item[1])) 
    #sort the chunk
    db = a
  
    i = 0
    for key in db:
      i += 1
      if i > 10:
        break
      value = db[key]
  
      print("-- Scores --\n\r")
      print("{}. {} ({})\r".format(i, value, key))
      print("\nWhoops, just figured out replit db isn't global, so the ranking isn't accurate :( Just comment score below :)")
  except:
    print("There was an error with the database, maybe try signing in")

gameend = False
changexrequestamount = 0
changeyrequestamount = 0
quickdrop = False
formationswitchrequest = False

def getchkeys():
  global changexrequestamount, changeyrequestamount, formationswitchrequest, quickdrop, gameend

  if gameend == True:
    return
  
  def on_key_release(key):
    if key == Key.right:
      print("Right key clicked")
      changexrequestamount = -1
    elif key == Key.left:
      print("Left key clicked")
      changexrequestamount += 1
    elif key == Key.up:
      print("Up key clicked")
      formationswitchrequest = True
    elif key == Key.down:
      print("Down key clicked")
      changeyrequestamount += 1
    elif key == Key.space:
      quickdrop = True
  
  with keyboard.Listener(on_release=on_key_release) as listener:
    listener.join()

def game():
  global changexrequestamount, changeyrequestamount, formationswitchrequest, quickdrop, gameend

  nextformationlist = random.choice(blocks)
  nextformation = random.choice(nextformationlist)
    
  rows_hit = 0
  score = 0
  level = 0
  
  board = []
  addedrows = 3 #idk
  frame = 0
  fps = 30
  blockfallspeed = fps/2

  for i in range(20+addedrows):
    row = []
    for j in range(10):
      row.append(". ")
    board.append(row)
    
  activeblock = Block(0, 0)
  activeblock.x = random.randint(0, len(board[0])-len(activeblock.formation[0]))
    
  while True:
    if gameend == True:
      print("Game Over! \n\n\r")
      printScores()
      #k = keys.getch()
      break
      return #?
      
    frame += 1

    if changexrequestamount < 0 and activeblock.canMoveLeft(board, activeblock.x, activeblock.y, activeblock.formation):
      activeblock.x += changexrequestamount
      changexrequestamount = 0
    elif changexrequestamount < 0:
      changexrequestamount = 0
      
    if changexrequestamount > 0 and activeblock.canMoveRight(board, activeblock.x, activeblock.y, activeblock.formation):
      activeblock.x += changexrequestamount
      changexrequestamount = 0
    elif changexrequestamount > 0:
      changexrequestamount = 0

    if changeyrequestamount != 0 and not hasBlockUnder(board, activeblock.formation, activeblock.x, activeblock.y):
      activeblock.y += 1
      changeyrequestamount = 0

    if formationswitchrequest == True and activeblock.canSwitch(board, activeblock.x, activeblock.y, activeblock.formation):
      activeblock.changeformationdata()
      formationswitchrequest = False

    if quickdrop == True:
      while not hasBlockUnder(board, activeblock.formation, activeblock.x, activeblock.y):
        activeblock.y += 1
      quickdrop = False

    if frame % blockfallspeed == 0: 
      if activeblock.notBottomOfBoard(board) and not hasBlockUnder(board, activeblock.formation, activeblock.x, activeblock.y):
        activeblock.y += 1
        
    if hasBlockUnder(board, activeblock.formation, activeblock.x, activeblock.y):
      permanentlyPaste(board, activeblock.formation, activeblock.x, activeblock.y)
      for row in board:
        a = updateBoardIfFullRow(row, board)
        if a == True:
          rows_hit += 1
          level = rows_hit // 10 #yes
          blockfallspeed = round(blockfallspeed*0.95) #something idk
          score += 10 * level

      score += 10
      #if os.environ["REPL_OWNER"] is not None:#why this no work
        
      try:
        if db[os.environ["REPL_OWNER"]] < score:
          db[os.environ["REPL_OWNER"]] = score

      except: #if not logged in
        pass
    
      activeblock = Block(0, 0)
      activeblock.formationlist = nextformationlist
      activeblock.formation = nextformation
      activeblock.formationid = activeblock.formationlist.index(activeblock.formation) #pleaseee
      activeblock.x = random.randint(0, len(board[0])-len(activeblock.formation[0]))

      nextformationlist = random.choice(blocks)
      nextformation = random.choice(nextformationlist)

    for char in board[addedrows - 1]:
      if char == "▒▒":
        gameend = True
        break
    
    updateBlock(board, activeblock.formation, activeblock.x, activeblock.y)

    deepcopiedformation = []
    for i in range(len(nextformation)):
      deepcopiedformation.append("".join(nextformation[i]))
    
    #print(dict)

    chonk = " ______________________ \r\n"
    for i in range(addedrows, len(board)): 
      if i != len(board):
        chonk += "｜"+"".join(board[i])+"｜" 
        
        if i == addedrows + 0:
          chonk += "   Rows hit: {}".format(rows_hit)
        elif i == addedrows + 1:
          chonk += "   Score: {}".format(score)
        elif i == addedrows + 2:
          chonk += "   Level: {}".format(level)

        elif i == 8:
          chonk += "   -- Next Block --"
        
        elif i >= 10 and 0 <= i - 10 < len(deepcopiedformation):
          chonk += "   {}".format(deepcopiedformation[i - 10])
   
        elif i == 19:
          chonk += "   W - rotate"
        elif i == 20:
          chonk += "   A/D - left/right"
        elif i == 21:
          chonk += "   S - soft drop"
        elif i == 22:
          chonk += "   SPACE - hard drop"
        chonk += "\n\r"
      else:
        chonk += "".join(board[i])

    chonk += " ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾ "
    print(chonk+"\n\r")

    clearBlockArea(board, activeblock.formation, activeblock.x, activeblock.y)
    time.sleep(1/fps)
    os.system("clear")


k = ""
bruh = 0

while k != "d" and k != "p":
  print('''
,--------.,------.,--------.,------. ,--. ,---.   
'--.  .--'|  .---''--.  .--'|  .--. '|  |'   .-'  
   |  |   |  `--,    |  |   |  '--'.'|  |`.  `-.  
   |  |   |  `---.   |  |   |  |\  \ |  |.-'    | 
   `--'   `------'   `--'   `--' '--'`--'`-----'  
                                                  ''')
  print("Welcome to TETRIS -- remade in the Python console!\n\nPress [p] to play, and [d] to see leaderboard")
  print("The game has been somewhat glitchy, which is strange since I didn't edit the code in a few months. :(")
  k = input()

  bruh += 1
  if bruh >= 10:
    print("Just press d or p already. please.")

  if k == "d":
    os.system("clear")
    printScores()
    print("\n\rPress Anything to Continue")
    input()
        
  os.system("clear")

if __name__ =="__main__":
  t1 = threading.Thread(target=game)
  t2 = threading.Thread(target=getchkeys)
  
  t1.start()
  t2.start()
  t1.join()
  t2.join()

import os
import random
from collections import Counter

def clear_console():
    os.system('clear')
mazegensmol = '''111111111111111111111111111111111111111111111111111
200001000010000100001000010000100001000010000100001
200001000010000100001000010000100001000010000100001
200001000010000100001000010000100001000010000100001
200001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
100001000010000100001000010000100001000010000100001
111111111111111111111111111111111111111111111111111
100001000010000100001000010000100001000010000100003
100001000010000100001000010000100001000010000100003
100001000010000100001000010000100001000010000100003
100001000010000100001000010000100001000010000100003
111111111111111111111111111111111111111111111111111'''
clear_console()
#time for a bunch of vars :D
#btw i like what you did here with the numbers very pogchamp
#watched some algorithm and idea videos for this

#Sketch Ideas:

#using functions: maze is carved using a 'mazedrawer' and various procedures, and the system decides which functions to use based on criteria

#functions list:
#turn() mazedrawer turns at 90 degree intervals
#moveForward() mazedrawer moves forward, drawing the maze
#retrace() mazedraw goes back to start a new path elsewhere
#clearbomb() mazedrawer clears walls in vicinity, saving this data into the mazeStorage variable

#using variables: need variables to document where the maze has been, where the maze can go, and the current mazedraw position.

#variables list:
#mazeStorage stores where the maze has been
#mazePosition stores the position of the maze in its current state
#mazeDetection stores whether the maze has cleared a point yet or not

#function invocation
#if mazeDetection is true, instigate retrace()
#if maze Storage is full, end script
#other functions may be instigated on chance

mazeStorage = []
mazePosition = 0
mazeDetection = False
corridorLength = 5
rotation = 90 #makes more sense
mazegen = """4444444444
2111111114
4111111114
4111111114
4111111114
4111111114
4111111114
4111111114
4111111113
4444444444"""
#cell generation
cellist=[]
cellshift=0
cellInterX=47
cellInterY=-4
cellInterY2=0
cellInterX2=0
for i in range(100):
  cellInterX=cellInterX+5
  cellInterY=cellInterY+5
  cellshift=cellshift+5
  cellInterY2=cellInterY+260
  cellInterX2=cellInterX+5
  cellist.append([cellInterX, cellInterY, cellInterX2, cellInterY2])
  cellInterY2=cellInterY-260
  cellInterX2=cellInterX-5
  if cellshift >=50:
    cellshift=0
    cellInterX=cellInterX+210
    cellInterY=cellInterY+210

#setting boundaries
unauthorizednumbers=[]
unauthorizednumbers.append(50)
for i in range(50):
  unauthorizednumbers.append(i)
  unauthorizednumbers.append(2498+(i))
  unauthorizednumbers.append(50*i+(i*2-2))
  unauthorizednumbers.append(50*i+(i*2-52))
for i in range (500):
  unauthorizednumbers.append(2548+i)
  unauthorizednumbers.append(-(i))
mazeTrigger = 0
mazeStorageAlpha = 1
#for i in range(20):
  #testrandom=random.randint(1,109)
  #while testrandom in unauthorizednumbers:
    #testrandom=random.randint(1,109)
  #mazegensmol = mazegensmol[:testrandom] + '9' + mazegensmol[testrandom+1:]

mazeCellNumDoubleList = []  
#REMINDER: ADD 100 CELLS AND MAKE THE BORDERS POINTS ON THE GRID(1'S) EACH CELL WILL HAVE FOUR POINTS THAT WILL MAKE IT UNIQUE, WRITE CODE TO DETERMINE THE PLACEMENT OF EACH UNIQUE CELL WHICH WILL EACH SHARE 2-4 WALLS WITH ANOTHER CELL
# NOTES: IGHT SO HERE, the maze cell num double list has 1 - 2 items, but since one item indicates an unauthorized list number, that doesn't matter since you can't go in that direction. i think
      # UNDER THE CONDITION that there are 2 items in the list, two variables, mazeTrigger1 and mazeTrigger2 get assigned mazeCellNumDoubleList[0] and [1] respectively. (Triggers defined the same way as current trigger; using Counter())
      # UNDER THE CONDITION that the values of both mazeTrigger1 & mazeTrigger2 == 2, only then does the retrace sequence begin
      # idk why notes are here, this is one day into the algo at 11 pm and im tired
      # the RETRACE SEQUENCE starts with list being analyzed so that it can be retraced upon. decision-making for whether a second RETRACE SEQUENCE is to be fired or not is contingent upon this first code, although the code is altered (lazily) in the retraceSteps function !!!!!Note!!!!! retraceSteps is used only for retrace because of the specific way it organizes the definition of 'able and not able to' reroute for that specific cell. It performs the same thing as the moveForward function in a more systematic way, hopefully
      # the RETRACEsTEPS SEQUENCE takes the current potential coords of a cell and maps out which direction to go, starting at a random of 0, 90, 180, or 270 degrees and working its way up (270 resets to 0). Once 4 directions have been tried, then it tells the script to keep running the RETRACE SEQUENCE until an open cell is reached
      # THE FIRST PRIORITY is to get the maze cell num double list together, after that it should be easy, again, hopefully
      #gn,fs
rotation = 270
while len(set(mazeStorage)) < 100:
#The main way of moving forward for the first half of the maze drawing.
#arrows: → ↑ ← ↓ 
  def moveForward():
    global mazePosition
    global mazeStorage
    global mazegensmol
    global rotation
    global mazeDetection
    global mazeStorageAlpha
    global mazeCellNumDoubleList
    mazeCellNumDoubleList = [] 
    mazeCellCount = 0
    mazeCellNum = 0
    mazeTrigger1 = 0
    mazeTrigger2 = 0
    mazeCellCount1 = 0
    mazeCellCount2 = 0
    mazeCounter = 0
    if rotation == 90:
#CLEARS BARRIERS RIGHT
      
#(RIGHT) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      
      mazePosition = mazePosition+57
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(RIGHT)code for detecting if the maze hits the outer wall
      
      if mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-57
#(RIGHT) code for detecting if the maze hits a barrier going right
        
      elif mazeDetection == True:
        mazePosition = mazePosition-57
        retrace()
        mazeDetection = False
#(RIGHT) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        mazeStorageAlpha = 0
        mazePosition = mazePosition
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+52
        mazePosition = mazePosition-(52*4)
        #(RIGHT) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-52

            
    elif rotation == 0:
#CLEAR BARRIERS UP
      
#(UP) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      
      mazePosition = mazePosition+1
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(UP) code for detecting if the maze hits the outer wall
        
      if mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-1
#(UP) code for detecting if the maze hits a barrier going up
        
      elif mazeDetection == True:
        mazePosition = mazePosition-1
        retrace()
        mazeDetection = False
#(UP) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
      
      else:
        mazeStorageAlpha = 0
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+1
        mazePosition = mazePosition-4
#(UP) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-209
        mazePosition = mazePosition-52
        
        
    elif rotation == 270:
#CLEAR BARRIERS LEFT

#(LEFT) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      
      mazePosition = mazePosition+52
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(LEFT) code for detecting if the maze hits the outer wall
      
      if mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-52
#(LEFT) code for detecting if the maze hits a barrier going left
        
      elif mazeDetection == True:
        mazePosition = mazePosition-52
        retrace()
        mazeDetection = False
#(LEFT) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        mazeStorageAlpha = 0
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+52
        mazePosition = mazePosition-(52*4)
#(LEFT) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-52
        mazePosition = mazePosition-5
        
    else:
#CLEAR BARRIERS DOWN

#(DOWN) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      
      mazePosition = mazePosition+261
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(DOWN) code for detecting if the maze hits the outer wall
      
      if mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-261
#(DOWN) code for detecting if the maze hits a barrier going down

      elif mazeDetection == True:
        mazePosition = mazePosition-261
        retrace()
        mazeDetection = False
#(DOWN) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        mazeStorageAlpha = 0
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+1
        mazePosition = mazePosition-4
#(DOWN) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-1

  #ROTATE
  
  def rotate():
    global mazePosition
    global mazegensmol
    global unauthorizednumbers
    global rotation
    if rotation + 90 > 270:
      rotationchoice = random.randint(1,2)
      if rotationchoice == 1:
        rotation = rotation-90
      else:
        rotation = rotation
    elif rotation - 90 < 0:
      rotationchoice = random.randint(1,2,)
      if rotationchoice == 1:
        rotation = rotation+90
      else:
        rotation = rotation
    else:
      rotationchoice = random.randint(1,4)
      if rotationchoice == 1:
        rotation = rotation+90
      elif rotationchoice == 2:
        rotation = rotation-90
      else:
        rotation = rotation
    #RETRACE
  rerouteCount = 0
  def retraceSteps():
    global mazePosition
    global mazeStorage
    global mazegensmol
    global rotation
    global rerouteCount
    global mazeDetection
    global mazeCellNumDoubleList
    mazeCellNumDoubleList = [] 
    mazeCellCount = 0
    mazeCellNum = 0
    mazeTrigger1 = 0
    mazeTrigger2 = 0
    mazeCellCount1 = 0
    mazeCellCount2 = 0
    mazeCounter = 0
    if rotation == 90:
#CLEARS BARRIERS RIGHT
      
#(RIGHT) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      mazePosition = mazePosition+57
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True

      if rerouteCount >= 4:
        retrace()
#(RIGHT)code for detecting if the maze hits the outer wall
      
      elif mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-57
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(RIGHT) code for detecting if the maze hits a barrier going right
        
      elif mazeDetection == True:
        mazePosition = mazePosition-57
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(RIGHT) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        mazePosition = mazePosition
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+52
        mazePosition = mazePosition-(52*4)
        #(RIGHT) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-52

            
    elif rotation == 0:
#CLEAR BARRIERS UP
      
#(UP) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      
      mazePosition = mazePosition+1
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(UP) code for detecting if the maze hits the outer wall
      if rerouteCount >= 4:
        retrace() 
        
      elif mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-1
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(UP) code for detecting if the maze hits a barrier going up
        
      elif mazeDetection == True:
        mazePosition = mazePosition-1
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(UP) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
      
      else:
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+1
        mazePosition = mazePosition-4
#(UP) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-52
        mazePosition = mazePosition-209
        
    elif rotation == 270:
#CLEAR BARRIERS LEFT

#(LEFT) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      mazePosition = mazePosition+52
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(LEFT) code for detecting if the maze hits the outer wall
      if rerouteCount >= 4:
        retrace()
        
      elif mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-52
        rotation = 0
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(LEFT) code for detecting if the maze hits a barrier going left
        
      elif mazeDetection == True:
        mazePosition = mazePosition-52
        rotation = 0
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(LEFT) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+52
        mazePosition = mazePosition-(52*4)
        
#(LEFT) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-52
        mazePosition = mazePosition-5
        
    else:
#CLEAR BARRIERS DOWN

#(DOWN) code for storing the information for how many times the cells the maze is going through are marked in mazeStorage. If it is already listed (twice?), choose a different course of action.
      mazePosition = mazePosition+261
      for sub_list in cellist:
        if mazePosition in sub_list:
          mazeCellNum = cellist.index(sub_list)
          mazeCellNumDoubleList.append(mazeCellNum)
      if len(mazeCellNumDoubleList) == 2:
        mazeCounter = Counter(mazeStorage)
        mazeTrigger1 = mazeCellNumDoubleList[0]
        mazeTrigger2 = mazeCellNumDoubleList[1]
        ##print(" "+str(mazePosition)+", "+str(mazeCellNumDoubleList)+"# of times this cell pops up: "+ str(mazeCounter[mazeTrigger1])+", " + str(mazeCounter[mazeTrigger2]))
        mazeCellCount1 = mazeCounter[mazeTrigger1]
        mazeCellCount2 = mazeCounter[mazeTrigger2]
        if mazeCellCount1 >= 1 and mazeCellCount2 >= 1:
          mazeDetection = True
#(DOWN) code for detecting if the maze hits the outer wall
      if rerouteCount >= 4:
        retrace()
        
      elif mazePosition in unauthorizednumbers:
        mazePosition = mazePosition-261
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(DOWN) code for detecting if the maze hits a barrier going down

      elif mazeDetection == True:
        mazePosition = mazePosition-261
        rotation = rotation + 90
        rerouteCount = rerouteCount + 1
        mazeDetection = False
        retraceSteps()
#(DOWN) code for moving forward. Maze generator always starts one line below the top left corner of the cell.
        
      else:
        for i in range(4):
          mazegensmol = mazegensmol[:mazePosition] + '0' + mazegensmol[mazePosition+1:]
          mazePosition = mazePosition+1
        mazePosition = mazePosition-4
#(DOWN) code for adding the cells visited while moving forward to the mazeStorage. Usually adds two.
        
        for sub_list in cellist:
          if mazePosition in sub_list:
            mazeStorage.append((cellist.index(sub_list)))
        mazePosition = mazePosition-1
  def retrace():
    global rerouteCount
    rerouteCount = 0
    global mazePosition
    global mazeStorage
    global mazegensmol
    global rotation
    global mazeStorageAlpha
    global mazeStoragePSteps
    mazeStorageAlpha = mazeStorageAlpha + 1
    mazeStorageBeta = 0
    mazeStoragePSteps = 0
    mazeStorageBeta = (len(mazeStorage)-1)-mazeStorageAlpha
    mazeStoragePSteps = mazeStorage[mazeStorageBeta]
    mazeStoragePSteps = mazeStoragePSteps
    rotate()
    mazePosition = (cellist[mazeStoragePSteps][0])-52
    ##print("coords: "+str(mazePosition))
    mazegensmol = mazegensmol[:1340] + '1' + mazegensmol[1340+1:]
    rerouteCount = 0
    retraceSteps()
  
  rotate()
  moveForward()
    
#print(mazegensmol)
m = mazegensmol
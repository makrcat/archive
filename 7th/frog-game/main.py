import engineM5 as e, random

startbutton = e.sprite(e.screenW/2-304, e.screenH/2-50, "startbutton.png")
frog = e.sprite(0, 0, "frog.png") 
star = e.sprite(e.screenW/2-25, 75, "star.png")

carcount = 3
carspeed = 3
carlist = []

#adding cars
for i in range(0, carcount):
  carlist.append(e.sprite(e.screenW + random.randint(0,400), e.screenH/2 - 110 + i*100, "car1.png"))

#frog
frog.x = e.screenW/2 - 25
frog.y = e.screenH - 100
frogspeed = 4

#user lives
startinglives = 3
lives = startinglives
points = 0

gamestate = "begin"

livestext = e.text("Lives:"+str(lives), 24, (255,255,255), 25, 530)
pointstext = e.text("Points:"+str(points), 24, (255,255,255), 25, 570)

songplaying = False #########
  
def beginstate():
  e.stopSong() 
  global frog, pointstext, livestext, car, lives, points, gamestate, star, carlist

  #not visible, button not clicked yet
  
  frog.visible = False
  pointstext.visible = False
  livestext.visible = False
  star.visible = False
  
  for thiscar in carlist:
    thiscar.visible = False

  #if user starts game..
  
  if e.mc.spriteClick(startbutton,0):
    lives = startinglives
    points = 0
        
    startbutton.visible = False
    gamestate = "play" #playstate() starts

def playstate():
  global frog, carspeed, carlist, lives, livestext, points, pointstext, star
  global songplaying 

  if songplaying == False:
    e.playSong("song.mp3", 1) 
    songplaying = True #RUSH EEEE

  frog.visible = True
  pointstext.visible = True
  livestext.visible = True
  star.visible = True

  if e.kb.held(e.pygame.K_LEFT) and frog.leftEdge > 0:
    frog.x -= frogspeed

  if e.kb.held(e.pygame.K_RIGHT) and frog.rightEdge < e.screenW:
    frog.x += frogspeed

  if e.kb.held(e.pygame.K_UP) and frog.topEdge > 0:
    frog.y -= frogspeed

  if e.kb.held(e.pygame.K_DOWN) and frog.bottomEdge < e.screenH:
    frog.y += frogspeed

  if frog.collide(star):
    points += 1
    frog.x = e.screenW/2-25
    frog.y = e.screenH-25

  frog.destroy()
  frog = e.sprite(frog.x, frog.y, "frog.png")

  for thiscar in carlist:
    thiscar.visible = True
    
  for thiscar in carlist:
    thiscar.x -= carspeed

    if thiscar.rightEdge < 0:
      thiscar.x = e.screenW + random.randint(0,400)

    if thiscar.collide(frog): #rip
      lives -= 1

      frog.x = e.screenW/2-25
      frog.y = e.screenH-25

    thiscar = e.sprite(thiscar.x, thiscar.y, "car1.png")
    thiscar.destroy()

    livestext.changeText("Lives: "+str(lives))
    pointstext.changeText("Points: "+str(points))

  if lives == 0:
    resetgame()
  
    
def resetgame():
  
  global gamestate, wins, startbutton
  wins = 0
  startbutton.visible = True
  gamestate = "game over"
  

def gameoverstate():

  beginstate()
  

while True:

  if gamestate == "begin":
    beginstate()

  if gamestate == "play":
    playstate()

  if gamestate == "game over":
    gameoverstate()
    

  e.runGame((0, 0, 0))

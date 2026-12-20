import engineM5 as e, random 

startbutton = e.sprite(e.screenW/2-64, e.screenH/2-64, "startbutton.png")
frog = e.sprite(0, 0, "frog.png") 
star = e.sprite(e.screenW/2-16, 16, "star.png")

frog.x = e.screenW/2 - 16
frog.y = e.screenH - 16
frogspeed = 4

truckcount = 3
truckspeed = 3
trucklist = []

for i in range(0, truckcount):
  trucklist.append(e.sprite(e.screenW + random.randint(0,400), e.screenH/2 - 110 + i*100, "truck1.png"))

startinglives = 3
lives = startinglives
points = 0

gamestate = "begin"

livestext = e.text("Lives:"+str(lives), 24, (255,255,255), 25, 530)
pointstext = e.text("Points:"+str(points), 24, (255,255,255), 25, 570)

  
def beginstate():
  global frog, pointstext, livestext, truck, lives, points, gamestate, star, trucklist

  #not visible, button not clicked yet
  
  frog.visible = False
  pointstext.visible = False
  livestext.visible = False
  star.visible = False
  
  for thistruck in trucklist:
    thistruck.visible = False

  #if user starts game..
  
  if e.mc.spriteClick(startbutton,0):
    lives = startinglives
    points = 0
        
    startbutton.visible = False
    gamestate = "play" #playstate() starts

def playstate():
  global frog, truckspeed, trucklist, lives, livestext, points, pointstext, star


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

  for thistruck in trucklist:
    thistruck.visible = True
    
  for thistruck in trucklist:
    thistruck.x -= truckspeed

    if thistruck.rightEdge < 0:
      thistruck.x = e.screenW + random.randint(0,400)

    if thistruck.collide(frog): #rip
      lives -= 1

      frog.x = e.screenW/2-25
      frog.y = e.screenH-25

    thistruck = e.sprite(thistruck.x, thistruck.y, "truck1.png")
    thistruck.destroy()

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

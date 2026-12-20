import engineYOURINITIALSINCAPS as e

gameState = "begin"
speed = 3

obj = e.sprite((e.screenW - 64)/2, (e.screenH - 64)/2, "square.png")
startbutton = e.sprite((e.screenW - 64)/2, (e.screenH - 64)/2, "startbutton.png")

def beginState():
    global gameState
    startbutton.visible = True
    obj.visible = False
    
    if e.mc.spriteClick(startbutton, 0):
        startbutton.visible = False
        obj.visible = True
        gameState = "play"

def playState():
    global gameState
    
    if e.kb.held(e.pygame.K_LEFT) and obj.leftEdge > 0:
        obj.x -= speed

    if e.kb.held(e.pygame.K_RIGHT) and obj.rightEdge < e.screenW:
        obj.x += speed

    if e.kb.held(e.pygame.K_UP) and obj.topEdge > 0:
        obj.y -= speed

    if e.kb.held(e.pygame.K_DOWN) and obj.bottomEdge < e.screenH:
        obj.y += speed

    if e.kb.singlePress(e.pygame.K_ESCAPE):
        gameState = "game over"

def gameOverState():
    global gameState
    gameState = "begin"

while True:

    if gameState == "begin":
        beginState()

    if gameState == "play":
        playState()

    if gameState == "game over":
        gameOverState()
        
    e.runGame((0,0,0))

import engineLF as e
import random

speed = 5 #px per sec

def fetchElementsWithValue(largedict, value):
    v = []
    print(value)
    for k in largedict: #for key
        if value in largedict[k]:
            v.append(largedict[k])

    print(v)
    return v
    
def checkMovement(obj):
    if e.kb.held(e.pygame.K_LEFT) and obj.leftEdge > 0:
        obj.x -= speed

    if e.kb.held(e.pygame.K_RIGHT) and obj.rightEdge < e.screenW:
        obj.x += speed

    if e.kb.held(e.pygame.K_UP) and obj.topEdge > 0:
        obj.y -= speed

    if e.kb.held(e.pygame.K_DOWN) and obj.bottomEdge < e.screenH:
        obj.y += speed

def formatcorrectly(txt):
    if txt >= 0:
        return "+ "+str(txt)
    else:
        return "- "+str(abs(txt))
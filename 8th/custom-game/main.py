import engineLF as e
import itertools
import random
from trash import * #this is functions and basic stuff file

#this is the game logic file

equipped = {}
points = 0
maxnum = 10
framesbeforenewfruit = 150
time = 3600 #millisec?
clock = 0 #for fruit generation
speedrange = 4

t = e.text("Time Left: "+str(time), 40, (255,140,140), 25, e.screenH - 50)
p = e.text("Points: "+str(points), 40, (140,140,255), 25, e.screenH - 90)

upgradetextlist = []

fruitlist = {
    #"fruit": ["fruit.png", "common", pointsgiven, timegiven (sec), maxnum time(sec)]
    "apple":["apple.png", "common", 1, 0, 5], 
    "lollipop":["lollipop.png", "common", 2, 0, 5],
    "candy":["candydefault.png", "common", 3, 0, 3],
    "lemon":["lemon.png", "common", -4, 0, 8],

    "cake":["cake.png", "uncommon", 10, 2, 4],
    "cupcake":["cupcake.png", "uncommon", 5, 5, 5],
    "bomb":["bomb.png", "uncommon", -10, -5, 3],

    "shieldfruit":["shieldfruit.png", "rare", 0, 2, 3],
}

fruits = []

m = e.sprite(0, 0, "sq.png")
m.x = (e.screenW - 50)/2
m.y = (e.screenH - 50)/2

startb = e.sprite(0, 0, "startbutton.png")
startb.x = (e.screenW - 64)/2
startb.y = (e.screenH - 64)/2

gameState = "begin"

def beginState():
    global gameState, points, fruits, upgradetextlist, time
    
    startb.visible = True
    m.visible = False
    points = 0
    upgradetextlist = []
    time = 3600

    for fruit in fruits:
        fruit[0].destroy()
        fruits.remove(fruit)

    for text in upgradetextlist:
        text[0].destroy()
        upgradetextlist.remove(text)

    if e.mc.spriteClick(startb, 0):
        startb.visible = False
        m.visible = True
        gameState = "play"

def playState():
    checkMovement(m)
    
    global fruits, fruitlist, clock, points, maxnum, framesbeforenewfruit, time, speedrange, upgradetextlist, gameState

    if clock == framesbeforenewfruit:
        n = random.randint(1, maxnum)
        print(n/maxnum)
        if (n/maxnum) <= 0.5: # 1 2 3 4 5 
            choice = "common"
        elif (n/maxnum) > 0.5 and (n/maxnum) <= 0.8: # 6 7 8 
            choice = "uncommon"
        elif (n/maxnum) > 0.8 and (n/maxnum) <= 0.9: # 9
            choice = "rare"
        else:
            #I don't have any other category yet so..
            choice = "rare"
        
        chosenfruit = random.choice(fetchElementsWithValue(fruitlist, choice)) #choose random fruit in sliced 4 
        chosenfruitimg = chosenfruit[0]
        randx = random.randint(0, e.screenW-16)
        randy = random.randint(0, e.screenH-16)
        chosenfruitmaxnumtime = chosenfruit[4]
        #fruit added time
        chosenfruitpoints = chosenfruit[2]
        chosenfruittimegiven = chosenfruit[3]

        randxspeed = random.randint(-speedrange,speedrange)
        randyspeed = random.randint(-speedrange,speedrange)

        while randxspeed == 0 and randyspeed == 0:
            randxspeed = random.randint(-speedrange,speedrange)
            randyspeed = random.randint(-speedrange,speedrange)
        
        fruits.append([e.sprite(randx, randy, chosenfruitimg), randxspeed, randyspeed, 0, chosenfruitmaxnumtime, chosenfruitpoints, chosenfruittimegiven]) #append the fruit object along with xspeed yspeed, timer, maxnumounce, and points
        
    
    for fruit in fruits:
        #[e.sprite(), speed x, speed y, 0, 400, pt]
        #UNIT -> MILLISECONS
        
        fruit[0].x += fruit[1] #get the item, add the item's speed
        fruit[0].y += fruit[2]
        #finish speed adding
        
        if fruit[0].x + 16 >= e.screenW or fruit[0].x <= 0: 
            fruit[1] *= -1 
            #fruit[1] *= 1.05 #faster
            #fruit[2] *= 1.05 #faster
        if fruit[0].y + 16 >= e.screenH or fruit[0].y <= 0:
            fruit[2] *= -1
            #fruit[1] *= 1.05 #faster
            #fruit[2] *= 1.05 #faster
           
        if fruit[3] == fruit[4]*100:
            print(fruit[3], fruit[4]*100)
            fruit[0].destroy()
            fruits.remove(fruit)
            print("fruit gone lol")
            
            continue

        if fruit[0].collide(m):
            points += fruit[5]
            time += fruit[6]*100

            e.playSong("wheee.mp3",1)

            if fruit[5] != 0:
                txtstring = formatcorrectly(fruit[5])+" pt"
            else:
                txtstring = ""
            
            if fruit[6] != 0:
                txtstring2 = formatcorrectly(fruit[6])+" sec" #conv back into seconds
            else:
                txtstring2 = ""
                
            text = [e.text(txtstring, 35, (140, 140, 255), fruit[0].x, fruit[0].y), 40]
            text2 = [e.text(txtstring2, 35, (255, 140, 140), fruit[0].x, fruit[0].y+30), 40]
            upgradetextlist.append(text)
            upgradetextlist.append(text2)

            print(fruit[3], fruit[4])
            fruit[0].destroy()
            fruits.remove(fruit)
            print("fruit has been eated :)")

        if fruit in fruits:
            fruit[3] += 1 # (timer)

    for text in upgradetextlist:
        text[1] -= 1
        if text[1] == 0:
            text[0].visible = False
            text[0].destroy()
            upgradetextlist.remove(text)
            #e.textList.remove(text)

    if clock == framesbeforenewfruit:
        clock = 0
    else:
        clock += 1
    
    time -= 1

    if time <= 0:
        gameState = "game over"

def gameOverState():
    global gameState
    gameState = "begin"
    print(gameState + " u lost rip")

while True:

    if gameState == "begin":
        beginState()

    if gameState == "play":
        playState()

    if gameState == "game over":
        gameOverState()

    p.changeText("Points: "+str(points))
    t.changeText("Time Left: "+str(round(time/60, 2))) #time is wrong

    e.runGame((0,0,0))

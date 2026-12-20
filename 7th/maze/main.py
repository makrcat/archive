import pygame, time, os
from replit import db
from maze_gen import m

username = os.environ['REPL_OWNER']
print(username)

pygame.init()
pygame.font.init()

size = [408,408]

mstr = m

speed = 5

maze = []

for row in mstr.split("\n"):
    maze.append([])
    for char in row: 
        maze[-1].append(int(char))

print(maze)
        

screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()

cubeh = size[1]/len(maze)
cubew = size[0]/len(maze[0])

rect = pygame.Rect(25, 25, 8, 8)
mazelist = []

def drawmaze():
    global mazelist, cubeh, cubew
    mazelist = []

    '''x = 0
    y = 0'''
    
    for yCoord, row in enumerate(maze):
        for xCoord, cube in enumerate(row):

            if cube == 1:
                block = pygame.Rect(xCoord*cubew, yCoord*cubeh, cubew, cubeh)  
                pygame.draw.rect(screen, (255, 255, 255), block)
                mazelist.append(block)

            if cube == 2:
                block = pygame.Rect(xCoord*cubew, yCoord*cubeh, cubew, cubeh)  
                pygame.draw.rect(screen, (255, 194, 194), block)

            if cube == 3:
                block = pygame.Rect(xCoord*cubew, yCoord*cubeh, cubew, cubeh)  
                pygame.draw.rect(screen, (215, 255, 194), block)

                
'''                
            else:
                x += cubew
                
            x += cubew

            
        y += cubeh
        x = 0'''

colorvar = (255,0,0)

t1 = time.time()

while True:
    events = pygame.event.get()
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_LEFT]:

        rect.centerx -= speed
        for block in mazelist: 
            if rect.colliderect(block): 
                rect.left = block.right
                        
    if keys[pygame.K_RIGHT]:

        rect.centerx += speed
        for block in mazelist: 
            if rect.colliderect(block): 
                rect.right = block.left
                          
    if keys[pygame.K_UP]:

        rect.centery -= speed
        for block in mazelist: 
            if rect.colliderect(block): 
                rect.top = block.bottom
                            
    if keys[pygame.K_DOWN]:

        rect.centery += speed
        for block in mazelist: 
            if rect.colliderect(block): 
                rect.bottom = block.top
                                
    if rect.right > size[0]:
        rect.right = size[0]

    if rect.left < 0:
        rect.left = 0

    if rect.bottom > size[1]:
        rect.bottom = size[1]

    if rect.top < 0:
        rect.top = 0


        
    '''
    for ev in events:
        if ev.type == pygame.MOUSEBUTTONDOWN:
            colorvar = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
    '''
    
    screen.fill((0,0,0))

    drawmaze()
    pygame.draw.rect(screen, colorvar, rect) 

    pygame.display.flip()
    clock.tick(30)

    if rect.right == size[0]: #nice
        break 

screen.fill((0,0,0))

t2 = time.time()

timetaken = t2 - t1
print(timetaken)

font = pygame.font.Font('Raleway-Regular.ttf', 30)

txt = 'Seconds: '+str(round(timetaken, 2))

if db[username] != "n/a":
    if round(timetaken, 2) < db[username]:
        db[username] = round(timetaken, 2)
else:
    db[username] = round(timetaken, 2)

txt2 = 'Your best: '+str(round(db[username], 2))

#global best

if db["global best"][0] != "n/a":
    if round(timetaken, 2) < db["global best"][0]:
        db["global best"][0] = round(timetaken, 2)
        db["global best"][1] = username
else:
    db["global best"][0] = round(timetaken, 2)
    db["global best"][1] = username

txt3 = 'Global best: (broken)'
#txt3 = 'Global best: '+str(round(db["global best"][0], 2)) 

#txt4 = 'achieved by @' + db["global best"][1]

txt5 = 'Thx @YuanXing for'
txt6 = 'helping code/debug'

txt7 = 'Thx to @WhoozyMocha'
txt8 = 'for the maze_gen.py'
txt9 = ':D'

textsurface = font.render(txt, False, (255, 255, 255))
textsurface2 = font.render(txt2, False, (255, 255, 255))
textsurface3 = font.render(txt3, False, (255, 255, 255))
#textsurface4 = font.render(txt4, False, (255, 255, 255))
textsurface5 = font.render(txt5, False, (255, 255, 255))
textsurface6 = font.render(txt6, False, (255, 255, 255))
textsurface7 = font.render(txt7, False, (255, 255, 255))
textsurface8 = font.render(txt8, False, (255, 255, 255))
textsurface9 = font.render(txt9, False, (255, 255, 255))

screen.fill((0, 0, 0))

screen.blit(textsurface,(size[0]/2-textsurface.get_width()/2, 20))
screen.blit(textsurface2,(size[0]/2-textsurface.get_width()/2, 70)) 
screen.blit(textsurface3,(size[0]/2-textsurface.get_width()/2, 120)) 
#screen.blit(textsurface4,(size[0]/2-textsurface.get_width()/2, 220)) 
screen.blit(textsurface5,(size[0]/2-textsurface.get_width()/2 - 10, 200)) 
screen.blit(textsurface6,(size[0]/2-textsurface.get_width()/2 - 30, 250)) 
screen.blit(textsurface7,(size[0]/2-textsurface.get_width()/2 - 30, 300)) 
screen.blit(textsurface8,(size[0]/2-textsurface.get_width()/2 - 30, 350))
screen.blit(textsurface9,(size[0]/2-textsurface.get_width()/2 - 30, 400)) 

pygame.display.flip()
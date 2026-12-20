import turtle

t = turtle.Turtle()
t.width(width = 1)

imageh = 0
imagew = 0

imagelist = []

with open("image.txt", 'r') as i:
  il = i.readlines()
  for line in il:
    if il.index(line) != len(il) - 1:
      imagelist.append(list(line)[:-1])
    else: 
      imagelist.append(list(line))

imageh = len(imagelist)
imagew = len(imagelist[0])

screen = turtle.Screen()
screen.setup(imageh + 20, imagew + 20)

#t.goto(-w/2,h/2)
t.up()
t.speed("fastest")

for i in range(imageh, 0, -1):
  for j in range(imagew):
    truei = i - imageh/2
    truej = j - imagew/2
    
    #print((imageh - i), j)

    char = imagelist[imageh - i][j]

    t.up()
    t.goto(truej, truei)
    if char == "1":
      t.down()
    t.forward(1)

    #print(char)
    
    #0, 200
    #1, 200
    #2, 200

    #.. 

    #0, 199
    #1, 199
    #2, 199

    #want:
    #- (200 - 200), 0
    #- (200 - 200), 1
    #- (200 - 200), 2

    #- (200 - 199), 0
    #- (200 - 199), 1
    #- (200 - 199), 2

t.up()
t.forward(100)

print("WIDTH {} HEIGHT {}".format(imagew, imageh))

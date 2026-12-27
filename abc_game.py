import pgzrun
from random import randint
from time import time

WIDTH= 500
HEIGHT= 500

a= Actor("letter - a.png")
b= Actor("letter - b.png")
c= Actor("letter - c.png")

letters= []

x= randint(50,450)
y= randint(50,450)
a.pos= x,y
letters.append(a)
x= randint(50,450)
y= randint(50,450)
b.pos= x,y
letters.append(b)
x= randint(50,450)
y= randint(50,450)
c.pos= x,y
letters.append(c)



lines= []
nextletter= 0

starttime= 0
endtime= 0
totaltime= 0

def draw():
    global endtime,totaltime
    #screen.clear()
    screen.fill("#F3F6F4")

    for l in lines:
        screen.draw.line(l[0],l[1],("#0A0C09"))    

    a.draw()
    b.draw()
    c.draw()

    if nextletter > 0 and nextletter <3:
        totaltime= endtime - starttime
        screen.draw.text("Time: " + str(round(totaltime,2)),(250,100),("#8CB31D"),fontsize=20)

def update():
    pass  

def on_mouse_down(pos):
    global nextletter, starttime, endtime, totaltime
    if nextletter < 3:
        if letters[nextletter].collidepoint(pos):  
            if nextletter:
                lines.append((letters[nextletter-1].pos,letters[nextletter].pos)) 
                nextletter+=1
            else:
                lines=[]
                nextletter= 0

pgzrun.go()
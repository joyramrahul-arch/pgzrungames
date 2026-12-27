import pgzrun
from random import randint
from time import time

WIDTH= 500
HEIGHT= 500

#We want to make copies of the same satellites
satellites= []
lines= []
nextsatellite= 0

starttime= 0
endtime= 0
totaltime= 0

totalsatellites= 5

def createsatellites():
    global starttime
    for i in range(0,totalsatellites):
        satellite= Actor("spaceship.png")
        x= randint(0,WIDTH)
        y= randint(0,HEIGHT)
        satellite.pos= x,y
        satellites.append(satellite)
    starttime= time()

def draw():
    global totaltime
    screen.blit("space.png",(0,0))
    number= 1

    for s in satellites:
        screen.draw.text(str(number),(s.pos[0],s.pos[1]))
        s.draw()
        number+= 1

    for l in lines:
        screen.draw.line(l[0],l[0],(228,238,234))

    if nextsatellite < totalsatellites:
        endtime= time()
        totaltime= endtime - starttime
        screen.draw.text(str(round(totaltime,2)),(250,100),fontsize= 20,color=(255,255,255))

def update():
    pass
    #the pass is written to make sure the function isn't empty because we can't skip the update function.

def on_mouse_down(pos):
    global nextsatellite

    if nextsatellite < len(satellites):
        if satellites[nextsatellite].collidepoint(pos):  
            if nextsatellite:
                lines.append((satellites[nextsatellite-1].pos,satellites[nextsatellite].pos)) 
                nextsatellite+=1
            else:
                lines=[]
                nextsatellite= 0
            

pgzrun.go()                
import pygame

HEIGHT= 1000
WIDTH= 1000

def draw():
    screen.fill(255,255,255)
    H= 100
    W= 100
    R= 29
    G= 206
    B= 216
    X1= 500
    Y1= 100
    X2= 300
    Y2= 400
    X3= 700
    Y3= 400
    for a in range(15):
        triangle_points= [(X1,Y1),(X2,Y2),(X3,Y3)]
        pygame.draw.polygon(screen.surface,(R,G,B), triangle_points,3)
        H+= 40
        W+= 60
        R+= 5
        G-= 5
        B-= 5
        X1+= 10
        Y1-= 10
        X2+= 10
        Y2-= 10
        X3+= 10
        Y3-= 10


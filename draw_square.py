HEIGHT= 1000
WIDTH= 1000

def drawing():
    screen.fill("#0F1C38")
    H= 200
    W= 200
    R= 217
    G= 0
    B= 0

    for s in range(15):
        square= Rect(0,0,H,W)
        square.center = 500,500
        screen.draw.rect(square,(R,G,B))
        H+= 30
        W+= 30
        R-= 10
        G+= 15
        B+= 5

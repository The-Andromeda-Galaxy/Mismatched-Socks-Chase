import pgzrun
from random import randint

WIDTH = 650
HEIGHT= 650
TITLE= "Mismatched Sock Game"
CENTER_X = 325
CENTER_Y = 325

score = 0
game_over = False

asock = Actor("asock.png")
bsock = Actor("bsock.png")
asock.pos = 300,300
bsock.pos = 400,400

def draw():
    screen.clear()
    screen.blit("bg.webp", (0,0))
    asock.draw()
    bsock.draw()
    screen.draw.text(f"Score:{score}", color = "#25210C", topleft = (20,10), fontsize = 35)

    if game_over:
        screen.clear()
        screen.blit("ebg.jpg", (0,0))
        screen.draw.text("Game Over!", color = "#90B8DE", fontsize = 50,midtop=(CENTER_X,CENTER_Y+70))
        screen.draw.text(f"Final Score {score}", color = "#90B8DE", fontsize = 50,midtop=(CENTER_X,CENTER_Y+170))
        if score >= 100:
            screen.draw.text("Yay!! You got over 100 points!", color = "#DA92D5", fontsize = 50,midtop=(CENTER_X,CENTER_Y+250))
def place_sock():
    bsock.x = randint(20,600)
    bsock.y = randint(20,600)

def time_up():
    global game_over
    game_over = True

def update():
    global score

    if keyboard.left:
        asock.x = asock.x - 2
    if keyboard.right:
        asock.x = asock.x + 2
    if keyboard.up:
        asock.y = asock.y - 2
    if keyboard.down:
        asock.y = asock.y + 2

    if asock.colliderect(bsock):
        score+=10
        place_sock()

clock.schedule(time_up,30.0)

pgzrun.go()
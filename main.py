# FREEZE CODE BEGIN
import pygame
from pygame.locals import *
# FREEZE CODE END

from math import sin,cos,pi

#---------------------------------------#
# Pygame Configuration                  #
#---------------------------------------#
pygame.init()
WIDTH = 800
HEIGHT = 600
gameWindow = pygame.display.set_mode((WIDTH,HEIGHT))

BLACK=(0,0,0)
WHITE=(255,255,255)
RED=(255,0,0)
BLUE = (100, 100, 255)

#---------------------------------------#
isDead = False
keyDownPressed = False
def redrawGameWindow():
    if storypage <= 3:
        gameWindow.blit(stories[storypage], (0, 0))
        pygame.display.update()
        return
    drawBackground()

    # platforms
    for i in range(len(platformX[level])):
        gameWindow.blit(platform, (platformX[level][i],platformY[level][i]))
    for i in range(len(spikeX[level])):
        gameWindow.blit(spike,(spikeX[level][i],spikeY[level][i]))
    for i in range(totalHeart):
        gameWindow.blit(heartAlive, (heartX[i],20))

    # player
    gameWindow.blit(player, (playerX,playerY))

    #portal
    gameWindow.blit(portal, (550, 100))

    #rocket appearing
    if level >= 3:
        for i in range(len(rocketX[level-3])):
            gameWindow.blit(rocket,(rocketX[level-3][i],rocketY[level-3][i]))

    if level == 4:
        gameWindow.blit(oppKey,(400,400))
    
    if level == 5:
        gameWindow.blit(endscreen, (0,0))

    #Game over screen
    if isDead and totalHeart <1:
       gameWindow.blit(gameOver, (0,0)) 
    pygame.display.update()

    
def drawBackground():
    gameWindow.blit(galaxy1, (galaxy1X,galaxy1Y))
    gameWindow.blit(galaxy2, (galaxy2X,galaxy2Y))    

              
#---------------------------------------#
# main program
#---------------------------------------#
#background property
galaxy1 = pygame.image.load("Space1.png")
galaxy1H = 700
galaxy1X = 0
galaxy1Y = 0
galaxy2 = pygame.image.load("Space2.png")
galaxy2H = 700
galaxy2X = 0
galaxy2Y = -700

#gameover 
gameOver = pygame.image.load("GameOver.png")

#beginning story
stories = [pygame.image.load("story1.png"),
           pygame.image.load("story2.png"),
           pygame.image.load("story3.png"),
           pygame.image.load("story4.png")]
storypage = 0
endscreen = pygame.image.load("congrats.png")
#player property
GRAVITY = 2
RUN_SPEED = 8
JUMP_SPEED = -25

player_right = pygame.image.load("Player1.png")
player_left = pygame.image.load("Player2.png") 

player = player_right
playerW = 30
playerH = 30
playerX = 50
playerY = 200
playerVx = 0
playerVy = 0

#rocket
rocket1 = pygame.image.load("rocket.png")
rocket2 = pygame.image.load("rocket2.png")
rocket = rocket1
rocketX = [[800,800,800],[350,300,250],[0,0]]
rocketY = [[300,250,200],[600,600,600],[0,0]]
speed = 15

portal = pygame.image.load("Portal.png")

# platforms
platform = pygame.image.load("Block.png")
platformX = [[50,104,158,212,266,320,374,428,482,536,100,154,208,300,500,554,550],
             [50,200,240,360],
             [50,100,340,410],
             [50,280,280,400],
             [50,200,130,200,130,300,420],
             [1000]]
platformY = [[550,550,550,550,550,550,550,550,550,550,450,450,450,400,300,300,160],
             [500,450,350,200],
             [400,250,350,200],
             [500,450,250,200],
             [500,450,300,150,300,250,100],
             [1000]]

#spikes
spike = pygame.image.load("spike.png")
spikeFloorX = [-86,0,86,172,258,344,430,516,602,688]
spikeFloorY = [700,700,700,700,700,700,700,700,700,700]
spikeX = [spikeFloorX,
          spikeFloorX+[250],
          spikeFloorX+[85,135,375,445],
          spikeFloorX+[300],
          spikeFloorX+[120],
          [0]
          ]
spikeY = [spikeFloorY,
          spikeFloorY+[450],
          spikeFloorY+[370,220,320,170],
          spikeFloorY+[400],
          spikeFloorY+[500],
          [0]]

# level variable
level = 0

#opposite key sign
oppKey = pygame.image.load("oppositeKeysign.png")
#left & right keys
left_key = pygame.K_LEFT
right_key = pygame.K_RIGHT

#heart variable
totalHeart = 3
heartAlive = pygame.image.load("heartAlive.png")
heartX = [10,50,90]
clock = pygame.time.Clock()
FPS = 30

#sound effects
jumpSound = pygame.mixer.Sound("jump.mp3")
portalSound = pygame.mixer.Sound("Portal.mp3")
deathSound = pygame.mixer.Sound("Death.mp3")

#background music
pygame.mixer.music.load("missionImpossible.mp3")
pygame.mixer.music.set_volume(0.35) 
pygame.mixer.music.play()
#---------------------------------------#



inPlay = True
while inPlay:
    redrawGameWindow()
    clock.tick(FPS)

    pygame.event.clear()
    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE]:
        level = 0
        totalHeart = 3
        isDead = False
        playerX = 50
        playerY = 200


    if keys[pygame.K_ESCAPE]:
        inPlay = False

    if keys[left_key]:
        playerVx = -RUN_SPEED
        player = player_left
    elif keys[right_key]:
        playerVx = RUN_SPEED
        player = player_right
    else:
        playerVx = 0

    if keys[pygame.K_UP] and playerVy == 0:
        playerVy = JUMP_SPEED
        jumpSound.play()

    if keys[pygame.K_DOWN]:
        storypage = storypage + 1   
        redrawGameWindow()  
        keyDownPressed = True   
        pygame.time.delay(700)
    else:
        False
    

    playerX += playerVx
    playerVy += GRAVITY
    playerY += playerVy

    #rocket
    if level >= 3: 
        should_flip = False 
        for i in range(len(rocketX[level-3])):
            if level == 3: 
                rocketX[level-3][i] -= speed
            if rocketX[level-3][i]+100 <= 0 or rocketX[level-3][i] >= WIDTH+100:
                should_flip = True
        if should_flip:
            speed *= -1  
            if speed > 0:
                rocket = rocket1
            else:
                rocket = rocket2

    # rocket collision 
    if level >= 3: 
        for i in range(len(rocketX[level-3])): 
            if playerX + 30 > rocketX[level-3][i] and playerX < rocketX[level-3][i] + 86 and playerY + 48 > rocketY[level-3][i] and playerY < rocketY[level-3][i] + 48:
                playerVy = 0
                playerX = 50
                playerY = 100
                totalHeart = totalHeart - 1
                isDead = True
                deathSound.play()
                break 
    # platform collisions
    for i in range(len(platformX[level])):
      if playerX+54>platformX[level][i] and playerX<platformX[level][i]+54 and playerY+38>platformY[level][i] and playerY<platformY[level][i]+38 and playerVy>0:
        playerY = platformY[level][i]-playerH
        playerVy = 0

    #spike collision
    if totalHeart >= 1:
        for i in range(len(spikeX[level])):
            if playerX+40>spikeX[level][i] and playerX<spikeX[level][i]+106 and playerY+48>spikeY[level][i] and playerY<spikeY[level][i]+48 and playerVy>=0:
                playerVy = 0
                playerX = 50
                playerY = 100
                #playerY = platformY[level][i]-(playerH+48)
                totalHeart = totalHeart-1
                isDead = True
                deathSound.play()
                break
        
    #infinite scrolling
    galaxy1Y = galaxy1Y - playerVy
    galaxy2Y = galaxy2Y - playerVy
    if galaxy1Y >= 700:          
        galaxy1Y = galaxy2Y - 700
    elif galaxy1Y <= -700:      
        galaxy1Y = galaxy2Y + 700
    if galaxy2Y >= 700:
        galaxy2Y = galaxy1Y - 700
    elif galaxy2Y <= -700:
        galaxy2Y = galaxy1Y + 700

    #Keys switching when its level 4
    if level == 4:
        left_key = pygame.K_RIGHT
        right_key = pygame.K_LEFT
    else:
        left_key = pygame.K_LEFT
        right_key = pygame.K_RIGHT

    # portal collision:
    if playerX > 530 and playerX < 590 and playerY > 100 and playerY < 160:
      level += 1
      playerX = 10 
      playerY = 200
      playerVx = 0
      playerVy = 0
      portalSound.play()
      
pygame.quit()
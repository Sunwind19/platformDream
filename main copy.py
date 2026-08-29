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
def redrawGameWindow():

    drawBackground()

    # platforms
    for i in range(len(platformX)):
        #pygame.draw.rect(gameWindow,WHITE,(platformX[i],platformY[i],platformW[i],platformH[i]),0)
        gameWindow.blit(platform, (platformX[i],platformY[i]))
    # player
    gameWindow.blit(player, (playerX,playerY))
    gameWindow.blit(portal, (550, 100))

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

GRAVITY = 2
RUN_SPEED = 8
JUMP_SPEED = -25

player_right = pygame.image.load("Player1.png")
player_left = pygame.image.load("Player2.png") 

player = player_right
playerW = 30
playerH = 30
playerX = 100
playerY = 200
playerVx = 0
playerVy = 0

portal = pygame.image.load("Portal.png")

# level variable
level = 1

# platforms for level 1
platform = pygame.image.load("Block.png")
platformX = [50,104,158,212,266,320,374,428,482,536,100,154,208,300,500,554,550]
platformY = [550,550,550,550,550,550,550,550,550,550,450,450,450,400,300,300,160]

#platform for level 2
platformX2 = [50,200,240,340]
platformY2 = [500,450,300,200]

#platform for level 3




clock = pygame.time.Clock()
FPS = 30

#---------------------------------------#
inPlay = True
while inPlay:

    redrawGameWindow()
    clock.tick(FPS)

    pygame.event.clear()
    keys = pygame.key.get_pressed()

    if keys[pygame.K_ESCAPE]:
        inPlay = False

    if keys[pygame.K_LEFT]:
        playerVx = -RUN_SPEED
        player = player_left
    elif keys[pygame.K_RIGHT]:
        playerVx = RUN_SPEED
        player = player_right
    else:
        playerVx = 0

    if keys[pygame.K_UP] and playerVy == 0:
        playerVy = JUMP_SPEED

    playerX += playerVx
    playerVy += GRAVITY
    playerY += playerVy

    # platform collisions
    for i in range(len(platformX)):
      if playerX+54>platformX[i] and playerX<platformX[i]+54 and playerY+48>platformY[i] and playerY<platformY[i]+48 and playerVy>0:
        playerY = platformY[i]-playerH
        playerVy = 0
    galaxy1Y = galaxy1Y - playerVy
    galaxy2Y = galaxy2Y - playerVy
    '''
    galaxy1Y = galaxy1Y - playerVy
    if galaxy1Y + playerY > galaxy1H: 
        galaxy1Y = -galaxy2H
    galaxy2Y = galaxy2Y - playerVy
    if galaxy2Y + playerVy > galaxy2H:
        galaxy2Y = -galaxy1H
    '''

    # 2. 갤럭시 1번 처리: 화면 아래로 완전히 나가면 갤럭시 2번 위로, 위로 나가면 2번 아래로 이동
    if galaxy1Y >= 700:          # 아래로 내려가서 화면을 벗어남
        galaxy1Y = galaxy2Y - 700
    elif galaxy1Y <= -700:       # 위로 올라가서 화면을 벗어남
        galaxy1Y = galaxy2Y + 700

    # 3. 갤럭시 2번 처리: 1번과 동일하게 위치를 순환시킴
    if galaxy2Y >= 700:
        galaxy2Y = galaxy1Y - 700
    elif galaxy2Y <= -700:
        galaxy2Y = galaxy1Y + 700
    # TODO:
    if playerX > 550 and playerX < 610 and playerY > 100 and playerY < 160:
      level += 1
      playerX = 10 
      playerY = 200
      playerVx = 0
      playerVy = 0
      platformX = platformX2
      platformY = platformY2

pygame.quit()
import pygame
from random import randint

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")
gameRunning = True

clock = pygame.time.Clock()

# surfaces
imagesPath = "workspace/assets/images"

meteorSurface = pygame.image.load(imagesPath + "/meteor.png").convert_alpha()
meteorRect = meteorSurface.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))

laserSurface = pygame.image.load(imagesPath + "/laser.png")
laserRect = laserSurface.get_frect(bottomleft = (20, WINDOW_HEIGHT - 20))

starSurface = pygame.image.load(imagesPath + "/star.png").convert_alpha()
starCount = 20
starPos = [
    (
        randint(10, WINDOW_WIDTH - starSurface.get_width()), 
        randint(10, WINDOW_HEIGHT - starSurface.get_height())
    )
    for _ in range(20)
]

playerSurface = pygame.image.load(imagesPath + "/player.png").convert_alpha()
playerRect = playerSurface.get_frect(bottomleft = (30, WINDOW_HEIGHT - 50))
playerDirection = pygame.math.Vector2(2, -1)
playerSpeed = 10

while gameRunning:
    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

    # drawing the game
    screen.fill("darkslateblue")

    screen.blit(meteorSurface, meteorRect)

    screen.blit(laserSurface, laserRect)

    for pos in starPos:
        screen.blit(starSurface, pos)

    # playerRect.x += playerDirection * 0.3
    # if playerRect.right >= WINDOW_WIDTH - 30 or playerRect.left <= 30:
    #     playerDirection *= -1
    playerRect.center += playerDirection * playerSpeed

    screen.blit(playerSurface, playerRect)
    
    pygame.display.update()

pygame.quit()
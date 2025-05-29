import pygame
from random import randint

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")
gameRunning = True

# surfaces
imagesPath = "workspace/assets/images"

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
playerRect = playerSurface.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))

while gameRunning:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

    # drawing the game
    screen.fill("darkslateblue")
    for pos in starPos:
        screen.blit(starSurface, pos)

    if playerRect.right < WINDOW_WIDTH:
        playerRect.left += 0.2
        
    screen.blit(playerSurface, playerRect)
    
    pygame.display.update()

pygame.quit()
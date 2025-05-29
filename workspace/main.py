import pygame
from random import randint

class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = pygame.image.load(imagesPath + "player.png")
        self.rect = self.image.get_frect(bottomleft = (30, WINDOW_HEIGHT - 50))
        self.pos = pygame.Vector2()
        self.speed = 300

    def update(self, dt):
        keys = pygame.key.get_pressed()
        keyPressed = pygame.key.get_just_pressed()

        if keyPressed[pygame.K_SPACE]:
            print("LASER SHOOT")

        self.pos.y = int(keys[pygame.K_s] or keys[pygame.K_DOWN]) - int(keys[pygame.K_w] or keys[pygame.K_UP])
        self.pos.x = int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - int(keys[pygame.K_a] or keys[pygame.K_LEFT])
        self.pos = self.pos.normalize() if self.pos else self.pos
        self.rect.center += self.pos * self.speed * dt # type: ignore

class Star(pygame.sprite.Sprite):
    def __init__(self, groups, surf):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(center = (randint(10, WINDOW_WIDTH - self.image.get_width()), randint(10, WINDOW_HEIGHT - self.image.get_height())))

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")
gameRunning = True

clock = pygame.time.Clock()

# surfaces
imagesPath = "workspace/assets/images/"

meteorSurface = pygame.image.load(imagesPath + "meteor.png").convert_alpha()
meteorRect = meteorSurface.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))

laserSurface = pygame.image.load(imagesPath + "laser.png")
laserRect = laserSurface.get_frect(bottomleft = (20, WINDOW_HEIGHT - 20))

allSprites = pygame.sprite.Group()
starSurf = pygame.image.load(imagesPath + "star.png")
for i in range(20):
    Star(allSprites, starSurf)
player = Player(allSprites)

while gameRunning:
    dt = clock.tick() / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

    allSprites.update(dt)

    # drawing the game
    screen.fill("darkslateblue")
    
    allSprites.draw(screen)
    pygame.display.update()

pygame.quit()
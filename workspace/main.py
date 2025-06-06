import pygame
from random import randint, uniform

class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)

        #player
        self.image = pygame.image.load(imagesPath + "player.png")
        self.rect = self.image.get_frect(bottomleft = (30, WINDOW_HEIGHT - 50))
        self.pos = pygame.Vector2()
        self.speed = 400

        #laser
        self.canShoot = True
        self.shootTime = 0
        self.laserDebounce = 100

    def laserTimer(self):
        if not self.canShoot:
            currTime = pygame.time.get_ticks()
            if currTime - self.shootTime >= self.laserDebounce:
                self.canShoot = True

    def update(self, dt):
        keys = pygame.key.get_pressed()
        keyPressed = pygame.key.get_just_pressed()

        self.pos.y = int(keys[pygame.K_s] or keys[pygame.K_DOWN]) - int(keys[pygame.K_w] or keys[pygame.K_UP])
        self.pos.x = int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - int(keys[pygame.K_a] or keys[pygame.K_LEFT])
        self.pos = self.pos.normalize() if self.pos else self.pos
        self.rect.center += self.pos * self.speed * dt # type: ignore

        if keyPressed[pygame.K_SPACE] and self.canShoot:
            Laser(laserSurface, self.rect.midtop, allSprites) # type: ignore
            laserSound.play()
            self.canShoot = False
            self.shootTime = pygame.time.get_ticks()

        self.laserTimer()

class Laser(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(midbottom = pos)
        self.speed = 700

    def update(self, dt):
        self.rect.centery -= self.speed * dt # type: ignore
        if (pygame.sprite.spritecollide(self, meteorSprites, True)):
            Explosion(allSprites, explosionFrames, self.rect.midtop) # type: ignore
            explosionSound.play()
            self.kill()
        if self.rect.bottom < 0: #type: ignore
            self.kill()

class Meteor(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.originalImage = surf
        self.image = surf
        self.rect = self.image.get_frect(center = pos)
        
        self.startTime = pygame.time.get_ticks()
        self.lifetime = 5000

        self.speed = randint(200, 300)
        self.direction = pygame.Vector2( uniform(-0.5, 0.5), 1)
        self.rotation = 0
        self.rotationSpeed = randint(20,50)

    def update(self, dt):
        self.rect.center += self.direction * self.speed * dt # type: ignore
        if pygame.time.get_ticks() - self.startTime >= self.lifetime:
            self.kill()
        self.rotation += self.rotationSpeed * dt
        self.image = pygame.transform.rotozoom(self.originalImage, self.rotation, 1)
        self.rect = self.image.get_frect(center = self.rect.center) # type: ignore

class Explosion(pygame.sprite.Sprite):
    def __init__(self, groups, frames, pos):
        super().__init__(groups)
        self.frames = frames
        self.frameIndex = 0
        self.image = self.frames[self.frameIndex]
        self.rect = self.image.get_frect(center = pos)

    def update(self, dt):
        self.frameIndex += 100 * dt
        if self.frameIndex < len(self.frames):
            self.image = self.frames[int(self.frameIndex)]
        else: self.kill()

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

#imports
imagesPath = "workspace/assets/images/"
soundPath = "workspace/assets/audio/"
font = pygame.font.Font(imagesPath + 'Oxanium-Bold.ttf', 40)

meteorSurface = pygame.image.load(imagesPath + "meteor.png").convert_alpha()
laserSurface = pygame.image.load(imagesPath + "laser.png")
starSurf = pygame.image.load(imagesPath + "star.png")
explosionFrames = [ pygame.image.load(imagesPath + f"explosion/{i}.png").convert_alpha() for i in range(21) ]

gameMusic = pygame.mixer.Sound(soundPath + "game_music.wav")
gameMusic.set_volume(0.2)
gameMusic.play(loops= -1)
laserSound = pygame.mixer.Sound(soundPath + "laser.wav")
laserSound.set_volume(0.5)
explosionSound = pygame.mixer.Sound(soundPath + "explosion.wav")
laserSound.set_volume(0.5)
damageSound = pygame.mixer.Sound(soundPath + "damage.ogg")

#sprites
allSprites = pygame.sprite.Group()
meteorSprites = pygame.sprite.Group()
for i in range(20):
    Star(allSprites, starSurf)
player = Player(allSprites)

#custom event
meteorEvent = pygame.event.custom_type()
pygame.time.set_timer(meteorEvent, 1000)

def displayScore():
    currTime = pygame.time.get_ticks() // 100
    textSurf = font.render(str(currTime), True, 'white')
    textRect = textSurf.get_frect(midbottom = (WINDOW_WIDTH/2, WINDOW_HEIGHT - 50))
    screen.blit(textSurf, textRect)
    pygame.draw.rect(screen, 'white', textRect.inflate(20, 10).move(0, -7), 5, 10)

while gameRunning:
    dt = clock.tick() / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False
        if event.type == meteorEvent:
            Meteor(meteorSurface, (randint(10, WINDOW_WIDTH), randint(-200, -100)), (allSprites, meteorSprites))
 
    #update game
    allSprites.update(dt)

    #drawing the game
    screen.fill("darkslateblue")
    allSprites.draw(screen)

    #player collision
    if pygame.sprite.spritecollide(player, meteorSprites, True, pygame.sprite.collide_mask):
        gameRunning = False

    displayScore()
    pygame.display.update()

pygame.quit()
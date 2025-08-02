import pygame

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Controllable Sprite Game")

# Clock
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
PLAYER_COLOR = (0, 200, 255)
OTHER_COLOR = (255, 100, 100)

# Sprite class
class Block(pygame.sprite.Sprite):
    def __init__(self, color, pos):
        super().__init__()
        self.image = pygame.Surface((60, 60))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)

# Controllable sprite class
class Player(Block):
    def __init__(self, color, pos, speed=5):
        super().__init__(color, pos)
        self.speed = speed

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        # Keep player within bounds
        self.rect.clamp_ip(screen.get_rect())

# Create sprites
player = Player(PLAYER_COLOR, (100, 100))
block1 = Block(OTHER_COLOR, (300, 150))
block2 = Block(OTHER_COLOR, (500, 400))
block3 = Block(OTHER_COLOR, (700, 250))

# Group all sprites
all_sprites = pygame.sprite.Group(player, block1, block2, block3)

# Game loop
running = True
while running:
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.update(keys)

    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

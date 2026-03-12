import pygame

pygame.init()

# screen
screen = pygame.display.set_mode((600, 400))

# custom event
MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 1000)

# sprite class
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# create sprites
player1 = Player(50, 150, (255, 0, 0))
player2 = Player(150, 150, (0, 255, 0))
player3 = Player(250, 150, (0, 0, 255))

# sprite group
all_sprites = pygame.sprite.Group()
all_sprites.add(player1, player2, player3)

running = True
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # custom event
        if event.type == MOVE_EVENT:
            for sprite in all_sprites:
                sprite.rect.x += 20

    screen.fill((200, 200, 200))

    # draw all sprites
    all_sprites.draw(screen)

    pygame.display.update()

pygame.quit()
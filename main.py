import pygame
from player import Player
from background import Background
from gift import Gift

pygame.init()

WIDTH = 1000
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Santa's Game")

clock = pygame.time.Clock()
player = Player(475, 265)
background = Background(WIDTH, HEIGHT)
gift = Gift(WIDTH, HEIGHT)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update()
    player.rect.clamp_ip(screen.get_rect())
    background.update()
    background.draw(screen)
    if player.rect.colliderect(gift.rect):
        gift.respawn()
    gift.draw(screen)

    player.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

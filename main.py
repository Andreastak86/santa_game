import pygame
from background import Background
from gift import Gift
from grinch import Grinch
from player import Player
from hud import HUD
from powerup import PowerUp

pygame.init()

WIDTH = 1000
HEIGHT = 600
FPS = 60

score = 0
lives = 3
level = 1

last_hit = -1500
hit_cooldown = 1500
powerup = PowerUp(WIDTH, HEIGHT)
last_spawn = pygame.time.get_ticks()
spawn_interval = 15000
boost_until = 0
boost_duration = 5000


hud = HUD()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Santa's Game")

clock = pygame.time.Clock()
player = Player(475, 265)
background = Background(WIDTH, HEIGHT)
gift = Gift(WIDTH, HEIGHT)
grinch = Grinch(900, 80)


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
        score += 1
        gift.respawn()
        if score % 5 == 0:
            level += 1
            grinch.speed += 0.2

    gift.draw(screen)
    grinch.update(player)
    current_time = pygame.time.get_ticks()

    if current_time - last_spawn >= spawn_interval:
        powerup.spawn()
        last_spawn = current_time

    if powerup.active:
        if player.rect.colliderect(powerup.rect):
            powerup.active = False
            boost_until = current_time + boost_duration

    if current_time < boost_until:
        player.speed = 9
    else:
        player.speed = 5

    if player.rect.colliderect(grinch.rect):
        if current_time - last_hit >= hit_cooldown:
            lives -= 1
            last_hit = current_time
            if lives <= 0:
                running = False

    player.draw(screen)
    grinch.draw(screen)
    powerup.draw(screen)
    hud.draw(screen, score, lives, level)
    if current_time < boost_until:
        turbo_text = hud.font.render("Nissen har fått SukkerKick", True, (255, 215, 0))
        screen.blit(turbo_text, (WIDTH // 2 - 80, 20))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

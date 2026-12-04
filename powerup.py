import pygame
import random


class PowerUp:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.size = 28
        self.active = False

        self.rect = pygame.Rect(0, 0, self.size, self.size)

    def spawn(self):
        self.rect.x = random.randint(0, self.width - self.size)
        self.rect.y = random.randint(0, self.height - self.size)

        self.active = True

    def draw(self, screen):
        if not self.active:
            return

        x, y = self.rect.center

        pygame.draw.circle(screen, (170, 95, 40), (x, y), 14)
        pygame.draw.circle(screen, (255, 255, 255), (x, y), 11, 2)
        for dx, dy in [(-5, -4), (5, -3), (0, 5)]:
            pygame.draw.circle(screen, (90, 45, 20), (x + dx, y + dy), 2)

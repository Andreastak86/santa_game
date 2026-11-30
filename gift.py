import pygame
import random


class Gift:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.size = 30

        self.rect = pygame.Rect(0, 0, self.size, self.size)

        self.respawn()

    def respawn(self):
        self.rect.x = random.randint(0, self.width - self.size)

        self.rect.y = random.randint(0, self.height - self.size)


    def draw(self, screen):
        pygame.draw.rect(screen, (200, 30, 45), self.rect)
        pygame.draw.rect(
            screen, (255, 215, 0), (self.rect.centerx - 3, self.rect.y, 6, self.size)
        )
        pygame.draw.rect(
            screen, (255, 215, 0), (self.rect.x, self.rect.centery - 3, self.size, 6)
        )

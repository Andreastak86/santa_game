import pygame


class Grinch:
    def __init__(self, x, y):
        self.width = 45
        self.height = 65
        self.speed = 1.5
        self.color = (110, 190, 35)
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.position = pygame.Vector2(x, y)

    def update(self, player):
        direction = pygame.Vector2(player.rect.center) - pygame.Vector2(
            self.rect.center
        )

        if direction.length() > 0:
            direction = direction.normalize()

            self.position += direction * self.speed

            self.rect.topleft = (round(self.position.x), round(self.position.y))

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

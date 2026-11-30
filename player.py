import pygame


class Player:
    def __init__(self, x, y):
        self.width = 50
        self.height = 70
        self.speed = 5
        self.rect = pygame.Rect(x, y, self.width, self.height)

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed


    def draw(self, screen):
        # Red coat and trousers
        pygame.draw.rect(screen, (190, 25, 35), (self.rect.x, self.rect.y + 28, self.width, 42))
        pygame.draw.rect(screen, (150, 20, 30), (self.rect.x + 5, self.rect.y + 57, 15, 13))
        pygame.draw.rect(screen, (150, 20, 30), (self.rect.x + 30, self.rect.y + 57, 15, 13))

        # Face, beard, and Santa hat
        pygame.draw.circle(screen, (245, 195, 150), (self.rect.centerx, self.rect.y + 25), 13)
        pygame.draw.circle(screen, (245, 245, 235), (self.rect.centerx, self.rect.y + 31), 10)
        pygame.draw.polygon(screen, (190, 25, 35), [
            (self.rect.x + 10, self.rect.y + 17),
            (self.rect.x + 25, self.rect.y),
            (self.rect.x + 40, self.rect.y + 17),
        ])
        pygame.draw.rect(screen, (245, 245, 235), (self.rect.x + 8, self.rect.y + 15, 34, 6))
        pygame.draw.circle(screen, (245, 245, 235), (self.rect.x + 25, self.rect.y + 2), 5)

        # Belt
        pygame.draw.rect(screen, (45, 30, 20), (self.rect.x, self.rect.y + 49, self.width, 5))
        pygame.draw.rect(screen, (235, 190, 55), (self.rect.x + 20, self.rect.y + 48, 10, 7))

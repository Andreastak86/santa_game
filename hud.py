import pygame


class HUD:
    def __init__(self):
        self.font = pygame.font.SysFont("arial", 24, bold=True)
        self.color = (255, 255, 255)

    def draw(self, screen, score, lives, level):
        score_text = self.font.render(f"Gifts: {score}", True, self.color)
        lives_text = self.font.render(f"Lives: {lives}", True, self.color)
        level_text = self.font.render(f"Levels: {level}", True, self.color)

        screen.blit(score_text, (20, 20))
        screen.blit(lives_text, (20, 50))
        screen.blit(level_text, (20, 80))

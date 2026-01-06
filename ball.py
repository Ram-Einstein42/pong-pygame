import pygame
class Ball:
    ball_size = 25
    def __init__(self):
        self.rect = pygame.rect.Rect((0,0),(Ball.ball_size, Ball.ball_size))
        self.rect.center = (500,250)
        self.dx = 1
        self.dy = 1
    def draw_ball(self, screen):
        pygame.draw.circle(screen,'white', self.rect.center, Ball.ball_size / 2)

    
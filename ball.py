import pygame
class Ball:
    ball_size = 25
    def __init__(self):
        self.rect = pygame.rect.Rect((0,0),(Ball.ball_size, Ball.ball_size))
        self.rect.center = (500,250)
        self.dx = 5
        self.dy = 5
    def draw_ball(self, screen):
        pygame.draw.circle(screen,'white', self.rect.center, Ball.ball_size / 2)
    
    def move_ball(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

    def check_and_handle_collision(self):
        if self.rect.top <= 0 or self.rect.bottom >= 500:
            self.dy *= -1

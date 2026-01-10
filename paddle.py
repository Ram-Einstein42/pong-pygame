import pygame
class Paddle:
    def __init__(self, xpos, up_botton, down_button):
        self.up_button = up_botton
        self.dow_button = down_button
        self.rect = pygame.rect.Rect((0,0),(30,150)) # THIS
        self.rect.center = (xpos, 250)

    def draw_paddle(self, screen):
        pygame.draw.rect(screen, 'white', self.rect)
    
    def move_paddle(self, amount):
        self.rect.y += amount

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 500:
            self.rect.bottom = 500
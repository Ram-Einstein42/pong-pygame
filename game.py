import pygame
from ball import *
from paddle import *
from score import *
class Game:
    def __init__(self):
        self.scoreboard = ScoreBoard()
        self.ball = Ball()
        self.paddles = [Paddle(100, pygame.K_UP, pygame.K_DOWN), Paddle(900, pygame.K_w, pygame.K_s)]
    
    def update_and_draw(self, screen):
        keys = pygame.key.get_pressed()

     
        for paddle in self.paddles:
            if keys[paddle.up_button]:
                paddle.move_paddle(-10)
            if keys[paddle.dow_button]:
                paddle.move_paddle(10)
            paddle.draw_paddle(screen)
        
         
        self.ball.move_ball()
        self.scoreboard.draw_score(screen)
        self.ball.check_and_handle_collision()
        self.ball.draw_ball(screen)
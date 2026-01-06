import pygame, sys
from ball import *
from paddle import *
pygame.init()
clock = pygame.time.Clock()
FPS = 60

WIDTH, HEIGHT = 1000, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('PONG')

ball = Ball()
paddle1 = Paddle(100, pygame.K_UP, pygame.K_DOWN)
paddle2 = Paddle(900, pygame.K_w, pygame.K_s)
paddles = [paddle1, paddle2]
run = True
while run:
    clock.tick(FPS)
    screen.fill('black')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            sys.exit()
    keys = pygame.key.get_pressed()

    ball.draw_ball(screen)
    for paddle in paddles:
        if keys[paddle.up_button]:
            paddle.move_paddle(-10)
        if keys[paddle.dow_button]:
            paddle.move_paddle(10)
        paddle.draw_paddle(screen)
         
    pygame.display.flip()
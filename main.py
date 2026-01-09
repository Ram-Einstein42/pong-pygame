import pygame, sys
from game import *
pygame.init()
clock = pygame.time.Clock()
FPS = 60

WIDTH, HEIGHT = 1000, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('PONG')

game = Game()
run = True
while run:
    clock.tick(FPS)
    screen.fill('black')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            sys.exit()
     
    game.update_and_draw(screen)
    pygame.display.flip()
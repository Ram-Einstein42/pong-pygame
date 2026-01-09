import pygame
class ScoreBoard:
    def __init__(self):
        self.player1_score = 0
        self.player2_score = 0
        self.font = pygame.font.SysFont('Arial', 30)

    def draw_score(self, screen):
        player1_surf = self.font.render(str(self.player1_score), True, 'white')
        player2_surf = self.font.render(str(self.player2_score), True, 'white')
        screen.blit(player1_surf, (400, 0))
        screen.blit(player1_surf, (600, 0))
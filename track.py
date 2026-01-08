import pygame

class Track:
    def __init__(self):
        self.finish_x = 750

    def draw(self, screen):
        screen.fill((30, 30, 30))
        pygame.draw.line(screen, (255, 255, 255), (750, 0), (750, 600), 5)

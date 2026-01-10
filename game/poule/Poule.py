import pygame
import random


class Poule:
    def __init__(self, difficulty):
        self.img = pygame.image.load(f"../../artwork/{difficulty}/meteorite.png").convert_alpha()
        self.size = 350
        self.x = 900
        self.y = 200-(self.size//2)

    def move_up(self):
        self.y = 200-(self.size//2)

    def move_down(self):
        self.y = 600-(self.size//2)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))
import pygame
import random


class Graine:
    def __init__(self, difficulty, x):
        self.img = pygame.image.load(f"../../artwork/{difficulty}/meteorite.png").convert_alpha()
        self.size = 50
        self.x = x
        self.y = random.choice([175, 575])

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def move(self):
        self.x += 300
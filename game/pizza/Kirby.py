import pygame
import random


class Kirby:
    def __init__(self, difficulty, width, height):
        self.width = width
        self.img = random.choice([pygame.image.load(f"../../artwork/{difficulty}/cosmos.png").convert_alpha(), pygame.image.load(f"../../artwork/{difficulty}/meteorite.png").convert_alpha()])
        self.size = 150
        self.x = width // 2
        self.y = height-self.size
        self.speed = 300 * (1 + difficulty * 0.2)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def move(self, dir):
        self.x += dir
        self.x = max(0, min(self.x, self.width - self.size))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)


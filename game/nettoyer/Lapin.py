import pygame
import random


class Lapin:
    def __init__(self, difficulty, width, height):
        self.img = None
        self.size = 50
        self.width = width
        self.height = height
        
        self.center = self.random_center_inside_screen()

    def random_center_inside_screen(self):
        radius = self.size // 2
        margin = 50
        x = random.randint(radius + margin, self.width - radius - margin)
        y = random.randint(radius + margin, self.height - radius - margin)
        return (x, y)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (100, 100, 100),
            self.center,
            self.size 
        )

    def get_rect(self):
        return pygame.Rect(self.center[0] - self.size // 2, self.center[1] - self.size // 2, self.size, self.size)

    def update(self):
        pass

    
import pygame
import random


class Portail:
    def __init__(self, difficulty, width, height):
        self.img = None
        self.size = 75
        self.width = width
        self.height = height
        
        self.move_delay = max(0.4, 1.2 - difficulty * 0.2)
        self.move_timer = 0.0
        
        self.center = self.random_center_inside_screen()

    def random_center_inside_screen(self):
        radius = self.size // 2
        margin = 20
        x = random.randint(radius + margin, self.width - radius - margin)
        y = random.randint(radius + margin, self.height - radius - margin)
        return (x, y)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (0, 255, 0),
            self.center,
            self.size // 2
        )

    def update(self, dt):
        self.move_timer += dt

        if self.move_timer >= self.move_delay:
            self.move_timer = 0.0
            self.center = self.random_center_inside_screen()

    
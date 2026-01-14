import pygame
import random


class Portail:
    def __init__(self, difficulty, width, height):
        self.img = pygame.image.load(f"artwork/{difficulty}/portail.png").convert_alpha()
        self.size = 150
        self.width = width
        self.height = height
        
        self.move_delay = max(0.4, 1.2 - difficulty * 0.2)
        self.move_timer = 0.0

        self.x = random.randint(self.size, self.width - self.size)
        self.y = random.randint(self.size, self.height - self.size)

    def get_rect(self):
        return pygame.Rect(self.x+25, self.y+25, self.size-50, self.size-50)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def update(self, dt):
        self.move_timer += dt

        if self.move_timer >= self.move_delay:
            self.move_timer = 0.0
            self.x = random.randint(self.size, self.width - self.size)
            self.y = random.randint(self.size, self.height - self.size)


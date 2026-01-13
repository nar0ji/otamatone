import pygame
import random


class Lapin:
    def __init__(self, difficulty, width, height):
        self.img = pygame.image.load(f"artwork/{difficulty}/tache.png")
        self.size = 75
        self.width = width
        self.height = height
        
        self.x = random.randint(0, width-self.size)
        self.y = random.randint(0, height-self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def update(self):
        pass

    
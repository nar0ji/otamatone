import pygame
import random


class Kirby:
    def __init__(self, difficulty, width, height):
        self.width = width
        self.img = random.choice([pygame.image.load(f"artwork/{difficulty}/kirbycosmos.png").convert_alpha(), pygame.image.load(f"artwork/{difficulty}/kirbypluto.png").convert_alpha()])
        self.sizew = 200
        self.sizeh = 200
        self.x = width // 2
        self.y = height-self.sizeh
        self.speed = 300 * (1 + difficulty * 0.2)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizew), int(self.sizeh))
        )
        screen.blit(scaled, (self.x, self.y))

    def move(self, dir):
        self.x += dir
        self.x = max(0, min(self.x, self.width - self.sizew))

    def get_rect(self):
        return pygame.Rect(self.x+25, self.y+90, self.sizew-50, self.sizeh-100)


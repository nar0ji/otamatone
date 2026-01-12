import pygame
import random


class Vaisseau:
    def __init__(self, difficulty, width, height):
        self.img = pygame.image.load(f"../../artwork/{difficulty}/cosmos.png").convert_alpha()
        self.size = 75
        self.width = width
        self.height = height

        self.x = width//2
        self.y = height//2
        self.speed = 300 * (1 + difficulty * 0.2)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def movex(self, dir):
        self.x += dir
        self.x = max(0, min(self.x, self.width - self.size))

    def movey(self, dir):
        self.y += dir
        self.y = max(0, min(self.y, self.height - self.size))

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.movex(-20)
        if keys[pygame.K_RIGHT]:
            self.movex(20)
        if keys[pygame.K_UP]:
            self.movey(-20)
        if keys[pygame.K_DOWN]:
            self.movey(20)


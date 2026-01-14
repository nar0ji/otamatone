import pygame
import random


class Vaiseau:
    def __init__(self, difficulty, width, height):
        self.img = pygame.image.load(f"artwork/{difficulty}/vaisseau.png").convert_alpha()
        self.size = 150
        self.width = width
        self.height = height

        self.speed = 700 * (1 + difficulty * 0.3)

        self.x = self.width // 2
        self.y = self.height // 2

    def get_rect(self):
        return pygame.Rect(self.x+25, self.y+25, self.size-50, self.size-50)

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
            self.movex(-30)
        if keys[pygame.K_RIGHT]:
            self.movex(30)
        if keys[pygame.K_UP]:
            self.movey(-30)
        if keys[pygame.K_DOWN]:
            self.movey(30)
    
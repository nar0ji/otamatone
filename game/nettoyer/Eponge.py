import pygame
import random


class Eponge:
    def __init__(self, difficulty, width, height):
        self.img = pygame.image.load(f"artwork/{difficulty}/eponge.png")
        self.sizey = 100
        self.sizex = 125
        self.width = width
        self.height = height

        self.speed = 300 * (1 + difficulty * 0.3)
        
        self.move_delay = max(0.4, 1.2 - difficulty * 0.2)
        self.move_timer = 0.0
        
        self.x = width // 2
        self.y = height // 2

    def center_inside_screen(self):
        x = self.width // 2
        y = self.height // 2
        return (x, y)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.sizex, self.sizey)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizex), int(self.sizey))
        )
        screen.blit(scaled, (self.x, self.y))

    def movex(self, dir):
        self.x += dir
        self.x = max(0, min(self.x, self.width - self.sizey))

    def movey(self, dir):
        self.y += dir
        self.y = max(0, min(self.y, self.height - self.sizex))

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

    
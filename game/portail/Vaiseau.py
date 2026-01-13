import pygame
import random


class Vaiseau:
    def __init__(self, difficulty, width, height):
        self.img = None
        self.size = 75
        self.width = width
        self.height = height
        
        self.center = self.center_inside_screen()
        self.speed = 700 * (1 + difficulty * 0.3)
    
    def center_inside_screen(self):
        x = self.width // 2
        y = self.height // 2
        return (x, y)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (255, 0, 0),
            self.center,
            self.size // 2
        )

    def update(self, dt):
        keys = pygame.key.get_pressed()

        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_LEFT]:
            direction.x -= 1
        if keys[pygame.K_RIGHT]:
            direction.x += 1
        if keys[pygame.K_UP]:
            direction.y -= 1
        if keys[pygame.K_DOWN]:
            direction.y += 1

        if direction.length() > 0:
            direction = direction.normalize()

        self.center += direction * self.speed * dt

        radius = self.size // 2
        self.center.x = max(radius, min(self.width - radius, self.center.x))
        self.center.y = max(radius, min(self.height - radius, self.center.y))

    
import pygame
import random


class Eponge:
    def __init__(self, difficulty, width, height):
        self.img = None
        self.size = 75
        self.width = width
        self.height = height

        self.speed = 300 * (1 + difficulty * 0.3)
        
        self.move_delay = max(0.4, 1.2 - difficulty * 0.2)
        self.move_timer = 0.0
        
        self.center = self.center_inside_screen()

    def center_inside_screen(self):
        x = self.width // 2
        y = self.height // 2
        return (x, y)
    
    def get_rect(self):
        return pygame.Rect(self.center.x - self.size // 2, self.center.y - self.size // 2, self.size, self.size)
    
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (255, 255, 0),
            self.center,
            self.size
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

    
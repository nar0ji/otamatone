import pygame
import random

class Wiis:
    def __init__(self, x, y, difficulty):
        self.img = None
        self.size = 20
        self.x = x
        self.y = y 
        self.speed = 400 + (difficulty * 150)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size // 2, self.size)

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (int(self.x), int(self.y), int(self.size // 2), int(self.size))
        )

    def update(self, delta):
        self.x -= self.speed * delta

class WiiManager:
    def __init__(self, difficulty, screen_height, screen_width):
        self.screen_height = screen_height
        self.screen_width = screen_width
        self.Wiis = []

        self.spawn_delay = 1.2 - (difficulty * 0.09) 
        self.timer = 0

        self.difficulty = difficulty

    def update(self, delta):
        self.timer += delta

        # Génération infinie
        if self.timer >= self.spawn_delay:
            self.timer = 0
            sol = self.screen_height - 10
            tete = sol - 150
            
            x = self.screen_width + 50 
            y = random.randint(tete, sol - 10)
            
            self.Wiis.append(Wiis(x, y, self.difficulty))

        for wii in self.Wiis[:]:
            wii.update(delta)
            
            if wii.x > 1300:
                self.Wiis.remove(wii)

    def draw(self, screen):
        for Wii in self.Wiis:
            Wii.draw(screen)

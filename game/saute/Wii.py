import pygame
import random

class Wiis:
    def __init__(self, x, y, difficulty):
        self.img = pygame.image.load(f"artwork/{difficulty}/tombe.png").convert_alpha()
        self.sizew = 30
        self.sizeh = 75
        self.x = x
        self.y = y 
        self.speed = 400 + (difficulty * 150)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.sizew, self.sizeh)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizew), int(self.sizeh))
        )
        rotated = pygame.transform.rotate(scaled, -90)
        screen.blit(rotated,(self.x, self.y))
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

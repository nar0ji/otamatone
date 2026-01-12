import pygame
import random

class Laser:
    def __init__(self, x, y, difficulty):
        self.img = None
        self.size = 20
        self.x = x 
        self.y = y - (difficulty * 100)
        self.speed = 400 + (difficulty * 50)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size // 2, self.size)

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (int(self.x), int(self.y), int(self.size // 2), int(self.size))
        )

    def update(self, delta):
        self.y += self.speed * delta

class LaserManager:
    def __init__(self, difficulty, screen_width):
        self.screen_width = screen_width
        self.lasers = []

        self.spawn_delay = 0.5 - (difficulty * 0.03)  # secondes
        self.timer = 0

        self.difficulty = difficulty

    def update(self, delta):
        self.timer += delta

        # Génération infinie
        if self.timer >= self.spawn_delay:
            self.timer = 0
            x = random.choice([self.screen_width // 2 - 300,self.screen_width // 2 + 250])
            self.lasers.append(Laser(x, 0, self.difficulty))

        # Mise à jour des lasers
        for laser in self.lasers:
            laser.update(delta)

    def draw(self, screen):
        for laser in self.lasers:
            laser.draw(screen)

    def check_collision_Perso(self, perso):
        perso_rect = perso.get_rect()
        for laser in self.lasers[:]:
            if perso_rect.colliderect(laser.get_rect()):
                self.lasers.remove(laser)
                return True
        return False

    def check_collision_Bouclier(self, bouclier):
        bouclier_rect = bouclier.get_rect()
        for laser in self.lasers[:]:
            if bouclier_rect.colliderect(laser.get_rect()) and bouclier.active == True:
                self.lasers.remove(laser)
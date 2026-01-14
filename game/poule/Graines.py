import pygame
import random


class Graine:
    def __init__(self, y, difficulty):
        self.img = pygame.image.load(f"artwork/{difficulty}/graine.png").convert_alpha()
        self.size = 75
        self.x = 0
        self.y = y
        self.speed = 400 + 150*difficulty

    def update(self, delta):
        self.x += self.speed * delta

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))


class GraineManager:
    def __init__(self, difficulty, screen_width):
        self.screen_width = screen_width
        self.points = []

        self.spawn_delay = 0.5  # secondes
        self.timer = 0

        self.difficulty = difficulty

    def update(self, delta):
        self.timer += delta

        # Génération infinie
        if self.timer >= self.spawn_delay:
            self.timer = 0
            y = random.choice([175, 575])
            self.points.append(Graine(y, self.difficulty))

        # Mise à jour des points
        for point in self.points:
            point.update(delta)

    def draw(self, screen):
        for point in self.points:
            point.draw(screen)

    def reached_end(self):
        """Retourne True si un point atteint l'extrémité droite"""
        for point in self.points:
            if point.x - point.size//2 >= self.screen_width:
                return True
        return False

    def check_collision(self, poule):
        poule_rect = poule.get_rect()
        for point in self.points[:]:
            if poule_rect.colliderect(point.get_rect()):
                self.points.remove(point)
                return True
        return False
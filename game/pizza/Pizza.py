import pygame
import random

class Pizza:
    def __init__(self, x, y, difficulty):
        self.img = pygame.image.load(f"artwork/{difficulty}/pizza.png").convert_alpha()
        self.size =75
        self.x = x
        self.y = y - (difficulty * 100)
        self.speed = 300 + (difficulty * 50)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size // 2, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def update(self, delta):
        self.y += self.speed * delta

class PizzaManager:
    def __init__(self, difficulty, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.pizzas = []

        self.spawn_delay = 1 - (difficulty * 0.05)  # secondes
        self.timer = 0

        self.difficulty = difficulty

    def update(self, delta):
        self.timer += delta

        # Génération infinie
        if self.timer >= self.spawn_delay:
            self.timer = 0
            x = random.randint(75, self.screen_width-75)
            self.pizzas.append(Pizza(x, 0, self.difficulty))

        # Mise à jour des pizzas
        for pizza in self.pizzas:
            pizza.update(delta)

    def draw(self, screen):
        for pizza in self.pizzas:
            pizza.draw(screen)

    def check_collision(self, perso):
        perso_rect = perso.get_rect()
        for pizza in self.pizzas[:]:
            if perso_rect.colliderect(pizza.get_rect()):
                self.pizzas.remove(pizza)
                return True
        return False

    def reached_end(self):
        """Retourne True si un point atteint l'extrémité droite"""
        for pizza in self.pizzas:
            if pizza.y >= self.screen_height:
                return True
        return False
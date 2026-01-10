import pygame
import random


class Meteorite:
    def __init__(self, difficulty):
        self.img = pygame.image.load(f"../../artwork/{difficulty}/meteorite.png").convert_alpha()
        self.size =150

        # Rotation + touche associée
        self.rotation, self.expected_key = random.choice([
            (0, pygame.K_UP),
            (180, pygame.K_DOWN),
            (-90, pygame.K_RIGHT),
            (90, pygame.K_LEFT)
        ])

    def update(self, speed, delta):
        self.size += speed * delta

    def draw(self, screen, center):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        rotated = pygame.transform.rotate(scaled, self.rotation)
        rect = rotated.get_rect(center=center)
        screen.blit(rotated, rect)
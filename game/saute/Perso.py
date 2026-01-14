import pygame
import random


class Perso:
    def __init__(self, difficulty, width, height):
        self.width = width
        self.img = random.choice([pygame.image.load(f"artwork/{difficulty}/cosmos.png").convert_alpha(),pygame.image.load(f"artwork/{difficulty}/pluto.png").convert_alpha()])
        self.sizew = 130
        self.sizeh = 200
        self.x = 70  
        self.floor_y = height - self.sizeh - 10
        self.y = self.floor_y
        
        self.vel_y = 0
        self.gravity = 0.8 + (difficulty * 0.4)
        self.jump_power = -20 - (difficulty * 4.8)
        self.is_jumping = False

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizew), int(self.sizeh))
        )
        screen.blit(scaled, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.sizew, self.sizeh)
    
    def jump(self):
        if not self.is_jumping:
            self.vel_y = self.jump_power
            self.is_jumping = True
    
    def update(self):
        self.vel_y += self.gravity
        self.y += self.vel_y

        if self.y >= self.floor_y:
            self.y = self.floor_y
            self.vel_y = 0
            self.is_jumping = False
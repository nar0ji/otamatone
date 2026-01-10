import pygame

class Perso:
    def __init__(self, difficulty, width, height, platform_tilt=0):
        self.img = None
        self.size = 20
        self.x = width // 2
        self.y = height // 2
        self.vel_x = 0
        self.vel_y = 0 
        self.on_platform = True
        self.gravity_effect = 15.0 + (difficulty * 10)
        self.fall_speed = 800


    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (0, 255, 0),
            (int(self.x), int(self.y)),
            self.size
        )

    def update(self, dt, platform):
        half_w = platform.platform_width // 2
        
        # Vérifier si la balle est encore sur la plateforme
        if self.on_platform:
            if self.x < platform.x - half_w or self.x > platform.x + half_w:
                self.on_platform = False
            
            # Physique de glissade (sur la plateforme)
            accel_x = platform.angle * self.gravity_effect
            self.vel_x += accel_x * dt
            self.x += self.vel_x
            self.vel_x *= 0.98
            
            # Calcul de la hauteur selon l'inclinaison
            relative_x = self.x - platform.x
            self.y = platform.y + (relative_x * (platform.tilt / half_w)) - self.size
        else:
            # Physique de chute libre (hors de la plateforme)
            self.vel_y += self.fall_speed * dt
            self.y += self.vel_y * dt
            self.x += self.vel_x # Elle garde son élan horizontal
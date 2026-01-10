import pygame

class Platforme:
    def __init__(self, difficulty, width, height):
        self.img = None
        self.size = 75
        self.width = width
        self.height = height

        self.platform_width = 500 - (difficulty * 50)
        self.platform_height = 20

        self.x = width // 2
        self.y = height // 2 + 100

        self.angle = 0.1
        self.tilt = 0
        self.max_angle = 0.8 
        self.speed = 2.0 + difficulty * 0.5

    def update(self, dt, ball_x=0):
        dist_from_center = ball_x - self.x
        self.angle += (dist_from_center / 5000) * dt

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.angle -= self.speed * dt
        if keys[pygame.K_RIGHT]:
            self.angle += self.speed * dt

        self.angle = max(-self.max_angle, min(self.max_angle, self.angle))
        self.tilt = self.angle * (self.platform_width / 2)

    def draw(self, screen):
        hw, hh = self.platform_width // 2, self.platform_height // 2
        points = [
            (self.x - hw, self.y - hh - self.tilt), # Haut Gauche
            (self.x + hw, self.y - hh + self.tilt), # Haut Droit
            (self.x + hw, self.y + hh + self.tilt), # Bas Droit
            (self.x - hw, self.y + hh - self.tilt)  # Bas Gauche
        ]
        pygame.draw.polygon(screen, (255, 0, 0), points)
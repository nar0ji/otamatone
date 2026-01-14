import pygame

class Perso:
    def __init__(self, difficulty, img, width, height, platform_tilt=0):
        self.img = pygame.image.load(img).convert_alpha()
        self.size = 60
        self.x = width // 2
        self.y = height // 2
        self.vel_x = 0
        self.vel_y = 0 
        self.on_platform = True
        self.gravity_effect = 100.0 + (difficulty * 2.5)
        self.fall_speed = 800
        


    def draw(self, screen):
        scaled = pygame.transform.scale(
        self.img,
        (int(self.size * 2), int(self.size * 2))
        )
    
        screen.blit(scaled, (self.x - self.size, self.y - self.size))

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
            self.x += self.vel_x 

        return self.on_platform
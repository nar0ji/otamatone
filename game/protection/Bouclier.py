import pygame

class Bouclier:
    def __init__(self, x, y):
        self.img = None
        self.size = 120
        self.x = x
        self.y = y

        self.active = False

    def get_rect(self):
        return pygame.Rect(
        self.x - self.size,
        self.y - self.size,
        self.size * 2,
        self.size * 2
    )
    
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (0, 255, 0),
            (int(self.x), int(self.y)),
            int(self.size)
        )

    def update(self):
        pass
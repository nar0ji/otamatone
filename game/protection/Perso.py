import pygame

class Perso:
    def __init__(self, x, y, img=None):
        self.img = img
        self.sizew = 130
        self.sizeh = 200
        self.x = x
        self.y = y

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.sizew, self.sizeh)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizew), int(self.sizeh))
        )
        screen.blit(scaled, (self.x, self.y))

    def update(self):
        pass

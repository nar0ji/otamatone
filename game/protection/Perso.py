import pygame

class Perso:
    def __init__(self, x, y, img=None):
        self.img = img
        self.size = 150
        self.x = x
        self.y = y
        self.life = 2

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

        if self.life == 1:
            red_overlay = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            red_overlay.fill((255, 0, 0, 100))  # rouge semi-transparent
            screen.blit(red_overlay, (self.x, self.y))

    def update(self):
        pass

import pygame

class Bouclier:
    def __init__(self, x, y, img):
        self.img = pygame.image.load(img).convert_alpha()
        self.sizeh =50
        self.sizew = 200
        self.x = x
        self.y = y

        self.active = False

    def get_rect(self):
        return pygame.Rect(
        self.x - self.sizew -10,
        self.y - self.sizeh,
        self.sizew * 2,
        self.sizeh * 2
    )
    
    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.sizew), int(self.sizeh))
        )
        screen.blit(scaled, (self.x, self.y))

    def update(self):
        pass
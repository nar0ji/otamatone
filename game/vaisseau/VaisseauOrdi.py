import pygame
import random


class Ordi:
    def __init__(self, difficulty, width, height, x, y):
        self.img = pygame.image.load(f"artwork/{difficulty}/vaisseau2.png").convert_alpha()
        self.size = 50 + difficulty * 20
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.speed = 100
        self.center = self.center_inside_screen()

    def center_inside_screen(self):
        x = self.width // 2
        y = self.height // 2
        return (x, y)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        scaled = pygame.transform.scale(
            self.img,
            (int(self.size), int(self.size))
        )
        screen.blit(scaled, (self.x, self.y))

    def movex(self, dir):
        self.x += dir
        self.x = max(0, min(self.x, self.width - self.size))

    def movey(self, dir):
        self.y += dir
        self.y = max(0, min(self.y, self.height - self.size))

    def update(self, dt, player_rect):
        x = random.choice([-30, 0, 30])
        y = random.choice([-30, 0, 30])
        rect = pygame.Rect(x, y, self.size, self.size)
        while player_rect.colliderect(rect):
            x = random.choice([-30, 0, 30])
            y = random.choice([-30, 0, 30])
        self.movey(y)
        self.movex(x)



class OrdiManager:
    def __init__(self, difficulty, screen_width, screen_height, player):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ordis = []

        self.spawn_delay = 0.5  # secondes
        self.timer = 0

        self.difficulty = difficulty

        self.nb = 3
        self.player_rect = player.get_rect()

        for i in range(self.nb):
            x = random.randint(0, self.screen_width)
            y = random.randint(0, self.screen_height)
            rect = pygame.Rect(x, y, 50 + difficulty * 10, 50 + difficulty * 10)
            while self.player_rect.colliderect(rect):
                x = random.randint(0, self.screen_width)
                y = random.randint(0, self.screen_height)
                rect = pygame.Rect(x, y, 50 + difficulty * 10, 50 + difficulty * 10)

            self.ordis.append(
                Ordi(self.difficulty, self.screen_width, self.screen_height, x, y))

    def update(self, delta):
        self.timer += delta

        # Mise à jour des ordis
        for ordi in self.ordis:
            ordi.update(delta, self.player_rect)

    def draw(self, screen):
        for ordi in self.ordis:
            ordi.draw(screen)

    def check_collision(self, player):
        player_rect = player.get_rect()
        for ordi in self.ordis[:]:
            if player_rect.colliderect(ordi.get_rect()):
                return True
        return False
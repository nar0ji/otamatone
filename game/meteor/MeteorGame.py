import pygame
from Meteorite import Meteorite
import sys

class MeteorGame:
    def __init__(self, difficulty):
        pygame.init()

        # Fenêtre
        self.WIDTH, self.HEIGHT = 800, 600
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Mini jeu météorites")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 500 + difficulty * 100

        self.last_time = pygame.time.get_ticks()

        self.meteor = None
        self.meteor_count = 0

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.running = True
        self.game_over = False

        self.spawn_meteor()

    def spawn_meteor(self):
        if self.meteor_count < 3:
            self.meteor = Meteorite(self.difficulty)
            self.meteor_count += 1
        else:
            self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.meteor and event.key == self.meteor.expected_key:
                    self.spawn_meteor()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        if self.meteor:
            self.meteor.update(self.speed, delta)

            if self.meteor.size >= self.max_size:
                self.game_over = True

        if pygame.time.get_ticks() - self.start_time >= self.game_duration:
            self.running = False

    def draw(self):
        self.screen.fill((0, 0, 0))

        if self.meteor:
            self.meteor.draw(
                self.screen,
                (self.WIDTH // 2, self.HEIGHT // 2)
            )

        pygame.display.flip()

    def run(self):
        while self.running and not self.game_over:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

        self.end_screen()

    def end_screen(self):
        print("GAME OVER" if self.game_over else "FIN DU JEU")
        pygame.quit()


if __name__ == "__main__":
    game = MeteorGame(0)
    game.run()

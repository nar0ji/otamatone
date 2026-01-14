import pygame
from game.meteor.Meteorite import Meteorite

class MeteorGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Détruit les météorites")

        self.background = pygame.image.load(f"artwork/{difficulty}/fondetoile.png").convert()

        self.clock = pygame.time.Clock()

        self.sound = pygame.mixer.Sound("artwork/bruit/Prouuu.wav")

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 200 + difficulty * 100

        self.last_time = pygame.time.get_ticks()

        self.meteor = None
        self.meteor_count = 0

        self.start_time = pygame.time.get_ticks()

        self.running = True
        self.game_over = False

        self.spawn_meteor()

    def spawn_meteor(self):
        if self.meteor_count < 5:
            self.meteor = Meteorite(self.difficulty)
            self.meteor_count += 1
        else:
            self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if self.meteor and event.key == self.meteor.expected_key:
                    self.sound.play()
                    self.spawn_meteor()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        if self.meteor:
            self.meteor.update(self.speed, delta)

            if self.meteor.size >= self.max_size:
                self.game_over = True

        if pygame.time.get_ticks() - self.start_time >= 5000:
            self.running = False

    def draw(self):
        background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))

        intv = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/intvaisseau.png"), (self.WIDTH, self.HEIGHT))
        self.screen.blit(intv, (0, 0))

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


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1200, 800))
    game = MeteorGame(screen, 4)
    game.run()
    pygame.quit()

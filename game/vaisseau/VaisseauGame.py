import pygame
from game.vaisseau.VaisseauPlayer import Vaisseau
from game.vaisseau.VaisseauOrdi import OrdiManager


class VaisseauGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Regarde ta route idiot")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 500 + difficulty * 700

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.vaisseau = Vaisseau(difficulty, self.WIDTH, self.HEIGHT)
        self.ordiManager = OrdiManager(difficulty, self.WIDTH, self.HEIGHT, self.vaisseau)

        self.sound = pygame.mixer.Sound("artwork/bruit/Prouuu.wav")

        self.running = True
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        self.vaisseau.update(delta)
        self.ordiManager.update(delta)

        # collision check
        if self.ordiManager.check_collision(self.vaisseau):
            self.sound.play()
            self.running = False
            self.game_over = True

        if current_time - self.start_time >= self.game_duration:
            self.running = False

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.vaisseau.draw(self.screen)
        self.ordiManager.draw(self.screen)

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
    game = VaisseauGame(screen, 4)
    game.run()
    pygame.quit()

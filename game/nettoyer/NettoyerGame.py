import pygame
from game.nettoyer.Lapin import Lapin
from game.nettoyer.Eponge import Eponge

class NettoyerGame:
    def __init__(self, screen, difficulty):
        
        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Nettoyage de printemps")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 500 + difficulty * 700

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.running = True
        self.game_over = False

        self.eponge = Eponge(difficulty, self.WIDTH, self.HEIGHT)
        self.lapins = []
        for i in range(difficulty + 3):
            self.lapins.append(Lapin(difficulty, self.WIDTH, self.HEIGHT))

        self.sound = pygame.mixer.Sound("artwork/bruit/Shing.wav")


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        self.eponge.update(delta)

        eponge_rect = self.eponge.get_rect()

        for lapin in self.lapins[:]:
            if eponge_rect.colliderect(lapin.get_rect()):
                self.sound.play()
                self.lapins.remove(lapin)

        if not self.lapins:
            self.running = False

        if current_time - self.start_time >= self.game_duration:
            self.game_over = True
            self.running = False

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/extvaisseau.png"), (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.eponge.draw(self.screen)
        for lapin in self.lapins:
            lapin.draw(self.screen)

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
    game = NettoyerGame(screen, 3)
    game.run()
    pygame.quit()

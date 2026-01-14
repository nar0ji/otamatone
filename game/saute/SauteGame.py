import pygame
from game.saute.Perso import Perso
from game.saute.Wii import WiiManager

class SauteGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Saute les WII")

        self.running = True

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        self.perso = Perso(difficulty, self.WIDTH, self.HEIGHT)
        self.wii_manager = WiiManager(difficulty, self.HEIGHT, self.WIDTH)

        self.sound = pygame.mixer.Sound("artwork/bruit/Hyahou.wav")

        self.last_time = pygame.time.get_ticks()
        self.start_time = pygame.time.get_ticks()

        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.sound.play()
                    self.perso.jump()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 700
        self.last_time = current_time

        self.perso.update()
        self.wii_manager.update(delta)

        perso_rect = self.perso.get_rect()
        for wii in self.wii_manager.Wiis:
            if perso_rect.colliderect(wii.get_rect()):
                self.game_over = True
                self.running = False

        if pygame.time.get_ticks() - self.start_time >= 5000:
            self.running = False

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fonddehors.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.perso.draw(self.screen)
        self.wii_manager.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        self.end_screen()

    def end_screen(self):
        print("FIN DU JEU")


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1200, 700))
    game = SauteGame(screen, 0)
    game.run()
    pygame.quit()

import pygame
from game.portail.Vaiseau import Vaiseau
from game.portail.Portail import Portail

class PortailGame:
    def __init__(self, screen, difficulty):
        
        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Traverse le portail")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 500 + difficulty * 700

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.vaiseau = Vaiseau(difficulty, self.WIDTH, self.HEIGHT)
        self.portail = Portail(difficulty, self.WIDTH, self.HEIGHT)

        self.sound = pygame.mixer.Sound("artwork/bruit/Portail.wav")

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

        self.vaiseau.update(delta)
        self.portail.update(delta)


        if self.vaiseau.get_rect().colliderect(self.portail.get_rect()):
            self.sound.play()
            self.running = False

        if current_time - self.start_time >= self.game_duration:
            self.game_over = True
            self.running = False

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.portail.draw(self.screen)
        self.vaiseau.draw(self.screen)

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
    game = PortailGame(screen, 0)
    game.run()
    pygame.quit()

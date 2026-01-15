import pygame
from game.poule.Poule import Poule
from game.poule.Graines import GraineManager

class ChickenGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Nourrit Poulette")

        self.running = True

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        self.poule = Poule(difficulty)

        self.point_manager = GraineManager(difficulty, self.WIDTH)

        self.last_time = pygame.time.get_ticks()
        self.start_time = pygame.time.get_ticks()

        self.sound = pygame.mixer.Sound("artwork/bruit/Blop.wav")

        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.poule.move_up()

                elif event.key == pygame.K_DOWN:
                    self.poule.move_down()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 700
        self.last_time = current_time

        self.point_manager.update(delta)

        if pygame.time.get_ticks() - self.start_time >= 5000:
            self.running = False

        son = self.point_manager.check_collision(self.poule)

        if son == True:
            self.sound.play()

        if self.point_manager.reached_end():
            self.running = False
            self.game_over = True

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/sol.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.poule.draw(self.screen)
        self.point_manager.draw(self.screen)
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
    screen = pygame.display.set_mode((1200, 800))
    game = ChickenGame(screen, 4)
    game.run()
    pygame.quit()

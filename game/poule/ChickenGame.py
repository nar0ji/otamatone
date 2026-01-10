import pygame
from game.poule.Poule import Poule
from game.poule.Graines import Graine

class ChickenGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Nourrit la poule")

        self.running = True

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        self.poule = Poule(difficulty)

        self.max_graines = 5+difficulty
        self.count_graines = 0
        self.graines = []
        for i in range(3):
            self.graines.append(Graine(self.difficulty, 100+300*i))
            self.count_graines += 1

        self.last_time = pygame.time.get_ticks()
        self.start_time = pygame.time.get_ticks()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if self.graines[-1].y == 175:
                        self.poule.move_up()
                        self.graines.pop()
                        for graine in self.graines:
                            graine.move()
                        if self.count_graines < self.max_graines:
                            self.graines.insert(0, Graine(self.difficulty, 100))
                            self.count_graines += 1

                elif event.key == pygame.K_DOWN:
                    if self.graines[-1].y == 575:
                        self.poule.move_down()
                        self.graines.pop()
                        for graine in self.graines:
                            graine.move()
                        if self.count_graines < self.max_graines:
                            self.graines.insert(0, Graine(self.difficulty, 100))
                            self.count_graines += 1

    def update(self):
        current_time = pygame.time.get_ticks()
        self.last_time = current_time

        if pygame.time.get_ticks() - self.start_time >= 5000:
            self.running = False

    def draw(self):
        self.screen.fill((30, 30, 30))
        self.poule.draw(self.screen)
        for graine in self.graines:
            graine.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running and len(self.graines) != 0:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        self.end_screen()

    def end_screen(self):
        if len(self.graines) == 0:
            print("Gagne")
        print("FIN DU JEU")


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1200, 800))
    game = ChickenGame(screen, 2)
    game.run()
    pygame.quit()

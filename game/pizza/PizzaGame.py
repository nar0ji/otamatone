import pygame
import sys
from game.pizza.Kirby import Kirby
from game.pizza.Pizza import PizzaManager

class PizzaGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("C'est quand qu'on mange ?")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.running = True
        self.game_over = False

        self.perso = Kirby(self.difficulty, self.WIDTH, self.HEIGHT)
        self.pizza_manager = PizzaManager(difficulty, self.WIDTH, self.HEIGHT)

        self.sound = pygame.mixer.Sound("artwork/bruit/Niom.wav")


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 700
        self.last_time = current_time

        keys = pygame.key.get_pressed()

        # Priorité claire
        if keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            self.perso.move(50+(self.difficulty*2))
        elif keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
            self.perso.move(-50-(self.difficulty*2))
        if current_time - self.start_time >= self.game_duration:
            self.running = False

        self.pizza_manager.update(delta)
        son = self.pizza_manager.check_collision(self.perso)
        if son == True:
            self.sound.play()
        if self.pizza_manager.reached_end():
            self.game_over = True

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fonddehors.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        self.perso.draw(self.screen)
        self.pizza_manager.draw(self.screen)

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
    screen = pygame.display.set_mode((1200, 700))
    game = PizzaGame(screen, 3)
    game.run()
    pygame.quit()

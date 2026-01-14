import pygame
import sys
import random
from game.equilibre.Perso import Perso
from game.equilibre.Platforme import Platforme

class EquilibreGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Equilibre au dessus de la lave")

        self.background = pygame.image.load(f"artwork/{difficulty}/fondvolcan.png").convert()

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500
        self.speed = 500 + difficulty * 100

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        imgPerso = random.choice([f"artwork/{difficulty}/cosmosboule.png", f"artwork/{difficulty}/plutoboule.png"])

        self.platforme = Platforme(difficulty, self.WIDTH, self.HEIGHT)
        self.perso = Perso(difficulty, imgPerso, self.platforme.width, self.platforme.height, self.platforme.tilt)

        self.sound_fall = pygame.mixer.Sound("artwork/bruit/Ouaaa.wav")
        self.sound_played = False

        self.running = True
        self.game_over = False


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def update(self):
        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        self.platforme.update(delta, self.perso.x)
        on = self.perso.update(delta, self.platforme)

        if on == False and self.sound_played == False:
            self.sound_played = True
            self.sound_fall.play()

        if self.perso.y > self.HEIGHT + 200:
            self.running = False
            self.game_over = True

        if current_time - self.start_time >= self.game_duration:
            self.running = False

    def draw(self):
        background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0,0))

        self.perso.draw(self.screen)

        self.platforme.draw(self.screen)
        self.perso.draw(self.screen)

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
    game = EquilibreGame(screen, 4)
    game.run()
    pygame.quit()

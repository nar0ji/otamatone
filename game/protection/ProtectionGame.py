import pygame
import sys
from game.protection.Perso import Perso
from game.protection.Bouclier import Bouclier
from game.protection.Laser import LaserManager

class ProtectionGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Toujours vivant rassurez vous")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500

        self.last_time = pygame.time.get_ticks()

        self.start_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.running = True
        self.game_over = False

        self.cosmos = Perso(self.WIDTH // 2 + 200, self.HEIGHT // 2+ 150, pygame.image.load(f"artwork/{difficulty}/cosmos.png").convert_alpha())
        self.pluto = Perso(self.WIDTH // 2 - 350, self.HEIGHT // 2 + 150, pygame.image.load(f"artwork/{difficulty}/pluto.png").convert_alpha())
        self.bouclierC = Bouclier(self.cosmos.x-10, self.cosmos.y-50, f"artwork/{difficulty}/bouclierc.png")
        self.bouclierP = Bouclier(self.pluto.x-10, self.pluto.y-50, f"artwork/{difficulty}/bouclierp.png")
        self.laser_manager = LaserManager(difficulty, self.WIDTH)

        self.soundB = pygame.mixer.Sound("artwork/bruit/Shoum.wav")
        self.soundA = pygame.mixer.Sound("artwork/bruit/Aie.wav")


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

        # Désactiver par défaut
        self.bouclierC.active = False
        self.bouclierP.active = False

        # Priorité claire
        if keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            self.bouclierC.active = True
        elif keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
            self.bouclierP.active = True

        self.laser_manager.update(delta)
        son1 = self.laser_manager.check_collision_Bouclier(self.bouclierC)
        son2 = self.laser_manager.check_collision_Bouclier(self.bouclierP)
        
        if son1 or son2 :
            self.soundB.play()

        cosmoMort = self.laser_manager.check_collision_Perso(self.cosmos)
        plutoMort = self.laser_manager.check_collision_Perso(self.pluto)

        if cosmoMort or plutoMort:
            self.soundA.play()
            self.game_over = True
            self.running = False

        if current_time - self.start_time >= self.game_duration:
            self.running = False

    def draw(self):
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fonddehors.png"),
                                            (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0, 0))
        if self.bouclierC.active:
            self.bouclierC.draw(self.screen)
        if self.bouclierP.active:
            self.bouclierP.draw(self.screen)
        self.cosmos.draw(self.screen)
        self.pluto.draw(self.screen)
        self.laser_manager.draw(self.screen)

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
    game = ProtectionGame(screen, 0)
    game.run()
    pygame.quit()

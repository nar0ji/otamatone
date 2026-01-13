import pygame
import sys
import random
from game.portail.PortailGame import PortailGame
from game.meteor.MeteorGame import MeteorGame
from game.poule.ChickenGame import ChickenGame
from game.equilibre.EquilibreGame import EquilibreGame
from game.protection.ProtectionGame import ProtectionGame
from game.rituel.RituelGame import RituelGame
from game.nettoyer.NettoyerGame import NettoyerGame
from game.saute.SauteGame import SauteGame
from game.pizza.PizzaGame import PizzaGame

class GameLauncher:
    def __init__(self, width=1200, height=700):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        self.titlefont = pygame.font.Font(None, 150)
        self.font = pygame.font.Font(None, 50)

        # Liste de tous les mini-jeux disponibles
        self.all_games = [MeteorGame, PortailGame, ChickenGame, EquilibreGame, 
                          ProtectionGame, RituelGame, NettoyerGame, SauteGame,
                          PizzaGame]

    def run(self):
        games_to_play = random.sample(self.all_games, 5)
        difficulty = 0

        for game_class in games_to_play:
            if not self.running:
                break
            mini_game = game_class(self.screen, difficulty)
            mini_game.run()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

        pygame.quit()
        sys.exit()


    def acceuil(self):
        pygame.display.set_caption("Menu Principal")
        #playButton
        button_width, button_height = 250, 80
        Bplay = pygame.Rect(
            self.screen.get_width() // 2 - button_width // 2,
            self.screen.get_height() // 2 + 0,
            button_width,
            button_height
        )
        #scoreButton
        button_width, button_height = 250, 80
        Bscore = pygame.Rect(
            self.screen.get_width() // 2 - button_width // 2,
            self.screen.get_height() // 2 + 150,
            button_width,
            button_height
        )

        #Pluto
        pluto_original = pygame.image.load(f"artwork/{0}/plutoboule.png").convert_alpha()

        #Cosmos
        button_width, button_height = 250, 80
        cosmos_original = pygame.image.load(f"artwork/{0}/cosmosboule.png").convert_alpha()

        #rotate
        pluto_angle = 0
        cosmos_angle = 0
        rotation_speed = 2
        imgSize = 170
        pluto_base = pygame.transform.smoothscale(
            pluto_original, (imgSize * 2, imgSize * 2)
        )
        cosmos_base = pygame.transform.smoothscale(
            cosmos_original, (imgSize * 2, imgSize * 2)
        )
        
        while self.running:

            pluto_angle = (pluto_angle + rotation_speed) % 360
            cosmos_angle = (cosmos_angle - rotation_speed) % 360

            #events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Bplay.collidepoint(event.pos):
                        self.run()   
                        self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Bscore.collidepoint(event.pos): 
                        self.running = False

                    
            self.screen.fill((30, 30, 30))

            #mouse button and colors
            mouse_pos = pygame.mouse.get_pos()
            hoverPlay = Bplay.collidepoint(mouse_pos)
            hoverScore = Bscore.collidepoint(mouse_pos)
            BplayColor = (200, 50, 50) if hoverPlay else (150, 30, 30)
            BscoreColor = (50, 200, 50) if hoverScore else (30, 150, 30)

            #draw
            pygame.draw.rect(self.screen, BplayColor, Bplay, border_radius=12)
            pygame.draw.rect(self.screen, BscoreColor, Bscore, border_radius=12)
            pluto_rotated = pygame.transform.rotate(pluto_base, pluto_angle)
            cosmos_rotated = pygame.transform.rotate(cosmos_base, cosmos_angle)
            pluto_rect = pluto_rotated.get_rect(
                center=(self.screen.get_width() // 2 + 370,
                        self.screen.get_height() // 2 + 75)
            )

            cosmos_rect = cosmos_rotated.get_rect(
                center=(self.screen.get_width() // 2 - 370,
                        self.screen.get_height() // 2 + 75)
            )

            #texts
            title = self.titlefont.render("OTAMATONE", True, (255, 255, 255))
            start_text = self.font.render("START", True, (255, 255, 255))
            score_text = self.font.render("SCORE", True, (255, 255, 255))
            self.screen.blit(title, ((self.screen.get_width() // 2 - title.get_width() // 2), (self.screen.get_height() // 2 - title.get_height() // 2) - 200))
            self.screen.blit(start_text,(Bplay.centerx - start_text.get_width() // 2,Bplay.centery - start_text.get_height() // 2))
            self.screen.blit(score_text,(Bscore.centerx - score_text.get_width() // 2,Bscore.centery - score_text.get_height() // 2))
            self.screen.blit(pluto_rotated, pluto_rect)
            self.screen.blit(cosmos_rotated, cosmos_rect)
            
            pygame.display.flip()


if __name__ == "__main__":
    launcher = GameLauncher()
    launcher.acceuil()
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

        # Liste de tous les mini-jeux disponibles
        self.all_games = [MeteorGame, PortailGame, ChickenGame, EquilibreGame, 
                          ProtectionGame, RituelGame, NettoyerGame, SauteGame,
                          PizzaGame]

    def run(self):
        # Choisir mini-jeux aléatoires sans répétition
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


if __name__ == "__main__":
    launcher = GameLauncher()
    launcher.run()
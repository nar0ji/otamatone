import pygame
import sys
from game.rituel.Move import Move

class RituelGame:
    def __init__(self, screen, difficulty):

        self.WIDTH, self.HEIGHT = screen.get_size()
        self.screen = screen
        pygame.display.set_caption("Rituel de recherche de l’instrument sacrée")

        self.clock = pygame.time.Clock()

        self.difficulty = difficulty

        # Paramètres jeu
        self.max_size = 500

        self.phase = "OBSERVATION" 
        self.observation_duration = 3000 + ((difficulty + 1) // 2 * 1000)
        self.start_time = pygame.time.get_ticks()
        self.last_time = pygame.time.get_ticks()
        self.game_duration = 5000

        self.running = True
        self.game_over = False

        self.chaine = []
        for _ in range(6 + (difficulty + 1) // 2):
            self.chaine.append(Move(difficulty))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if self.phase == "ACTION" and event.type == pygame.KEYDOWN and self.chaine:
                expected_key = self.chaine[0].expected_key
                if event.key == expected_key:
                    self.chaine.pop(0)
                    if not self.chaine:
                        self.running = False
                else:
                    self.running = False
                    self.game_over = True

    def update(self):

        current_time = pygame.time.get_ticks()
        delta = (current_time - self.last_time) / 1000
        self.last_time = current_time

        if self.phase == "OBSERVATION":
            if current_time - self.start_time >= self.observation_duration:
                self.phase = "ACTION"
                self.start_time = pygame.time.get_ticks()

        if self.phase == "ACTION":
            if current_time - self.start_time >= self.game_duration:
                self.running = False
                self.game_over = True

    def draw(self):
        self.screen.fill((0, 0, 0))

        if self.chaine:
            padding = 10  
            move_sizes = [move.size for move in self.chaine]
            
            lines = []
            current_line = []
            current_width = 0
            max_width = self.WIDTH - padding

            for move, size in zip(self.chaine, move_sizes):
                if current_width + size > max_width:
                    lines.append(current_line)
                    current_line = []
                    current_width = 0
                current_line.append(move)
                current_width += size + padding
            if current_line:
                lines.append(current_line)

            # Calculer la hauteur totale pour centrer verticalement
            line_height = max(move.size for move in self.chaine) + padding
            total_height = line_height * len(lines) - padding
            start_y = (self.HEIGHT - total_height) // 2

            # Dessiner chaque ligne
            for i, line in enumerate(lines):
                line_width = sum(move.size for move in line) + padding * (len(line) - 1)
                start_x = (self.WIDTH - line_width) // 2
                y = start_y + i * line_height

                x = start_x
                for move in line:
                    if self.phase == "OBSERVATION":
                        move.draw(self.screen, (x + move.size // 2, y + move.size // 2))
                        x += move.size + padding
                    elif self.phase == "ACTION":
                        rect_cache = pygame.Rect(x, y, move.size, move.size)
                        pygame.draw.rect(self.screen, (255, 255, 255), rect_cache, 2)
                        x += move.size + padding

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
    game = RituelGame(screen, 0)
    game.run()
    pygame.quit()

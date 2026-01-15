import pygame
import sys
import random
import json
import os
from game.portail.PortailGame import PortailGame
from game.meteor.MeteorGame import MeteorGame
from game.poule.ChickenGame import ChickenGame
from game.equilibre.EquilibreGame import EquilibreGame
from game.protection.ProtectionGame import ProtectionGame
from game.rituel.RituelGame import RituelGame
from game.nettoyer.NettoyerGame import NettoyerGame
from game.saute.SauteGame import SauteGame
from game.pizza.PizzaGame import PizzaGame
from game.vaisseau.VaisseauGame import VaisseauGame
from game.Joueur import Joueur
from game.video import Vid1
from game.video import Vid2

class GameLauncher:
    def __init__(self, width=1200, height=700):
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        pygame.mixer.init()
        self.WIDTH, self.HEIGHT = width, height
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        self.titlefont = pygame.font.Font('artwork/font/AeroviasBrasilNF.ttf', 150)
        self.consignefont = pygame.font.Font('artwork/font/AeroviasBrasilNF.ttf', 80)
        self.font = pygame.font.Font('artwork/font/AeroviasBrasilNF.ttf', 50)

        programIcon = pygame.image.load('artwork/icon.png')
        pygame.display.set_icon(programIcon)

        pygame.mixer.music.load("artwork/music/Otamatone_game.mp3")
        pygame.mixer.music.set_volume(0.5)

        self.soundLose = pygame.mixer.Sound("artwork/bruit/Tesnul.wav")
        self.soundWin = pygame.mixer.Sound("artwork/bruit/Tu.wav")

        self.joueur = Joueur("Anonymous")

        self.difficulty = 0

        self.background = pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png").convert()

        # Liste de tous les mini-jeux disponibles
        self.all_games = [MeteorGame, PortailGame, ChickenGame, EquilibreGame, 
                          ProtectionGame, RituelGame, NettoyerGame, SauteGame,
                          PizzaGame, VaisseauGame]

        self.consignes ={MeteorGame:["Météorites en vue","Détruit les météorites en activant le canon.","haut,bas,gauche,droite"],
                         PortailGame:["Swouch","Dirige le vaisseau pour traverser le portail.","haut,bas,gauche,droite"],
                         ChickenGame:["Nourrit Poulette","Fait manger toutes les graine à la poule.","haut,bas"],
                         EquilibreGame:["The floor is lava","Maintiens la boule en équilibre sur la platforme en penchant celle-ci.","gauche,droite"],
                         ProtectionGame:["Toujours vivant rassurez vous","Protège les personnages en déployant leurs boucliers au bon moment.","gauche,droite"],
                         RituelGame:["Rituel de recherche de l'Otamatone","Réalise le rituel en reproduisant de mémoire la séquence.","haut,bas,gauche,droite"],
                         NettoyerGame:["Nettoyage de printemps","Utilise l'éponge pour nettoyer la poussière.","haut,bas,gauche,droite"],
                         SauteGame:["Saute mon lapin","Saute pour éviter les obstacles.","haut"],
                         PizzaGame:["C'est quand qu'on mange ?","Mange les pizza qui tombe du ciel.", "gauche,droite"],
                         VaisseauGame:["Regarde ta route idiot","Esquive les vaisseaux ennemies alcolisé","haut,bas,gauche,droite"]}
        self.vu = []

    def run(self):
        self.difficulty = 0
        nbGames = 0
        if not pygame.mixer.music.get_busy(): 
            pygame.mixer.music.play(-1)
        while self.joueur.get_lives() > 0 and self.running:
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.play(-1)
            games_to_play = random.sample(self.all_games, 5)

            for game_class in games_to_play:
                if not self.running:
                    break
                self.consignes_screen(game_class)
                mini_game = game_class(self.screen, self.difficulty)
                mini_game.run()

                if mini_game.game_over:
                    self.joueur.lose_life()
                    if self.joueur.get_lives() == 0:
                        self.soundLose.play()
                        self.game_over()
                        self.demander_nom()
                        self.save_score()
                        return   
                    self.status(0, True)
                else:
                    points_earned = 100 + (self.difficulty * 100)
                    self.joueur.add_score(points_earned)
                    self.soundWin.play()
                    self.status(points_earned, False)

                nbGames += 1
                if self.difficulty < 4 and nbGames % 5 == 0:
                    self.difficulty += 1
                    if self.difficulty == 4:
                        self.end()
                    self.transition()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False

            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.play(-1)

        pygame.quit()
        sys.exit()

    def transition(self):
        pygame.display.set_caption("Transition")
        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/new.png").convert(), (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0,0))
        transition_running = True
        start_time = pygame.time.get_ticks()
        transition_duration = 2000

        while transition_running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    transition_running = False

            current_time = pygame.time.get_ticks()
            if current_time - start_time >= transition_duration:
                transition_running = False

            pygame.display.flip()

    def consignes_screen(self, game_class):
        if game_class not in self.vu:
            instructions = self.consignes[game_class]
            self.vu.append(game_class)
            pygame.display.set_caption("Consignes")
            background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png").convert(), (self.WIDTH, self.HEIGHT))
            self.screen.blit(background, (0,0))
            consigne_running = True
            start_time = pygame.time.get_ticks()
            consigne_duration = 3000

            fleches = instructions[2]

            while consigne_running:

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        consigne_running = False

                nomJeu = self.consignefont.render(f"{instructions[0]}", True, (255, 255, 255))
                description = self.font.render(f"{instructions[1]}", True, (255, 255, 255))
                self.screen.blit(nomJeu, ((self.screen.get_width() // 2 - nomJeu.get_width() // 2), (self.screen.get_height() // 2 - nomJeu.get_height() // 2) - 250))
                self.screen.blit(description, ((self.screen.get_width() // 2 - description.get_width() // 2), (self.screen.get_height() // 2 - description.get_height() // 2) - 120)) 

                arrow_size = (150, 150)
                base_img = pygame.image.load(f"artwork/{self.difficulty}/mouv.png").convert_alpha()
                base_img = pygame.transform.scale(base_img, arrow_size)

                screen_center_x = self.screen.get_width() // 2
                screen_center_y = self.screen.get_height() // 2 + 140

                if "haut" in fleches:
                    fleche = base_img 
                    pos = fleche.get_rect(center=(screen_center_x, screen_center_y - 120))
                    self.screen.blit(fleche, pos)
                if "bas" in fleches:
                    fleche = pygame.transform.rotate(base_img, 180)
                    pos = fleche.get_rect(center=(screen_center_x, screen_center_y + 120))
                    self.screen.blit(fleche, pos)
                if "gauche" in fleches:
                    fleche = pygame.transform.rotate(base_img, 90)
                    pos = fleche.get_rect(center=(screen_center_x - 120, screen_center_y))
                    self.screen.blit(fleche, pos)
                if "droite" in fleches:
                    fleche = pygame.transform.rotate(base_img, -90)
                    pos = fleche.get_rect(center=(screen_center_x + 120, screen_center_y))
                    self.screen.blit(fleche, pos)
                
                current_time = pygame.time.get_ticks()
                if current_time - start_time >= consigne_duration:
                    consigne_running = False

                pygame.display.flip()

    def video(self):
        vid = Vid1(self.screen)
        vid.run()
        self.run()

    def end(self):
        vid = Vid2(self.screen)
        vid.run()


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
        pluto_original = pygame.image.load(f"artwork/{self.difficulty}/plutoboule.png").convert_alpha()

        #Cosmos
        button_width, button_height = 250, 80
        cosmos_original = pygame.image.load(f"artwork/{self.difficulty}/cosmosboule.png").convert_alpha()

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

        #music
        if not pygame.mixer.music.get_busy(): 
            pygame.mixer.music.play(-1)
        
        while self.running:

            pluto_angle = (pluto_angle + rotation_speed) % 360
            cosmos_angle = (cosmos_angle - rotation_speed) % 360

            #events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Bplay.collidepoint(event.pos):
                        self.video()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Bscore.collidepoint(event.pos): 
                        self.afficher_scores()

                    
            background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
            self.screen.blit(background, (0,0))

            #mouse button and colors
            mouse_pos = pygame.mouse.get_pos()
            hoverPlay = Bplay.collidepoint(mouse_pos)
            hoverScore = Bscore.collidepoint(mouse_pos)
            BplayColor = (230, 124, 205) if hoverPlay else (232, 21, 183)
            BscoreColor = (134, 237, 102) if hoverScore else (67, 227, 18)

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
            title = pygame.transform.scale(pygame.image.load(f"artwork/logo.png"), (700, 300))
            start_text = self.font.render("START", True, (255, 255, 255))
            score_text = self.font.render("SCORE", True, (255, 255, 255))
            self.screen.blit(title, ((self.screen.get_width() // 2 - title.get_width() // 2), (self.screen.get_height() // 2 - title.get_height() // 2) - 200))
            self.screen.blit(start_text,(Bplay.centerx - start_text.get_width() // 2,Bplay.centery - start_text.get_height() // 2))
            self.screen.blit(score_text,(Bscore.centerx - score_text.get_width() // 2,Bscore.centery - score_text.get_height() // 2))
            self.screen.blit(pluto_rotated, pluto_rect)
            self.screen.blit(cosmos_rotated, cosmos_rect)
            
            pygame.display.flip()

    def status(self, score, game_over=False):
        pygame.display.set_caption("Informations")
        #imgs
        liveFull = pygame.image.load(f"artwork/life/pleine.png").convert_alpha()
        liveEmpty = pygame.image.load(f"artwork/life/vide.png").convert_alpha()

        life_size = 80
        liveFull = pygame.transform.smoothscale(liveFull, (life_size, life_size))
        liveEmpty = pygame.transform.smoothscale(liveEmpty, (life_size, life_size))

        if game_over:
            cosmos_img = pygame.image.load(f"artwork/{self.difficulty}/cosmossad.png").convert_alpha()
            pluto_img = pygame.image.load(f"artwork/{self.difficulty}/plutosad.png").convert_alpha()
        else:
            cosmos_img = pygame.image.load(f"artwork/{self.difficulty}/cosmoshappy.png").convert_alpha()
            pluto_img = pygame.image.load(f"artwork/{self.difficulty}/plutohappy.png").convert_alpha()


        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png").convert(), (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0,0))

        character_size = 200
        cosmos_img = pygame.transform.smoothscale(cosmos_img, (character_size, character_size))
        pluto_img = pygame.transform.smoothscale(pluto_img, (character_size, character_size))

        total_width = life_size * 3 + 20 * 2 
        start_x = self.screen.get_width() // 2 - total_width // 2 + 110
        y_pos = self.screen.get_height() // 2 - life_size // 2 + 90

        cosmos_pos = (self.screen.get_width() // 2 + 300 , self.screen.get_height() // 2 - character_size // 2 + 200)
        pluto_pos = (self.screen.get_width() // 2 - 500, self.screen.get_height() // 2 - character_size // 2 + 200)


        life_images = []
        for i in range(3):
            if i < self.joueur.get_lives():
                life_images.append(liveFull)
            else:
                life_images.append(liveEmpty)

        start_time = pygame.time.get_ticks()
        status_duration = 2000
        status_running = True
        
        while status_running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    status_running = False


            #texts
            score_text = self.titlefont.render(f"Score : {self.joueur.get_score()}", True, (255, 255, 255))
            life_text = self.font.render(f"Vies restantes :", True, (255, 255, 255))
            scoreAdd_text = self.titlefont.render(f"+ {score}", True, (255, 200, 100))
            self.screen.blit(score_text, ((self.screen.get_width() // 2 - score_text.get_width() // 2), (self.screen.get_height() // 2 - score_text.get_height() // 2) - 180))
            self.screen.blit(life_text, ((self.screen.get_width() // 2 - life_text.get_width() // 2) - 180, (self.screen.get_height() // 2 - life_text.get_height() // 2)+ 100))
            self.screen.blit(scoreAdd_text,((self.screen.get_width() // 2 - score_text.get_width() // 2)+380,(self.screen.get_height() // 2 - score_text.get_height() // 2) - 80))
            for i, img in enumerate(life_images):
                x = start_x + i * (life_size + 20)  
                self.screen.blit(img, (x, y_pos))
            self.screen.blit(cosmos_img, cosmos_pos)
            self.screen.blit(pluto_img, pluto_pos)

            
            current_time = pygame.time.get_ticks()
            if current_time - start_time >= status_duration:
                status_running = False
            

            pygame.display.flip()

    def game_over(self):
        pygame.display.set_caption("Game Over")
        
        cosmos_img = pygame.image.load(f"artwork/{self.difficulty}/cosmossad.png").convert_alpha()
        pluto_img = pygame.image.load(f"artwork/{self.difficulty}/plutosad.png").convert_alpha()

        background = pygame.transform.scale(pygame.image.load(f"artwork/{self.difficulty}/fondetoile.png").convert(), (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0,0))

        character_size = 200
        cosmos_img = pygame.transform.smoothscale(cosmos_img, (character_size, character_size))
        pluto_img = pygame.transform.smoothscale(pluto_img, (character_size, character_size))

        cosmos_pos = (self.screen.get_width() // 2 + 300 , self.screen.get_height() // 2 - character_size // 2 + 200)
        pluto_pos = (self.screen.get_width() // 2 - 500, self.screen.get_height() // 2 - character_size // 2 + 200)

        start_time = pygame.time.get_ticks()
        status_duration = 3000
        over_running = True
        
        while over_running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    over_running = False

            #texts
            over_text = self.titlefont.render(f"GAME OVER", True, (255, 255, 255))
            score_text = self.titlefont.render(f"Score : {self.joueur.get_score()}", True, (255, 255, 255))
            self.screen.blit(over_text, ((self.screen.get_width() // 2 - over_text.get_width() // 2), (self.screen.get_height() // 2 - over_text.get_height() // 2) - 180))
            self.screen.blit(score_text, ((self.screen.get_width() // 2 - score_text.get_width() // 2), (self.screen.get_height() // 2 - score_text.get_height() // 2) + 80))
            self.screen.blit(cosmos_img, cosmos_pos)
            self.screen.blit(pluto_img, pluto_pos)

            
            current_time = pygame.time.get_ticks()
            if current_time - start_time >= status_duration:
                over_running = False
            

            pygame.display.flip()

    def demander_nom(self):
        nom_saisi = ""
        typing_running = True
        
        while typing_running:
            background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
            self.screen.blit(background, (0,0))
            
            prompt_text = self.titlefont.render("Tu t'appelle ? ", True, (255, 255, 255))
            cmd_text = self.font.render("(Entrée pour valider, Echap pour annuler)", True, (255, 255, 255))
            name_display = self.titlefont.render(nom_saisi + "_", True, (255, 200, 100))
            
            self.screen.blit(prompt_text, (self.screen.get_width() // 2 - prompt_text.get_width() // 2 +50, 70))
            self.screen.blit(cmd_text, (self.screen.get_width() // 2 - prompt_text.get_width() // 2, 250))
            self.screen.blit(name_display, (self.screen.get_width() // 2 - name_display.get_width() // 2, 350))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    typing_running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:  
                        if nom_saisi.strip() != "":
                            self.joueur.name = nom_saisi 
                        typing_running = False
                    
                    elif event.key == pygame.K_ESCAPE: 
                        typing_running = False 
                    
                    elif event.key == pygame.K_BACKSPACE:
                        nom_saisi = nom_saisi[:-1]
                    
                    else:
                        if len(nom_saisi) < 15:
                            nom_saisi += event.unicode

            pygame.display.flip()

    def save_score(self):
        new_data = {
            "nom": self.joueur.name,
            "score": self.joueur.get_score()
        }
        filename = "scoreHistory.json"
        
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                try:
                    history = json.load(file)
                except json.JSONDecodeError:
                    history = [] 
        else:
            history = []

        history.append(new_data)
        
        history = sorted(history, key=lambda x: x['score'], reverse=True)

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4, ensure_ascii=False)

    def afficher_scores(self):
        pygame.display.set_caption("Tableau des Scores")

        cosmos_img = pygame.image.load(f"artwork/{0}/cosmoshappy.png").convert_alpha()
        pluto_img = pygame.image.load(f"artwork/{0}/plutohappy.png").convert_alpha()


        background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
        self.screen.blit(background, (0,0))

        character_size = 200
        cosmos_img = pygame.transform.smoothscale(cosmos_img, (character_size, character_size))
        pluto_img = pygame.transform.smoothscale(pluto_img, (character_size, character_size))

        cosmos_pos = (self.screen.get_width() // 2 + 300 , self.screen.get_height() // 2 - character_size // 2 + 200)
        pluto_pos = (self.screen.get_width() // 2 - 500, self.screen.get_height() // 2 - character_size // 2 + 200)


        filename = "scoreHistory.json"
        scores = []

        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                try:
                    scores = json.load(file)
                except json.JSONDecodeError:
                    scores = []

        top_scores = scores[:10]

        button_width, button_height = 250, 60
        Bback = pygame.Rect(
            self.screen.get_width() // 2 - button_width // 2,
            self.screen.get_height() - 100,
            button_width,
            button_height
        )

        showing_scores = True
        while showing_scores:
            background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))
            self.screen.blit(background, (0,0))
            
            title = self.consignefont.render("TOP 10 SCORES", True, (255, 200, 100))
            self.screen.blit(title, (self.screen.get_width() // 2 - title.get_width() // 2, 20))

            for i, entry in enumerate(top_scores):
                color = (255, 255, 255)
                if i == 0: color = (255, 215, 0) 
                elif i == 2: color = (205, 127, 50) 

                txt_name = self.font.render(f"{i+1}. {entry['nom']}", True, color)
                txt_score = self.font.render(str(entry['score']), True, color)
                
                y_pos = 125 + i * 45
                self.screen.blit(txt_name, (self.screen.get_width() // 2 - 250, y_pos))
                self.screen.blit(txt_score, (self.screen.get_width() // 2 + 150, y_pos))

            mouse_pos = pygame.mouse.get_pos()
            hover = Bback.collidepoint(mouse_pos)
            color_btn = (200, 50, 50) if hover else (150, 30, 30)
            
            pygame.draw.rect(self.screen, color_btn, Bback, border_radius=12)
            back_text = self.font.render("RETOUR", True, (255, 255, 255))
            self.screen.blit(back_text, (Bback.centerx - back_text.get_width()//2, Bback.centery - back_text.get_height()//2))

            self.screen.blit(cosmos_img, cosmos_pos)
            self.screen.blit(pluto_img, pluto_pos)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    showing_scores = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Bback.collidepoint(event.pos):
                        showing_scores = False 

            pygame.display.flip()
       


if __name__ == "__main__":
    launcher = GameLauncher()
    launcher.acceuil()
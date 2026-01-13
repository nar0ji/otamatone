class Joueur:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.lives = 3

    def get_name(self):
        return self.name
    
    def set_name(self, name):
        self.name = name

    def get_score(self):
        return self.score
    
    def get_lives(self):
        return self.lives

    def add_score(self, points):
        self.score += points

    def lose_life(self):
        if self.lives > 0:
            self.lives -= 1
import pygame
from pyvidplayer2 import Video

class Vid1:
    def __init__(self, screen):
        self.screen = screen
        pygame.display.set_caption("Le commencement")

        self.clock = pygame.time.Clock()

        self.vid = Video(r"artwork/video/start.mp4")
        self.vid.change_resolution(700)

        self.start_time = pygame.time.get_ticks()


    def run(self):
        while self.vid.active:
            key = None

            current_time = pygame.time.get_ticks()

            if current_time - self.start_time >= 17000:
                self.vid.stop()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    # 3. close video when done to release resources
                    self.vid.close()
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    key = pygame.key.name(event.key)

            # your program frame rate does not affect video playback
            self.clock.tick(60)

            if key == "return":
                self.vid.stop()

            # 2. draw the self.video to the given surface, at the given position

            # with force_draw=False, only new frames will be drawn, saving
            # resources by not drawing already existing frames

            self.vid.draw(self.screen, (0, 0), force_draw=False)

            pygame.display.update()

class Vid2:
    def __init__(self, screen):
        self.screen = screen
        pygame.display.set_caption("La fin")

        self.clock = pygame.time.Clock()

        self.vid = Video(r"artwork/video/end.mp4")
        self.vid.change_resolution(700)

        self.start_time = pygame.time.get_ticks()


    def run(self):
        while self.vid.active:
            key = None

            current_time = pygame.time.get_ticks()

            if current_time - self.start_time >= 13000:
                self.vid.stop()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    # 3. close video when done to release resources
                    self.vid.close()
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    key = pygame.key.name(event.key)

            # your program frame rate does not affect video playback
            self.clock.tick(60)

            if key == "return":
                self.vid.stop()

            # 2. draw the self.video to the given surface, at the given position

            # with force_draw=False, only new frames will be drawn, saving
            # resources by not drawing already existing frames

            self.vid.draw(self.screen, (0, 0), force_draw=False)

            pygame.display.update()


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1200, 700))
    game = Vid1(screen)
    game.run()
    pygame.quit()

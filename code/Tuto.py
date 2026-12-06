import pygame

class Tuto:
    def __init__(self,window):

        self.image = pygame.image.load("asset/tuto.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (600, 450))
        self.running:bool
        self.window = window
        self.run()

    def run(self):
        self.running = True
        while self.running:
            self.window.blit(self.image,(250,75))
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN: 
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
            pygame.display.flip()
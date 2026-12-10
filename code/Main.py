from Game import *
from Acceuil import Ecran_Mort

# Gestion de window pygame
pygame.init()
window_width, window_height = 1100,600 
window = pygame.display.set_mode((window_width, window_height),pygame.FULLSCREEN | pygame.SCALED, vsync=1)
pygame.display.set_caption("hiver")     
clock = pygame.time.Clock() #.tick(60)/////// # limiter a 60 fps
running = True
play_joystick= False
while True:
    game = Game(window,running,play_joystick)
    game.run()
    score = game.time.phase
    print("fin avec un score de: "+str((score-1)//2))
    mort = Ecran_Mort(window,score)
    mort.run()
import pygame
from Outils import draw_text_bg

class Notif (pygame.sprite.Sprite):
    group_notif:pygame.sprite.Group = pygame.sprite.Group()
    window = None #Variable de class
    def __init__(self, text, type):
        super().__init__(Notif.group_notif) #Ajoute automatiquement au group


        self.text = text
        self.type_notif = type
        self.time = 200

    @classmethod #Une methode qui n'a pas besoin d'objet
    def draw(cls): #cls représente la class
        for notif in cls.group_notif:
            notif.verify_time()
            color_bd,color_bg = notif.choose_color()
            draw_text_bg(cls.window,color_bg,pygame.Rect(875,35,200,50),notif.text,880,55,bd=True,color_bd=color_bd,text_size=15)

    @classmethod
    def draw_menu(cls):
        if not cls.group_notif:
            Notif("  Presse E ou Echap pour quitter",2)

    def choose_color(self):
        if self.type_notif==0: #Error
            color_bg = (65, 20, 25)
            color_bd = (235, 65, 75)
        elif self.type_notif == 1:
            color_bg = (70, 45, 15)
            color_bd = (255, 175, 30)
        elif self.type_notif == 2:
            color_bg = (20, 45, 70)
            color_bd = (60, 175, 245)
        else:
            color_bg = (20, 60, 40)
            color_bd = (50, 215, 120)
        return color_bd,color_bg            

    def verify_time(self):
        self.time -=1
        if self.time<=0:
            self.kill()
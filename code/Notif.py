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
    def draw(cls,menu=False): #cls représente la class
        if menu :
            draw_text_bg(cls.window,(28, 33, 43),pygame.Rect(880,35,250,50),"  Presse E ou Echap pour quitter",880,55,bd=True,color_bd=(100, 112, 130),text_size=12,notif=True)
        for notif in cls.group_notif:
            notif.verify_time()
            color_bd,color_bg = notif.choose_color()
            if notif.time > 178:
                x_pos = 880+(notif.time-178)*10 #effet glissé
                draw_text_bg(cls.window,color_bg,pygame.Rect(x_pos-5,35,200,50),notif.text,x_pos,55,bd=True,color_bd=color_bd,text_size=12,notif=True)
            else:
                draw_text_bg(cls.window,color_bg,pygame.Rect(875,35,200,50),notif.text,880,55,bd=True,color_bd=color_bd,text_size=12,notif=True)



    def choose_color(self):
        if self.type_notif==0: #Error
            color_bg = (65, 20, 25)
            color_bd = (235, 65, 75)
        elif self.type_notif == 1: #danger
            color_bg = (70, 45, 15)
            color_bd = (255, 175, 30)
        elif self.type_notif == 2: #info
            color_bg = (20, 45, 70)
            color_bd = (60, 175, 245)
        else:                      #cool
            color_bg = (20, 60, 40)
            color_bd = (50, 215, 120)
        return color_bd,color_bg            

    def verify_time(self):
        self.time -=1
        if self.time<=0:
            self.kill()
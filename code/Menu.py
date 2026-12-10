import pygame
from ActionMenu import Action
from Outils import draw_money
from Notif import Notif

def upgrade_wall(direction): # Autre fichiers
    print("ameliorer le mur"+direction)

class Menu ():
    def __init__(self,window,pieces,group_rampart,player,home):

        self.window = window
        self.nbr_column = 2
        self.nbr_buttons = 0
        self.buttons_size = {"width":120,
                             "height":80,
                             "external_margin":10,
                             "internal_margin":8}
        # Centrer le menu
        self.startx = self.window.get_width()//2 - 2* (self.buttons_size["width"]+self.buttons_size["internal_margin"]) + self.buttons_size["external_margin"]
        self.starty = self.window.get_height()//2 - 2* (self.buttons_size["height"]+self.buttons_size["internal_margin"]) + self.buttons_size["external_margin"]
        self.width = self.buttons_size["width"]*4 + self.buttons_size["internal_margin"]*3 + self.buttons_size["external_margin"]*2
        self.height = self.buttons_size["height"]*4 + self.buttons_size["internal_margin"]*3 + self.buttons_size["external_margin"]*2 

        self.group_rampart = group_rampart
        self.rampart = {}
        for rampart in group_rampart:
            #rampart.name => mur_1...mur_14
            self.rampart[rampart.name] = rampart

        self.home = home
        self.piece = pieces
        self.player = player
        self.action = Action(window,pieces,group_rampart,player,home)
        
        self.list_buttons = self.create_buttons()


    def create_buttons(self): # Creer les bouttons aux bonnes coordonnées
        list_buttons = []
        buttons_to_create = [
            {"text": "Soigner la\nmaison: +10 PV\nCoute 20$\n", "action": lambda: self.action.healing_home()}, # lambda => permet de stocker des fonction et non leur resultats
            {"text": "Ameliorer\ntous les murs:\n -140$\n", "action": lambda : self.action.upgrade_all_ramparts(self.group_rampart)},
            {"text": "Soigner\ntous les murs:\n -80$\n", "action": lambda : self.action.heal_all_ramparts(self.group_rampart)},
            {"text": "Reconstruire\ntous les murs:\n -300$\n", "action": lambda : self.action.resurect_all_rampart(self.group_rampart)},
            {"text": "Accélerer\n le joueur\n -50$\n", "action": lambda : self.action.accelerate_player(self.player)},
            {"text": "Soigner\n le joueur\n -50$\n", "action": lambda : self.action.health_player(self.player)}

            #Text dynamique plus bas


            
        ] #A remplir à la main

        width,height = self.buttons_size["width"],self.buttons_size["height"]
        external_margin,internal_margin = self.buttons_size["external_margin"],self.buttons_size["internal_margin"]
        x,y = self.startx,self.starty
        cpt = 1

        for btn in buttons_to_create:
            button = Button(cpt,x,y,width,height,btn["text"],btn["action"])
            list_buttons.append(button)
            x += width + internal_margin
            if cpt % self.nbr_column == 0: # Pour gérer le nombre de boutons par ligne
                y += height + internal_margin
                x = self.startx
            cpt +=1
        return list_buttons

    def open_menu(self):
        print("menu ouvert")
        open = True
        while open :
            Notif.draw(menu=True)
            draw_money(self.window,self.piece.quantity)
            pos_souris = 0,0
            for event in pygame.event.get(): #Ecouter les évenements "uniques"
                if event.type == pygame.KEYDOWN and (event.key == pygame.K_ESCAPE or event.key == pygame.K_e): 
                    open = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #clic gauche
                    pos_souris = event.pos #  position de la souris => (x,y)
                    # Ajouter le survol de la souris

            #dessiner les bouttons et voir si il sont cliquer
            pygame.draw.rect(self.window, (15, 23, 42), [self.startx-self.buttons_size["external_margin"], self.starty-self.buttons_size["external_margin"], self.width,self.height])
            pygame.draw.rect(self.window, (56, 189, 248), [self.startx-self.buttons_size["external_margin"], self.starty-self.buttons_size["external_margin"], self.width,self.height],2)
            for btn in self.list_buttons:

                btn.draw(self.window)
                if btn.rect.collidepoint(pos_souris):
                    btn.action()
            pygame.display.flip()
        print("menu fermé")
                    


class Button ():
    def __init__(self,id,x,y,width,height,text,action):
        self.rect = pygame.Rect(x,y,width,height)
        self.text = text
        self.action = action
        self.id = id
        self.police = pygame.font.SysFont("arial", 16, bold=True)

    def draw(self,window,background = (30, 58, 95),color_text = (240, 244, 248)):
        
        pygame.draw.rect(window,background, self.rect)

        lignes = self.text.split("\n")
        hauteur_l = self.police.get_linesize()

        y = self.rect.centery - (len(lignes)*hauteur_l)//2 + hauteur_l//2
        for i, ligne in enumerate(lignes):
            text = self.police.render(ligne, True, color_text)
            y += i * hauteur_l
            texte_rect = text.get_rect(center=(self.rect.centerx,y)) #dessiner au centre
            window.blit(text, texte_rect)

    def change_text(self,text):
        self.text = text
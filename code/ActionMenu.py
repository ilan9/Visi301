import pygame
from Notif import Notif

class Action ():
    def __init__(self,window,ressources,group_rampart,player,home):
        self.window = window
        self.ressources = ressources
        self.group_rampart = group_rampart
        self.player = player
        self.home = home

    def healing_home(self):
        if self.ressources.quantity > 20:
            self.ressources.reduce(20)
            self.home.healing(10)
            Notif("Maison soigné",4)
        else:
            Notif("Vous n'avez plus assez d'argent",0)

    def upgrade_rampart(self,rampart):
        if self.ressources.quantity > 50:
            self.ressources.reduce(50)
            rampart.life_max += 50
            Notif("Rempart Amélioré",4)
        else:
            Notif("Vous n'avez plus assez d'argent",0)

    def upgrade_all_ramparts(self,ramparts):
            if self.ressources.quantity >= 140:
                self.ressources.reduce(140)
                for rampart in ramparts:
                    rampart.life_max += 10
                    rampart.life +=10
                Notif("Remparts Améliorés",4)
            else:
                Notif("Vous n'avez plus assez d'argent",0)
    

    def heal_all_ramparts(self,ramparts):
        if self.ressources.quantity >= 80:
            self.ressources.reduce(80)
            for rampart in ramparts:
                rampart.healing(10)
            Notif("Rempart Soignés",4)
        else:
            Notif("Vous n'avez plus assez d'argent",0)

    def resurect_all_rampart(self,ramparts):
        if self.ressources.quantity >= 300:
            self.ressources.reduce(300)
            cpt = 0
            for rampart in ramparts:
                if rampart.life <= 0:
                    rampart.resurrect()
                    cpt+=1
            if cpt == 0:
                Notif("Aucun remparts à reconstruire",1)
            else:
                self.ressources.reduce(300)
                Notif(str(cpt)+" remparts reconstruit",3)
        else:
            Notif("Vous n'avez plus assez d'argent",0)

    def accelerate_player(self,player):
        if self.ressources.quantity >= 50:
            self.ressources.reduce(50)
            player.velocity += 0.35
            Notif("Vitesse augmenté",4)
        else:
            Notif("Plus assez d'argent",0)

    def health_player(self,player):
        if self.ressources.quantity >= 50:
            self.ressources.reduce(50)
            player.health += 20
            player.health = min(player.max_health,player.health)
            Notif("Joueur soigné",4)
        else:
            Notif("Plus assez d'argent",0)
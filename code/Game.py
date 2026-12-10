import pygame
import pytmx #pour lire Tiled

from Time import Time
from Player import Player
from Camera import Camera
from Home import Home, Wall, Wall_destructible
from Spawner import golem_spawner, monster_spawner
from Ressources import Ressources, Farm
from Defense import Boulet, Laser, Canon, Canon_laser
from Menu import Menu
from Acceuil import Acceuil,Ecran_Mort
from Draw import Draw
from MenuTour import MenuTour
from Outils import distance
from Notif import Notif
from Tuto import Tuto

class Game:
    def __init__(self,window,running,play_joystick):

        self.window_width, self.window_height = window.get_width(),window.get_height() 
        self.window = window

        self.running = running

        self.play_joystick= play_joystick
        
        #musique :
        pygame.mixer.music.load("asset/Solar Winds Horror Atmosphere.wav")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

        #manette
        if self.play_joystick:
            pygame.joystick.init()
            joy = pygame.joystick.Joystick(0)
            joy.init()

        #écran d'acceuil :
        acceuil = Acceuil(self.window)
        acceuil.run()
        
        #carte :
        self.draw = Draw(self.window)
        self.load_map("Tiled/test_carte.tmx")

        #notif:
        Notif.window = self.window
        
        #entités et groupes :
        self.time = Time()
        self.camera = Camera(self.map_width, self.map_height, self.window_width, self.window_height)
        self.layer_night = pygame.Surface((self.window_width*2, self.window_height*2)) #Obligé de mettre *2 pour le mode fullscreen 
        self.layer_night.fill((0,0,30))
        
        self.group_monster = pygame.sprite.Group()# Comme une liste mais les methode de monstre s'utilise direct sur group (voir update)
        self.defense_group = pygame.sprite.Group()
        self.projectiles_group = pygame.sprite.Group()
        self.menu_tower_tab = []
        
        self.player = Player(
            350, 350, self.map_width, self.map_height, self.group_wall, self.group_monster, self.group_wall_destructible,
            self.group_wood, self.group_stone, self.time,self.play_joystick
        )
        self.pieces = Ressources()
        self.menu = Menu(self.window, self.pieces,self.group_all_ramparts, self.player, self.home)
        self.tuto = Tuto(self.window)



        self.menu_tower_tab.append( MenuTour(self.window,self.pieces,"Tour Nord-Ouest", 577, 734, self.defense_group,self.play_joystick))
        self.menu_tower_tab.append( MenuTour(self.window,self.pieces,"Tour Nord-Est",1152, 734, self.defense_group,self.play_joystick))
        self.menu_tower_tab.append( MenuTour(self.window,self.pieces,"Tour Sud-Ouest", 577, 1246, self.defense_group,self.play_joystick))
        self.menu_tower_tab.append( MenuTour(self.window,self.pieces,"Tour Sud-Est",1152, 1246, self.defense_group,self.play_joystick))
        
        #spawn :
        self.last_spawn_time = 0
        self.base_spawn_delay = 1000
        
        
        #debug SERT A RIEN POUR L'INSTANT :
        self.debug = False
        
    def load_map(self, tmx_path) :
        self.tmx_data = pytmx.util_pygame.load_pygame("Tiled/test_carte.tmx") # charger la carte
        self.map_width = self.tmx_data.width * self.tmx_data.tilewidth
        self.map_height = self.tmx_data.height * self.tmx_data.tileheight

        self.group_wall = pygame.sprite.Group()
        self.group_wall_destructible = pygame.sprite.Group()
        self.group_all_ramparts = pygame.sprite.Group() #Contient les rampart vivant et mort pour les réanimer
        self.group_wood = pygame.sprite.Group()
        self.group_stone = pygame.sprite.Group()
        self.wood = Ressources()
        self.stone = Ressources()
        self.home = None
        
        # Recuperer les objets sur la carte Tiled
        for layer in self.tmx_data.objects:
            if layer.type == "Wall":
                wall = Wall(pygame.Rect(layer.x,layer.y,layer.width,layer.height))
                self.group_wall.add(wall)
            elif layer.type == "Home":
                self.home = Home(pygame.Rect(layer.x,layer.y,layer.width,layer.height))
            elif layer.type == "rempart":
                wall_destructible = Wall_destructible(pygame.Rect(layer.x,layer.y,layer.width,layer.height),layer,self.tmx_data, self.group_wall, self.group_wall_destructible)
                self.group_wall_destructible.add(wall_destructible)
                self.group_wall.add(wall_destructible)
                self.group_all_ramparts.add(wall_destructible)
            elif layer.type == "Wood":
                farm_wood = Farm(pygame.Rect(layer.x,layer.y,layer.width,layer.height), self.wood)
                self.group_wood.add(farm_wood)
            elif layer.type == "Stone":
                farm_stone = Farm(pygame.Rect(layer.x,layer.y,layer.width,layer.height), self.stone)
                self.group_stone.add(farm_stone)
        
    def events(self) :
        for event in pygame.event.get(): #Ecouter les évenements "uniques"
            
            if event.type == pygame.QUIT:
                self.running = False # Pour quitter proprement

            #Touche du joystick
            if self.play_joystick:
                
                if event.type==pygame.JOYBUTTONDOWN: # Detecter TOUTES les touches pressées
                    msg = f"Bouton {event.button}"
                    print(msg)
                    if event.button == 3:
                        self.running = False

                    elif event.button == 0: # Soigner les murs avec les pieces.
                        if self.pieces.quantity >= 10 :
                            for rampart in self.group_wall_destructible:
                                rampart.healing(2)
                            self.pieces.quantity -= 10
                            Notif("   Mur soigné: -10$",4)

                    elif event.button == 4:
                        self.menu.open_menu()
                    elif event.button==5:
                        tower_menu = distance(self.menu_tower_tab,self.player.rect.x,self.player.rect.y)
                        if tower_menu:
                            tower_menu.run()

            #Touches du clavier
            if event.type == pygame.KEYDOWN: # Detecter TOUTES les touches pressées
                if event.key == pygame.K_p: # Changer de phase
                    self.time.change_phase() # Cf: Time.py
                    
                elif event.key == pygame.K_F1:
                    self.running = False
                    
                elif event.key == pygame.K_m: # Faire apparaitre un monstre
                    monster_spawner(self.group_monster, self.map_width, self.map_height, self.group_wall, self.home, self.group_wall_destructible, self.pieces)
                    Notif("Apparition manuel de monstre",2)
                    
                elif event.key == pygame.K_r: # Soigner la maison avec les pieces.
                    if self.pieces.quantity >= 10 :
                        self.home.healing(10)
                        self.pieces.quantity -= 10
                elif event.key == pygame.K_w: # Soigner les murs avec les pieces.
                    if self.pieces.quantity >= 10 :
                        for rampart in self.group_wall_destructible:
                            rampart.healing(2)
                        self.pieces.quantity -= 10
                elif event.key == pygame.K_e:
                    if self.player.islife:
                        self.menu.open_menu()
                elif event.key == pygame.K_t :
                    if self.player.islife:
                        tower_menu = distance(self.menu_tower_tab,self.player.rect.x,self.player.rect.y)
                        if tower_menu:
                            tower_menu.run()
                elif event.key == pygame.K_ESCAPE:
                    self.tuto.run() #Ouvrir le tuto
     
    def update_spawns(self, current_time):
        if self.time.phase % 2 == 0:  # Pendant la nuit
            if (self.time.phase // 2) % 2 == 1:
                delay = self.base_spawn_delay / (1.15 ** (self.time.phase / 2))
                if current_time - self.last_spawn_time >= delay:
                    monster_spawner(self.group_monster, self.map_width, self.map_height, self.group_wall, self.home, self.group_wall_destructible, self.pieces)
                    self.last_spawn_time = current_time
            else:
                # Nuit paire
                delay = (self.base_spawn_delay * 2.5) / (1.15 ** (self.time.phase / 2))
                if current_time - self.last_spawn_time >= delay:
                    golem_spawner(self.group_monster, self.map_width, self.map_height, self.group_wall, self.home, self.group_wall_destructible, self.pieces)
                    self.last_spawn_time = current_time
        else:
            for monster in self.group_monster.sprites():
                monster.dead_anim(False)
                       
    def check_collisions(self) :
        for boulet in self.projectiles_group :
            hurt_monsters = pygame.sprite.spritecollide(boulet, self.group_monster, False)
        
            for monster in hurt_monsters :
                monster.hurt(boulet.damage)
                if type(boulet) == Boulet :
                    boulet.kill()
                
    def update(self) :
        current_time = pygame.time.get_ticks()
        
        self.player.update()
        self.time.update()
        self.layer_night.set_alpha(self.time.opacity)
        self.camera.update(self.player)
        self.group_monster.update() # Update tous les monstre du groupe
        self.defense_group.update(self.group_monster, self.projectiles_group)
        self.projectiles_group.update()
        
        self.check_collisions()
        self.update_spawns(current_time)

        #Fin du jeu
        if self.home.life <=0 :
            self.running = False
        
    def render(self) :
        # Afficher la carte
        self.draw.map(self.tmx_data,self.camera)        

        # les entitées/sprites
        self.draw.sprite(self.layer_night,(0,0)) # Il fait plsu sombre la nuit
        if self.player.islife:
            self.draw.sprite(self.player.image, self.camera.apply(self.player.rect.x, self.player.rect.y))

        # les group de sprite
        self.draw.group_sprite(self.group_monster, self.camera)
        self.draw.group_sprite(self.defense_group, self.camera)
        self.draw.group_sprite(self.projectiles_group, self.camera)

        #Vie des rempart
        self.draw.group_rampart(self.group_wall_destructible,self.camera)

        Notif.draw()

        #debug
        debug = False
        if debug:
            self.draw.element_debug(self.home,self.camera)
        
        self.draw.text(self.home, self.group_wall_destructible, self.player, self.pieces, self.wood, self.stone, self.time, self.window_width, self.window_height)
        self.draw.draw_money(self.window,self.pieces.quantity)
        
        pygame.display.flip()
        
    def run(self) :
        Notif("Presse ECHAP ",0)
        while self.running :
            self.events()
            self.update()
            self.render()
        
        














    
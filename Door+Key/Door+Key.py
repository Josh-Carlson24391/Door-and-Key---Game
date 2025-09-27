import pygame
from pygame.locals import *
from player import *
from objects import *
import sys
import random
import time
pygame.init()
vec = pygame.math.Vector2  # 2 for two dimensional
random.seed(time.time())
HEIGHT = 800
WIDTH = 800
FPS = 60
global SCORE
SCORE = 0
FramePerSec = pygame.time.Clock()


#Stores the sprites that comprise a level, and stores an index

class Level():
    def __init__(self, platforms, keys, doors, number, name):
        self.platforms = platforms
        self.name = name
        self.keys = keys
        self.doors = doors
        self.number = number
        self.sprite_list = pg.sprite.Group()
        self.sprite_list.add(self.platforms)
        self.sprite_list.add(self.keys)
        self.sprite_list.add(self.doors)
    def update_platforms(self, platform):
        self.platforms.add(platform)
        self.sprite_list = pg.sprite.Group()
        self.sprite_list.add(self.platforms)
        self.sprite_list.add(self.keys)
        self.sprite_list.add(self.doors)
        
    

class DoorAndKey():
    def __init__(self):
        self.displaysurface = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Door + Key")
        self.player = Player(50,750)
        self.floor = Platform(0, 800, 800, 10)
        self.player_sprite = pygame.sprite.Group(self.player)
        self.levels = []

        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.floor)
        self.all_sprites.add(self.player)

        #THEORETICALLY WORKS?
        #Impliment Check for current level:
        
        #STORE A CURRENT LEVEL INDEX
        self.current_level_index = 1

        """
        Level Definition:

        All levels must have at least one platform, one door, and one key
        
        
        """
        #LEVEL 1 
        level_1_platforms = pg.sprite.Group()
        level_1_keys = pg.sprite.Group()
        level_1_doors = pg.sprite.Group()
        
        #Platform Definition
        level_1_plat1 = Platform(50, 700, 200, 20)  
        level_1_plat2 = Platform(80, 500, 200, 20)
        level_1_platforms.add(level_1_plat1)
        level_1_platforms.add(level_1_plat2)

        #Key Definition
        level_1_key = Key(100, 600)
        level_1_key2 = Key(200, 650)
        level_1_keys.add(level_1_key)
        level_1_keys.add(level_1_key2)
        level_1_platforms.add(level_1_key)
        level_1_platforms.add(level_1_key2)

        #Key list for door object
        level_l_key_list = [level_1_key, level_1_key2]

        #Door Definition
        level_1_door = Door(200, 480, level_l_key_list)
        level_1_doors.add(level_1_door)

        #Level Definition
        self.level_1 = Level(level_1_platforms, level_1_keys, level_1_doors, 1, "Tutorial")
        self.levels.append(self.level_1)
        #END LEVEL 1

        #LEVEL 2
        level_2_platforms = pg.sprite.Group()
        level_2_keys = pg.sprite.Group()
        level_2_doors = pg.sprite.Group()

        #Platform Definition
        level_2_plat1 = Platform(80, 700, 200, 20)  
        level_2_plat2 = Platform(280, 500, 150, 20)
        level_2_platforms.add(level_2_plat1)
        level_2_platforms.add(level_2_plat2)


        #Key Definition:
        level_2_key = Key(280 + 50, 500 - 50)
        level_2_keys.add(level_2_key)
        level_2_platforms.add(level_2_key)
    

        #Door Definition:
        level_2_door = Door(400,790, level_2_keys)
        level_2_doors.add(level_2_door)

        #Level Defintion
        self.level_2 = Level(level_2_platforms, level_2_keys, level_2_doors, 2, "Level 1")
        self.levels.append(self.level_2)
        #END LEVEL 2


        #LEVEL 3
        level_3_platforms = pg.sprite.Group()
        level_3_keys = pg.sprite.Group()
        level_3_doors = pg.sprite.Group()

        #Platform Definition
        level_3_plat1 = Platform(80, 500, 200, 20)  
        level_3_plat2 = Platform(280, 700, 150, 20)
        level_3_plat3 = Platform(380, 350, 80, 20)
        level_3_platforms.add(level_3_plat1)
        level_3_platforms.add(level_3_plat2)
        level_3_platforms.add(level_3_plat3)

        #Key Definition:
        level_3_key = Key(280 + 50, 500 - 50)
        level_3_keys.add(level_3_key)
        level_3_platforms.add(level_3_key)

        #Door Definition:
        level_3_door = Door(80 + 20, 790, level_3_keys)
        level_3_doors.add(level_3_door)

        #Level Defintion
        self.level_3 = Level(level_3_platforms, level_3_keys, level_3_doors, 3, "Level 2")
        self.levels.append(self.level_3)
        #END LEVEL 3

        self.current_level = self.level_1
        

        
        

    def main(self):
        #Runtime Variable 
        Running = True
        key_col_index = 0
        #Setup Font
        font = pg.font.SysFont("comicsansms", 30) 
        small_font = pg.font.SysFont("comicsansms", 20) 

        while Running:
            self.all_sprites.remove(self.current_level.sprite_list)
            #print(f"Current Level Name {self.current_level.name}")

            #Check if player has beat level:
            if self.player.win:
                print(f"Current Level: {self.current_level_index}")
                self.current_level_index += 1
                print(f"Next Level: {self.current_level_index}")
                self.player.pos = (50, 750)
                for level in self.levels:
                    if level.number == self.current_level_index:
                        print(level.name)
                        self.current_level = level


            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        Running = False
                    if event.key == K_SPACE:
                        self.player.jump(self.current_level.platforms)
                if event.type == KEYUP:
                    if event.key == K_SPACE:
                        self.player.cancel_jump(self.current_level)
            

            
            
            #print(player.rect.bottomleft)
            if self.player.rect.bottomleft[1] >= HEIGHT:
                #print(SCORE)
                #TURN OFF FOR DEBUGGING
                self.player.rect.top = 0

            key_horizontal_collision = False

            key_verticle_collision = (self.player.rect.bottom == list(self.current_level.keys)[0].rect.top or self.player.rect.top == list(self.current_level.keys)[0].rect.bottom)
            
            
            

                
            #ADD CODE TO SWITCH CURRENT LEVEL BASED ON CONDITIONS

            for door in self.current_level.doors:
                door.update()
            

            self.current_level.update_platforms(self.floor)

            #PROBLEM LINE BELOW::
            self.all_sprites.add(self.current_level.sprite_list)
            #PROBLEM ABOVE

            self.displaysurface.fill((100,100,100))
            
            #Updates player with current level
            self.player.move()
            self.player.update(self.player, self.current_level.sprite_list, self.current_level.keys, self.current_level.doors, self)
            


            for entity in self.all_sprites:
                self.displaysurface.blit(entity.surf, entity.rect)
            
            title_surface = font.render(f"-- {self.current_level.name} --", True, (255, 255, 255))
            title_rect = title_surface.get_rect(center=(WIDTH // 2, 30))
            self.displaysurface.blit(title_surface, title_rect)

            key_count = 0
            for key in self.current_level.keys:
                key_count += 1
            
            collected_count = 0
            for key in self.current_level.keys:
                if key.collected == True:
                    collected_count += 1

            title_surface = small_font.render(f"Key's Captured: {collected_count}/{key_count}", True, (255, 255, 255))
            title_rect = title_surface.get_rect(topleft = (0, 0))
            self.displaysurface.blit(title_surface, title_rect)


            #print()
            pygame.display.update()
            FramePerSec.tick(FPS)






play = DoorAndKey()
play.main()


#plat_gen(platforms)


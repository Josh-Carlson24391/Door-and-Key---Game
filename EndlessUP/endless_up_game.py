import pygame
from pygame.locals import *
from player import *
from platform_class import *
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

displaysurface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game")




player = Player(50,750)
floor = Platform(0, 800, 800, 20)

player_sprite = pygame.sprite.Group(player)
platforms = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

platforms.add(floor)
all_sprites.add(floor)
all_sprites.add(player)

def check(platform, platforms):
    print("CHECKING")
    if pygame.sprite.spritecollideany(platform,platforms):
        print("Collision Detected:")
        return True
    else:
        print("GOOD TO GO")
        
        
        
        for entity in platforms:
            if entity == platform:
                #continue
                platform_offset = 50
                top_collision = (abs(platform.rect.top - entity.rect.bottom) < platform_offset) and (abs(platform.rect.bottom - entity.rect.top) < platform_offset)
                side_collision =(abs(platform.rect.right - entity.rect.left) < platform_offset and abs(platform.rect.left - entity.rect.right) < platform_offset )

                if (top_collision or side_collision):
                    print(platform.rect.top, entity.rect.top)
                    return True
        
        return False
#CREATE A GAME CLASS AND MOVE CODE INTO THAT GOOFBALL
#i = 0
def plat_gen(platforms):
    while len(platforms) <= 8 :
        #if (len(platforms) >= 7):
           # i += 1
            #print(i)
        width = random.randrange(50,100)
        p  = Random_Platform()
        collided = True
        while collided:
            p = Random_Platform()
            p.rect.center = (random.randrange(0, WIDTH - p.width),
                             random.randrange(-50, 0))
            collided = check(p, platforms) 
            #print(f"PROBLEM: {p.rect.center}")
            #print(check(p,platforms)) 
            #print(f"NUM PLATFORMS: {len(platforms)}")
            #for platform in platforms:
                #print(platform.rect.center)
    
        platforms.add(p)
        all_sprites.add(p)
    #print("FINISHED")


offset = 800
for x in range(random.randint(8, 10)):
    pl = Random_Platform()
    offset -= 100
    pl.recenter(random.randint(0,WIDTH), offset)
    platforms.add(pl)
    all_sprites.add(pl)

#plat_gen(platforms)

Running = True
while Running:
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                Running = False
            if event.key == K_UP:
                player.jump(platforms)
        if event.type == KEYUP:
            if event.key == K_UP:
                player.cancel_jump(platforms)
    #modify this to also scroll back down
    if player.rect.top <= HEIGHT / 3:
        player.pos.y += abs(player.vel.y)
        for plat in platforms:
            plat.rect.y += abs(player.vel.y)
            if plat.rect.top >= HEIGHT:
                plat.kill()
    #print(player.rect.bottomleft)
    if player.rect.bottomleft[1] >= HEIGHT:
        print(SCORE)
        #TURN OFF FOR DEBUGGING
        player.rect.top = 0
        displaysurface.fill((0,0,0))
        player.move()
        player.update(player, platforms)
        for entity in all_sprites:
            displaysurface.blit(entity.surf, entity.rect)
        pygame.display.update()
        
        Running = False
        

    displaysurface.fill((0,0,0))
    player.move()
    player.update(player, platforms)
    plat_gen(platforms)
    for entity in all_sprites:
        displaysurface.blit(entity.surf, entity.rect)
 
    pygame.display.update()
    FramePerSec.tick(FPS)
import pygame as pg
from pygame.locals import *

pg.init()
#Screen Dimensions
HEIGHT = 800
WIDTH = 800
#Physics constants
ACC = 0.7
FRIC = -0.12
GRAVITY = 0.5
ANTIJUMP = -0.5
JUMP = -10
vec = pg.math.Vector2


class Player(pg.sprite.Sprite):
    def __init__(self,x, y):
        super().__init__() 
        self.win = False
        self.surf = pg.Surface((10, 20))
        self.surf.fill((0,0,0))
        self.rect = self.surf.get_rect(center = (x, y))
        self.pos = vec((x, y))
        self.vel = vec(0,0)
        self.acc = vec(0,0)
        self.jumping = False

    def move(self):
        #print(self.pos.x, self.pos.y)
        self.acc = vec(0,GRAVITY)
    
        pressed_keys = pg.key.get_pressed()
                
        if pressed_keys[K_LEFT]:
            self.acc.x = -ACC
        if pressed_keys[K_RIGHT]:
            self.acc.x = ACC
        
        self.acc.x += self.vel.x * FRIC
        self.vel += self.acc
        self.pos += self.vel + 0.5 * self.acc

        if self.pos.x > WIDTH:
            self.pos.x = 0
        if self.pos.x < 0:
            self.pos.x = WIDTH

        if self.pos.y >= HEIGHT:
            self.pos.y = HEIGHT
            
        self.rect.midbottom = self.pos
    
    def update(self, player_sp, platforms, keys, doors, game):
        #Reset so only triggers when actively touching the door
        self.win = False
        #self.move()
        #Provides verticle collisions
        hits = pg.sprite.spritecollide(player_sp , platforms, False)
        # --- Move X ---
        #self.rect.centerx = self.pos.x
        hits = pg.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel.x > 0:  # moving right
                self.rect.right = platform.rect.right
                self.vel.x = 0
            elif self.vel.x < 0:  # moving left
                self.rect.left = platform.rect.left
            #self.pos.x = self.rect.centerx
                self.vel.x = 0

        # --- Move Y ---
        #self.rect.centery = self.pos.y
        hits = pg.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel.y > 0:  # falling
                self.rect.bottom = platform.rect.top
                self.jumping = False
                self.vel.y = 0
            elif self.vel.y < 0:  # jumping
                self.rect.top = platform.rect.bottom
                self.jumping = True
                self.vel.y = 0

        
        self.pos = vec(self.rect.center)
            #self.pos.y = self.rect.centery
            
        

        key_hits = pg.sprite.spritecollide(player_sp, keys, False)
        door_hits = pg.sprite.spritecollide(player_sp, doors, False)
        if key_hits:
            for key in keys:
                if pg.sprite.collide_rect(player_sp, key):
                    key.collected = True
                    print(f"Key Collected {key.rect.top} {key.collected}")

        if door_hits:
            for door in doors:
                if pg.sprite.collide_rect(player_sp, door):
                    print(f"smacked door at {door.rect.top}")
                    if door.closed:
                        pass
                    else:
                        self.win = True
                        #print(f"WINNING? : {self.win}")
                        #DOOR IS OPEN AND TOUCHED
                        #print("DOOR OPENED AND TOUCHEDDD")

                        #for key in door.keys:
                            #print(key.collected)
                        #print()
    def jump(self, platforms):
        hits = pg.sprite.spritecollide(self, platforms, False)
        if hits and not self.jumping:
            self.vel.y = -15
            self.jumping = True
    def cancel_jump(self, platforms):
        if self.jumping:
            if self.vel.y < ANTIJUMP:
                self.vel.y = -  ANTIJUMP
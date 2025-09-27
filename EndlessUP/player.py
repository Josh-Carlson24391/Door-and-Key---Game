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
ANTIJUMP = -2.5
JUMP = -50
vec = pg.math.Vector2


class Player(pg.sprite.Sprite):
    def __init__(self,x, y):
        super().__init__() 
        self.surf = pg.Surface((30, 30))
        self.surf.fill((255,40,40))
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
    
    def update(self, player_sp, platforms):
        #Provides verticle collisions
        hits = pg.sprite.spritecollide(player_sp , platforms, False)
        if player_sp.vel.y > 0:
            if hits:
                #stop jumping when you hit something
                self.jumping = False
                self.pos.y = hits[0].rect.top + 1
                self.vel.y = 0
    def jump(self, platforms):
        hits = pg.sprite.spritecollide(self, platforms, False)
        if hits and not self.jumping:
            self.vel.y = -15
            self.jumping = True
    def cancel_jump(self, platforms):
        if self.jumping:
            if self.vel.y < ANTIJUMP:
                self.vel.y = -  ANTIJUMP
import pygame as pg
import random

HEIGHT = 800
WIDTH = 800

class Platform(pg.sprite.Sprite):
    def __init__(self, x, y, w, h):
        super().__init__()
        self.surf = pg.Surface((w,h))
        self.surf.fill((255,255,255))
        self.rect = self.surf.get_rect(bottomleft = (x, y))

class Random_Platform(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.width = random.randint(50,200)
        self.surf = pg.Surface((self.width, 50))
        self.surf.fill((255,random.randint(50,255),0))
        self.rect = self.surf.get_rect(center = (random.randint(0,WIDTH-10), random.randint(0, HEIGHT-30)))

    def recenter(self, x, y):
        self.rect.center = (x, y)

class Key(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.surf = pg.Surface((30,30))
        self.surf.fill((255,255,0))
        self.rect = self.surf.get_rect(bottomleft = (x,y))
        self.collected = False

class Door(pg.sprite.Sprite):
    def __init__(self, x, y, keys):
        super().__init__()
        self.x = x
        self.y = y
        self.keys = keys
        self.surf = pg.Surface((30,40))
        self.surf.fill((50,50,50))
        self.rect = self.surf.get_rect(bottomleft = (x,y))
        self.closed = True
    
    def update(self):
        #Returns true if all of the conditions in all are met
        all_collected = all(key.collected for key in self.keys)
        if all_collected:
            self.open()
        else:
            self.close()
        
    def open(self):
        self.closed = False
    def close(self):
        self.closed = True
import pygame as pg
import random

HEIGHT = 800
WIDTH = 800

class Platform(pg.sprite.Sprite):
    def __init__(self, x, y, w, h):
        super().__init__()
        self.surf = pg.Surface((w,h))
        self.surf.fill((0,200,100))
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
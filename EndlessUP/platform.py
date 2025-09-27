import pygame as pg



class Platform(pg.sprite.Sprite):
    def __init__(self, x, y, w, h):
        super().__init__()
        self.surf = pg.Surface((w,h))
        self.surf.fill((255,0,0))
        self.rect = self.surf.get_rect(bottomleft = (x, y))
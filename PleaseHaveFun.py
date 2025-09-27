import pygame as pg
import pyglet
import kivy

pg.init()

#Game IDEA:
"""Climb upwards as long as possible reaching a new level everytime you reach to top of the screen
Levels are randomly generated consisting of black platforms. Each time you complete a level, it is not a checkpoint
if you fall to the bottom of the screen and do not land on a platform you will start falling from the top of the last level
at the same x,y 
"""






#Notes on syntax
#General shape syntax
#pg.draw.<shape>(screen, color (r,g,b), position (x, y, width, height))

#circles
#pg.draw.circle(screen, rgb, center of circle (x,y), radius, width=0 (filled))

#Lines
#pg.draw.line(screen, color, start pos (x,y), end position (x,y), thickness)

#Key Context
#Keys are stored in pg.K, and can be ascessed as such:
#pg.K_UP, pg.K_a, pg.K_w, pg.K_DOWN, pg.K_0, pg.K_ESCAPE, pg.K_RETURN

#Can check if it is currently held down with the line:
#keys = pg.key.get_pressed()
#if keys[<any pg.K_ >]:



#parameters are width, and height, makes the screen object
screen = pg.display.set_mode((800, 800))
#Sets a caption for the window/screen
pg.display.set_caption("Please Have Fun")

#GLOBALS
clock = pg.time.Clock()
fps = 60
temp_floorheight = 800
right_limit = 770
left_limit = 30
playerx = 30
playery = 30
playervx = 0
playervy = 0
player_height = 25
player_width = player_height

jumpPower = 10
gravity = 0.25
speed = 0.25
base_friction = 0.6
air_friction = 0.95
maxspeed = 10
bounce = 0

#Physics

def apply_friction(vx, friction):
    # Apply friction proportional to velocity
    vx *= friction

    # Stop tiny velocities so you don’t slide forever
    if abs(vx) < 0.1:
        vx = 0

    # Clamp to max speed in both directions
    if vx > maxspeed:
        vx = maxspeed
    if vx < -maxspeed:
        vx = -maxspeed

    return vx

def apply_gravity(rect, vel_y, vel_x, floor_height):
    vel_y += gravity  # apply downward force
    rect.x += vel_x
    rect.y += vel_y

    # Floor collision
    if rect.bottom >= floor_height:
        rect.bottom = floor_height
        vel_y = 0

    #wall collision

    if rect.left <= 0:
        rect.left = 0
    if rect.right >= 800:
        rect.right = 800
    return vel_y  # return updated vertical velocity


##OBJECTS:

class player (pg.sprite.Sprite):
    def __init__(self, x, y, *groups):
        super().__init__(*groups)
        self.on_ground = False
        self.x = x
        self.y = y
        self.image = pg.Surface((40, 40))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(bottomleft=(x, y))
        self.vel_y = 0  # vertical velocity
        self.vel_x = 0 #horizontal velocity
        
        

    def update(self, x1, y1, x2, y2, floor, player_sprite, platforms):
        #Stores the players current position
        self.on_ground = False

        
        #FIX ME !!!!
        # --- horizontal movement ---
        keys = pg.key.get_pressed()
        if keys[pg.K_a]:
            self.vel_x -= speed
        elif keys[pg.K_d]:
            self.vel_x += speed
        
        self.vel_x = self.apply_player_friction(self.vel_x, base_friction, air_friction)
        
        self.vel_x = self.apply_horizontal_motion(self.rect, self.vel_x, floor, platforms)

        self.vel_y  = self.apply_verticle_motion(self.rect, self.vel_y, floor, platforms)


        #FIX ME !!!!
        
    
    
    #You can jump on it and through the bottom on to the top but not back down through it, like a one way door kinda
    def collide_trapdoor(self, platforms, dx, dy):
        hits = pg.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if dx > 0:  # moving right
                self.rect.right = platform.rect.left
                self.vel_x = 0
            elif dx < 0:  # moving left
                self.rect.left = platform.rect.right
                self.vel_x= 0
            elif dy > 0:  # falling
                self.rect.bottom = platform.rect.top
                self.vel_y = gravity  # stop falling
            elif dy < 0:  # jumping up
                if self.rect.top > platform.rect.bottom:
                    self.rect.top = platform.rect.bottom
                self.vel_y = 0



    def collide_horizontal(self, platforms, vel_x):
        if vel_x == 0:
            return vel_x
        hits = pg.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            # Only push horizontally if player is not standing on top
            if self.rect.bottom > platform.rect.top:
                if vel_x > 0:
                    self.rect.right = platform.rect.left
                elif vel_x < 0:
                    self.rect.left = platform.rect.right
                vel_x = 0
        return vel_x
            
    def collide_verticle(self, platforms, dy):
        player_old_bottom = self.rect.bottom - dy
        hits = pg.sprite.spritecollide(self, platforms, False)

        for platform in hits:
            # Falling onto the platform
            if dy > 0 and player_old_bottom <= platform.rect.top <= self.rect.bottom:
                self.rect.bottom = platform.rect.top
                self.vel_y = 0
                self.on_ground = True
                dy = 0  # prevent further movement

            # Jumping and hitting the bottom of a platform
            elif dy < 0 and self.rect.top + dy <= platform.rect.bottom <= self.rect.top:
                self.rect.top = platform.rect.bottom
                self.vel_y = 0
                dy = 0

        return dy

    
    def apply_horizontal_motion(self, rect, vel_x, floor_height, platforms):
        if vel_x == 0:
            return vel_x
        
        vel_x = self.collide_horizontal(platforms, vel_x)
        rect.x += vel_x



        #rect.x += vel_x
        

        #wall collision
        if rect.left <= 0:
            rect.left = 0
        if rect.right >= 800:
            rect.right = 800

        return vel_x
        
    def apply_verticle_motion(self, rect, vel_y, floor_height, platforms):
        vel_y += gravity
        
        rect.y += vel_y
        
        vel_y = self.collide_verticle(platforms, vel_y)
          # apply downward force

        

        # Floor collision
        if rect.bottom >= floor_height:
            rect.bottom = floor_height
            vel_y = 0
            self.on_ground = True

        
        #wall collision

        if rect.left <= 0:
            rect.left = 0
        if rect.right >= 800:
            rect.right = 800
        
        
        
        return vel_y # return updated vertical velocity
    def apply_player_friction(self,vx, friction, air_friction):
        # Apply friction proportional to velocity
        
        if self.on_ground:
            vx *= friction
        else:
            vx *= air_friction

        # Stop tiny velocities so you don’t slide forever
        if abs(vx) < 0.1:
            vx = 0

        # Clamp to max speed in both directions
        if vx > maxspeed:
            vx = maxspeed
        if vx < -maxspeed:
            vx = -maxspeed

        return vx   
    def jump(self):

        if self.on_ground:
            self.vel_y = -jumpPower
        #DO NOT REMOVE TOLERENCES, GRAVITY IS A BITCH
        #if self.vel_y <= 0.009 or self.vel_y >= 0.009:  # only jump if on floor
        #    self.vel_y = -jumpPower

#creates a basic platform that is a black box
class platform(pg.sprite.Sprite):
    def __init__(self, x, y, w, h, *groups):
        super().__init__(*groups)
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.image = pg.Surface((w, h))
        self.image.fill((0, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)

    def update():
        pass

#Defining Objects:
Player = player(0, 0)
platform1 = platform(80, 700, 50, 50)
platform2 = platform(300, 500, 50, 50)
platform3 = platform(700, 300, 50, 50)

platforms = pg.sprite.Group(platform1, platform2, platform3)
player_sprite = pg.sprite.Group(Player)




#Main Game loop
running = True
while running:
    
    #Executes once per event
    for event in pg.event.get():
        
        if event.type == pg.QUIT:
            running = False
        #Branch to handle all key strokes
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                Player.jump()
            if event.key == pg.K_q:
                print(Player.rect.x, Player.rect.y)
            if event.key == pg.K_ESCAPE:
                running = False
            
        
       #( (700, 700), (750, 700) ) ( (750, 650), (700, 650)
        
        if event.type == pg.MOUSEBUTTONDOWN:
            print("Mouse click position: ", event.pos)

    #Executes every frame:
    
    


    
    

    
    
    #Drawing/Populating the screen
    player_sprite.update( Player.rect.bottomleft, Player.rect.bottomright, Player.rect.topleft, Player.rect.topright, temp_floorheight,player_sprite, platforms)
    screen.fill((0,0,100))
    platforms.draw(screen)
    player_sprite.draw(screen)

    pg.display.flip()
    clock.tick(fps)
pg.quit()
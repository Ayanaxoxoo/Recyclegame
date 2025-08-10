import pygame
import random
from pygame.locals import *
import time

  
 

# Initialize Pygame
pygame.init()
pygame.display.set_caption('Recycle Marathon')
# Set the height and width of the screen
screen_width=900
screen_height=700
screen = pygame.display.set_mode([screen_width,screen_height])
background = pygame.image.load("img/recycle game/earthrecyclebg.png")
#set its size
bg = pygame.transform.scale(background, (screen_width,screen_height))
font = pygame.font.SysFont("Times New Roman",30)

#Player sprite (Bin)
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("img/recycle game/bin.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40,60))
        self.rect = self.image.get_rect()

#Recyclable sprite
Recycle_img = ["img/recycle game/item1.png", "img/recycle game/pencil.png", "img/recycle game/woodencrate.png"]
class Recyclable(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(random.choice(Recycle_img)).convert_alpha()
        self.image = pygame.transform.scale(self.image, (30,30))
        self.rect = self.image.get_rect()


#Non_recyclable sprite
class Non_recyclable(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('img/recycle game/plasticbag.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (40,40))
        self.rect = self.image.get_rect()

item_list = pygame.sprite.Group()
allsprites= pygame.sprite.Group()
plastic_list = pygame.sprite.Group()

for i in range (70):
    item = Recyclable()
    item.rect.x=random.randint(10,870)
    item.rect.y=random.randint (10,670)
    item_list.add(item)

for i in range (25):
    plastic = Non_recyclable()
    plastic.rect.x=random.randint(10,870)+30
    plastic.rect.y=random.randint (10,670)+30
    plastic_list.add(plastic)

player = Bin()
allsprites.add(player)

score = 0 

start_time = time.time()
playing = True
while playing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False
    screen.blit(bg,(0,0))
    allsprites.draw(screen)
    item_list.draw(screen)
    plastic_list.draw(screen)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player.rect.y>0:
        player.rect.y-= 3 
    if keys[pygame.K_DOWN] and player.rect.y<650:
        player.rect.y+=3
    if keys[pygame.K_RIGHT] and player.rect.x<850:
        player.rect.x+=3
    if keys[pygame.K_LEFT] and player.rect.x>0:
        player.rect.x-=3
    

    item_hit_list = pygame.sprite.spritecollide(player,item_list,True)
    plastic_hit_list = pygame.sprite.spritecollide(player,plastic_list,True)
    print(item_hit_list)

    for i in item_hit_list:
        score = score+1
    
    for i in plastic_hit_list:
        score = score-1

    finalscore = font.render("Your score:"+str(score),True,"black")
    screen.blit(finalscore, (30,30)) 

    time_elapsed = time.time()-start_time 
    if time_elapsed > 5:
        screen.fill("green")
        screen.blit(finalscore, (450,350))

    time_elapsed_text = font.render("Your score:"+str(int(time_elapsed)),True,"black")
    screen.blit (time_elapsed_text, (40,60))
    pygame.display.update()
import pygame
from .animation import Animation

tram1=pygame.image.load("img/level/mouving cubes/gender_fluid/01.png")
tram2=pygame.image.load("img/level/mouving cubes/gender_fluid/02.png")

class Tram:
    def __init__(num,x,y,sise,direction):
        num.x,num.y,num.sise,num.direction=x,y,sise,direction
        num.anim=Animation("img/level/mouving cubes/tram/"+direction,6,True,sise)
        num.speed=6
        if num.direction=="right":
            num.speed=num.speed
        if num.direction=="left":
            num.speed=num.speed*-1
        num.big_hit=num.get_hit_cube()
        num.splited_hits=[num.big_hit]


    def render(num,dis:pygame.Surface,scrolX,scrolY):
        num.curent=num.anim.get_current_img()
        dis.blit(num.curent,[num.x-scrolX,num.y-scrolY])
        pygame.draw.rect(dis,[255,0,0],num.get_hit_cube().move(-scrolX,-scrolY),3)

    def update(num,mphit):
        num.anim.update()
        num.big_hit=num.get_hit_cube()
        num.splited_hits=[num.big_hit]
        if mphit.colliderect(num.get_special_hit()):
            num.x+=num.speed

    def get_hit_cube(num):
        if num.direction=="right":
            return pygame.rect.Rect(num.x+90,num.y,170,120)
        if num.direction=="left":
                    return pygame.rect.Rect(num.x,num.y,170,120)
    def get_special_hit(num):
        if num.direction=="right":
            return pygame.rect.Rect(num.x+90,num.y-10,170,10)
        if num.direction=="left":
            return pygame.rect.Rect(num.x+90,num.y-10,170,10)

trams:list[Tram]=[]
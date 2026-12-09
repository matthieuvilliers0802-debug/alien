import pygame
from .animation import Animation
elevator=pygame.image.load("img/level/mouving cubes/elevator/01.png")

class Elevator:

    def __init__(num, x, y, sise):
        num.x,num.y,num.sise=x,y,sise
        num.anim=Animation("img/level/mouving cubes/elevator",6,True,sise)
        num.speed=0
        num.speedy=5*num.sise[0]/100
        num.big_hit=num.get_hit_cube()
        num.splited_hits=[num.big_hit]

    def update(num,mphit):
        num.anim.update()
        num.big_hit=num.get_hit_cube()
        num.splited_hits=[num.big_hit]
        if mphit.colliderect(num.get_special_hit()):
            num.y-=num.speedy

    def render(num,dis,scrolX,scrolY):
        num.curent=num.anim.get_current_img()
        dis.blit(num.curent,[num.x-scrolX,num.y-scrolY])
        #pygame.draw.rect(dis,[255,0,0],num.get_hit_cube().move(-scrolX,-scrolY),3)


    def get_hit_cube(num):
        return pygame.rect.Rect(num.x,num.y,num.sise[0],num.sise[1]/2.2)
    def get_special_hit(num):
        return pygame.rect.Rect(num.x,num.y-10,num.sise[0],10)
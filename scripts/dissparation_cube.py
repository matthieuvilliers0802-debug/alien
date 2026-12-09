import pygame
from . import cube_spliter
from . import numshare

cube=pygame.image.load("img/level/strange/dissparation cube.png")

class Disappear:
    def __init__(num,x,y,sise):
        num.x,num.y,num.sise=x,y,sise
        num.state="show"
        num.alpha=255
        num.timer=0
        num.in_obst=False
        num.img=pygame.transform.scale_by(cube,sise/50)

        num.big_hit=pygame.rect.Rect(x,y,num.img.get_width(),num.img.get_height())
        num.splited_hits=cube_spliter.cube_spliter(num.img,x,y)
        

    def render(num,dis,scrollX,scrollY):
        if num.state!="show":
            num.img.set_alpha(num.alpha)
        if num.state!="hide":
            dis.blit(num.img,[num.x-scrollX,num.y-scrollY])

    def update(num,hit_player):
        if num.state=="show":
            hit_gost=pygame.rect.Rect(num.x,num.y,num.img.get_width(),num.img.get_height())
            if hit_gost.colliderect(hit_player):
                num.state="disappearing"
        if num.state=="hide":
            num.timer+=1
            if num.in_obst==True:
                numshare.obstacles.remove(num)
                num.in_obst=False
            if num.timer>120:
                num.timer=0
                num.state="appearing"
        else:
            if num.in_obst==False:
                numshare.obstacles.append(num)
                num.in_obst=True

        if num.state=="disappearing":
            num.alpha-=2
            if num.alpha<1:
                num.state="hide"

        if num.state=="appearing":
            num.alpha+=1
            if num.alpha>254:
                num.state="show"
                
    
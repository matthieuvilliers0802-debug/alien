import pygame
from . import numshare
class Lava:
    def __init__(num,x,y,sise):
        num.x=x
        num.y=y
        num.lavahit=pygame.Rect(x,y,numshare.lavaimg.get_width()*sise/50,numshare.lavaimg.get_height()*sise/50)
        num.img=pygame.transform.scale_by(numshare.lavaimg,sise/50)

    def update(num,mp):
        if mp.get_hit_player().colliderect(num.lavahit):
            mp.inerci*=0.2
            mp.hp-=1

    def render(num,dis,scrollx,scrolly):
        dis.blit(num.img,[num.x-scrollx,num.y-scrolly])
import pygame
from scripts.cube_spliter import cube_spliter



class Obstacle:
    def __init__(num,x,y,img:pygame.Surface):
        num.x,num.y,num.img=x,y,img
        num.big_hit=pygame.rect.Rect(x,y,num.img.get_width(),num.img.get_height())
        num.splited_hits=cube_spliter(img,x,y)
    def render(num,dis:pygame.Surface,scrollx,scrolly,render_hits=False):
        dis.blit(num.img,[num.x-scrollx,num.y-scrolly])
        if render_hits==True:
            pygame.draw.rect(dis,[0,255,255],[num.big_hit.x-scrollx,num.big_hit.y-scrolly,num.big_hit.width,num.big_hit.height],2,2)
            for numi in num.splited_hits:
                pygame.draw.rect(dis,[0,255,255],[numi.x-scrollx,numi.y-scrolly,numi.width,numi.height],2,1)


class Portal:
    def __init__(num,x,y,img:pygame.Surface):
        num.x,num.y,num.img=x,y,img
        num.big_hit=pygame.rect.Rect(x,y,num.img.get_width(),num.img.get_height())
        num.splited_hits=cube_spliter(img,x,y)
    def render(num,dis:pygame.Surface,scrollx,scrolly):
        dis.blit(num.img,[num.x-scrollx,num.y-scrolly])

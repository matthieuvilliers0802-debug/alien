import pygame
from scripts.cube_spliter import cube_spliter

class Spike:
    def __init__(num,x,y,sise):
        num.x,num.y,num.sise=x,y,sise
        spike=pygame.image.load("img/level/spikes/01.png")
        num.img=pygame.transform.scale_by(spike,0.2*sise)
        num.big_hit=pygame.Rect(x,y,num.img.get_width(),num.img.get_height())
        num.small_hits=cube_spliter(num.img,x,y,3)

    def update(num,mp_hit):
        pass

    def render(num,dis:pygame.Surface,scrollX,scrollY):
        dis.blit(num.img,[num.x-scrollX,num.y-scrollY])


class Faling_spike:
    def __init__(num,x,y,sise):
        num.x,num.y,num.num=x,y,num
        num.spike=pygame.image.load("img/level/spikes/02.jpeg")
        num.img=pygame.transform.scale_by(num.spike,0.2*sise)
        num.big_hit=pygame.Rect(x,y,num.img.get_width(),num.img.get_height())
        num.small_hits=cube_spliter(num.img,num.x,num.y,3)
        num.fz_hit=None
        num.falling=False
        num.sy=0

    def render(num,dis:pygame.display,scrollX,scrollY):
        dis.blit(num.img,[num.x-scrollX,num.y-scrollY])

    def update(num,mp_hit):
        if num.falling==True:
            num.big_hit=pygame.Rect(num.x,num.y,num.img.get_width(),num.img.get_height())
            num.small_hits=cube_spliter(num.img,num.x,num.y,3)
            num.sy+=2
            num.y+=num.sy
            if not num.fz_hit.collidepoint(num.big_hit.midbottom):
                num.falling=False
                num.y-=num.sy
        else:
            if mp_hit.colliderect(num.fz_hit) and num.fz_hit.collidepoint(num.big_hit.midbottom):
                num.falling=True


    def spike_descent(num,step,obstacles):
        h=step
        w=num.img.get_width()
        for numi in range(int((654-num.y)/step)):
            hit=pygame.rect.Rect(num.x,num.y+num.img.get_height(),w,h)
            h+=step
            for numi in obstacles:
                if hit.colliderect(numi.big_hit):
                    return hit
        return hit
        
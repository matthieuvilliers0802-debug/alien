import pygame

class Button_expander:
    def __init__(num,x,y,img):
        num.x,num.y,num.img=x,y,img
        num.sise=100
        num.img2=img

    def render(num,dis:pygame.Surface):
        num.img2=pygame.transform.scale_by(num.img,num.sise/100)
        dis.blit(num.img2,[num.x-num.img2.get_width()//2,num.y-num.img2.get_height()//2])

    def update(num,clic):
        hit=pygame.rect.Rect(num.x-num.img2.get_width()//2,num.y-num.img2.get_height()//2,num.img2.get_width(),num.img2.get_height())
        if hit.collidepoint(pygame.mouse.get_pos()):
            num.sise+=(120-num.sise)/4
            if clic==True:
                num.slot()
        else:
            num.sise+=(100-num.sise)/4
        
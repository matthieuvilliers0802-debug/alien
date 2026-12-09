import pygame
class Text_buton:
    def __init__(num,color,txt,coordinatis):
        num.color,num.txt,num.coordinatis,num.slot=color,txt,coordinatis,None
        num.font=pygame.font.Font("fonts/alien font.ttf",50)
        num.img=num.font.render(num.txt,0,num.color)

    def render(num,dis:pygame.Surface,clic:bool):
        
        hit=dis.blit(num.img,num.coordinatis)
        if hit.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.line(dis,num.color,hit.bottomleft,hit.bottomright,5)
            if clic==True and num.slot!=None:
                num.slot()

class Image_button:
    def __init__(num,coordinatis,selected,unselected):
            num.coordinatis,num.slot=coordinatis,None
            num.img1=pygame.image.load(unselected)
            num.img2=pygame.image.load(selected)
    def render(num,dis:pygame.Surface,clic:bool):
        hit=dis.blit(num.img1,num.coordinatis)

        if hit.collidepoint(pygame.mouse.get_pos()):
            dis.blit(num.img2,num.coordinatis)
            if clic==True and num.slot!=None:
                num.slot()

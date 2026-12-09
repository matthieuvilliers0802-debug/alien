import pygame
def cube_spliter(img:pygame.Surface,xsta,ysta,step:int=5):
    splited_hits=[]
    w,h=img.get_width(),img.get_height()
    mas=pygame.mask.from_surface(img,0)
    for x in range(xsta,xsta+w,step):
        ybot,ytop=None,None
        for y in range(ysta,ysta+h,1):
            if mas.get_at([x-xsta,y-ysta]):
                ytop=y
                break
        if ytop==None:
            continue
        for y in range(ysta+h-1,ysta-1,-1):
            if mas.get_at([x-xsta,y-ysta]):
                ybot=y
                break
        bbx=pygame.rect.Rect(x,ytop,step,ybot-ytop)
        splited_hits.append(bbx)
    return(splited_hits)
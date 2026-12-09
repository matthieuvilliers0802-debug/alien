import pygame
import os

def load_imgs(dir_path,sise:list | float=None):
    loaded_imgs=[]
    for numi in sorted(os.listdir(dir_path)):
        full_path=(dir_path+"/"+numi)
        img=pygame.image.load(full_path)
        if sise!=None:
            if isinstance(sise,list):
                img=pygame.transform.scale(img,sise)
            else:
                img=pygame.transform.scale_by(img,sise)
        loaded_imgs.append(img) 
    return(loaded_imgs)

def cut(imgpath,scale,nc,nr):
    img=pygame.image.load(imgpath)
    img=pygame.transform.scale_by(img,scale)
    w=img.get_width()//nc
    h=img.get_height()//nr
    imglis=[]
    for y in range(0,img.get_height()-h,h):
        for x in range(0,img.get_width()-w,w):
            imglis.append(img.subsurface(x,y,w,h))
    return imglis
import pygame
import os
numhat=pygame.image.load("01.png")
numpath="e kik"
#numhat=pygame.transform.scale_by(numhat,)
bigestx=0
bigesty=0
for numname in os.listdir("img/zombaliens/glupglup/"+numpath+"/"):
    numalien=pygame.image.load("img/zombaliens/glupglup/"+numpath+"/"+numname)
    if numalien.get_width()>bigestx : bigestx=numalien.get_width()
    if numalien.get_height()>bigesty : bigesty=numalien.get_height()

for numname in os.listdir("img/zombaliens/glupglup/"+numpath+"/"):
    numalien=pygame.image.load("img/zombaliens/glupglup/"+numpath+"/"+numname)
    num=pygame.Surface([bigestx,bigesty],pygame.SRCALPHA)
    num.blit(numalien,[0,bigesty-numalien.get_height()])
    #num.blit(numhat,[40,00])
    pygame.image.save(num,"img/zombaliens/glupglup/"+"TEST E KIK"+"/"+numname)
    #287
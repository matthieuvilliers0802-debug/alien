import pygame
from . import player
from . import animation
from.import numshare
import random
import gc
#glupix
#glupon
#gluplup

class Glupix(player.Player):
    def __init__(num,x,y,sx,sy):
        gc.collect()
        num.inerci=0
        num.touching=False
        num.anims={
            "run":animation.Animation("img/zombaliens/glupix/a run",5,sise=[104,104]),
            "jump":animation.Animation("img/zombaliens/glupix/b jump",3,False,sise=[104,104]),
            "jump forward":animation.Animation("img/zombaliens/glupix/c run and jump",5,False,sise=[104,104]),
            "idle":animation.Animation("img/zombaliens/glupix/d idle",2,sise=[104,104]),
            "kik":animation.Animation("img/zombaliens/glupix/e kik",5,sise=[104,104]),
            "die":animation.Animation("img/zombaliens/glupix/f die",5,False),
        }
        num.state_of_anim="idle"
        num.flip=False
        num.x=x
        num.delet=False
        num.inair=0
        num.y=y
        num.ataktimer=0
        num.hp=50
        num.sx=sx
        num.sy=sy
        num.timer=1
        num.mphp=0
        num.mouve=[False]*4
        num.last_hp=50
        num.damagt_timer=0
        num.damage=1

    def get_detextion_area(num):
        if num.flip==False:
            return pygame.rect.Rect(num.x,num.y,400,100)
        else:
            return pygame.rect.Rect(num.x-400,num.y,400,100)

    def get_hit_area(num):
        if num.flip==False:
            return pygame.rect.Rect(num.x+119,num.y+50,20,50)
        else:
            return pygame.rect.Rect(num.x-15,num.y+50,50,50)

    def update(num, hit_list):
        super().update(hit_list)
        if num.state_of_anim=="die":
            if num.anims["die"].finish==True:
                 num.delet=True
    
    def detect_decision(num,hitmp):
            if num.flip==False:
                num.mouve[1]=True
                num.mouve[3]=False
            else:
                num.mouve[1]=False
                num.mouve[3]=True


    def ai(num,phit):
        dtextion_area=num.get_detextion_area()
        if dtextion_area.colliderect(phit):
            num.detect_decision(phit)
        else:
            num.timer-=1
            if num.timer==0:
                if int(num.inerci)==0:
                    num.timer=240
                    num.mouve[1]=random.random()>0.5
                    num.mouve[3]=not num.mouve[1]
                else:
                    num.timer=120
                    num.mouve[1],num.mouve[3]=False,False
        hit_area=num.get_hit_area()
        if hit_area.colliderect(phit):
            if numshare.mp.state_of_anim!="die":
                num.mouve=[False]*4
                if num.anims["kik"].current_img==5:
                    num.mphp-=num.damage
                num.mouve[0]=False
                num.mouve[1]=False
                num.mouve[2]=False
                num.mouve[3]=False
                num.state_of_anim="kik"
            else:
                 num.state_of_anim="idle"
        elif num.state_of_anim=="kik":
            num.state_of_anim="idle"





class Glupon(Glupix):  
    def __init__(num,x,y,sx,sy):
        gc.collect()
        num.inerci=0
        num.touching=False
        num.anims={
            "run":animation.Animation("img/zombaliens/glupon/a run",5,sise=[124,104]),
            "jump":animation.Animation("img/zombaliens/glupon/b jump",3,False,sise=[124,104]),
            "jump forward":animation.Animation("img/zombaliens/glupon/c run and jump",5,False,sise=[124,104]),
            "idle":animation.Animation("img/zombaliens/glupon/d idle",2,sise=[124,104]),
            "kik":animation.Animation("img/zombaliens/glupon/e kik",5,sise=[124,104]),
            "die":animation.Animation("img/zombaliens/glupon/f die",5,False),
        }
        num.state_of_anim="idle"
        num.flip=False
        num.x=x
        num.inair=0
        num.y=y
        num.delet=False
        num.hp=100
        num.ataktimer=0
        num.sx=sx
        num.sy=sy
        num.timer=1
        num.mphp=0
        num.mouve=[False]*4
        num.last_hp=100
        num.damagt_timer=0
        num.damage=2

    def get_detextion_area(num):
            if num.flip==False:
                    return pygame.rect.Rect(num.x-150,num.y,800,100).inflate(numshare.See*20,numshare.See*20)
            else:
                return pygame.rect.Rect(num.x-500,num.y,800,100).inflate(numshare.See*20,numshare.See*20)
            
    def render(num, dis, scrolX, scrolY):
        super().render(dis, scrolX, scrolY)
        pygame.draw.rect(dis,[255,0,0],num.get_detextion_area().move(-scrolX,-scrolY),3)
    
    def detect_decision(num,mphit):
            numshare.See+=1
            if num.get_hit_player().centerx>mphit.centerx:
                num.mouve[1]=False
                num.mouve[3]=True
            else:
                num.mouve[1]=True
                num.mouve[3]=False
                
    def update(num, hit_list):
        #print(num.mouve)
        #print(num.ataktimer,num.state_of_anim,num.inerci,num.sx)
        super().update(hit_list)
        if num.state_of_anim=="die":
            if num.anims["die"].finish==True:
                 num.delet=True


class Glupglup(Glupix):
    def __init__(num,x,y,sx,sy):
        gc.collect()
        num.inerci=0
        num.touching=False
        num.anims={
            "run":animation.Animation("img/zombaliens/glupglup/a run",5,sise=[224,124]),
            "jump":animation.Animation("img/zombaliens/glupglup/b jump",3,False,sise=[224,124]),
            "jump forward":animation.Animation("img/zombaliens/glupglup/c run and jump",5,False,sise=[224,124]),
            "idle":animation.Animation("img/zombaliens/glupglup/d idle",2,sise=[224,124]),
            "kik":animation.Animation("img/zombaliens/glupglup/e kik",5,True,sise=[224,124]),
            "die":animation.Animation("img/zombaliens/glupglup/f die",5,False),
        }
        num.state_of_anim="idle"
        num.flip=False
        num.x=x
        num.inair=0
        num.y=y
        num.delet=False
        num.hp=200
        num.ataktimer=0
        num.sx=sx
        num.sy=sy
        num.timer=1
        num.mphp=0
        num.mouve=[False]*4
        num.last_hp=200
        num.damagt_timer=0
        num.damage=75

    def ai(num,phit):
            dtextion_area=num.get_detextion_area()
            if dtextion_area.colliderect(phit):
                num.detect_decision(phit)
            else:
                num.timer-=1
                if num.timer==0:
                    if int(num.inerci)==0:
                        num.timer=240
                        num.mouve[1]=random.random()>0.5
                        num.mouve[3]=not num.mouve[1]
                    else:
                        num.timer=120
                        num.mouve[1],num.mouve[3]=False,False
            hit_area=num.get_hit_area()
            if hit_area.colliderect(phit):
                if numshare.mp.state_of_anim!="die":
                    num.mouve=[False]*4
                    if num.anims["kik"].current_img==11:
                        num.mphp-=num.damage
                    num.mouve[0]=False
                    num.mouve[1]=False
                    num.mouve[2]=False
                    num.mouve[3]=False
                    if num.state_of_anim!="kik":
                        num.anims["kik"].current_img=0
                    num.state_of_anim="kik"
                else:
                     num.state_of_anim="idle"
            elif num.state_of_anim=="kik":
                num.state_of_anim="idle"

    def get_hit_area(num):
        if num.flip==False:
            return pygame.rect.Rect(num.x+139,num.y+50,20,50)
        else:
            return pygame.rect.Rect(num.x-35,num.y+50,50,50)

    def render(num, dis, scrolX, scrolY):
        super().render(dis, scrolX, scrolY)
        pygame.draw.rect(dis,[255,0,0],num.get_hit_area().move(-scrolX,-scrolY))
    
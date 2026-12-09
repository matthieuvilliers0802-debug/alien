import pygame
from . import animation
from obstacle import Obstacle
from . import numshare
pygame.init()

class Player:
    def __init__(num,x,y,sx,sy):
        num.inerci=0
        num.touching=False
        num.anims={
            "run":animation.Animation("img/player/a run",5,sise=[124,104]),
            "jump":animation.Animation("img/player/b jump",3,False,sise=[124,104]),
            "jump forward":animation.Animation("img/player/c run and jump",5,False,sise=[124,104]),
            "idle":animation.Animation("img/player/d idle",2,sise=[124,104]),
            "kik":animation.Animation("img/player/e kik",10,sise=[124,104]),
            "die":animation.Animation("img/player/f die",2,False),
        }
        num.state_of_anim="idle"
        num.flip=False
        num.x=x
        num.inair=0
        num.ataktimer=0
        num.y=y
        num.hp=100
        num.sx=sx
        num.sy=sy
        num.mouve=[False]*4
        num.last_hp=100
        num.damagt_timer=0

    def render(num,dis,scrolX,scrolY):
        if num.hp<num.last_hp:
            damagt=True
        else:
            damagt=False
        img=num.anims[num.state_of_anim].get_current_img()
        if num.flip==True:
            img=pygame.transform.flip(img,True,False)
        if num.state_of_anim=="die":
            numnormal=num.anims["run"].imgs[0].get_size()
            x=num.x-(img.get_width()-numnormal[0])/2
            y=num.y-(img.get_height()-numnormal[1])
            dis.blit(img,[x-scrolX,y-scrolY])
        else:
            if damagt==True and num.damagt_timer==0:
                num.damagt_timer=60
            if num.damagt_timer>0:
                if (num.damagt_timer // 5) % 2 == 1:
                    img.set_alpha(80)
                else:
                    img.set_alpha(255)
                num.damagt_timer-=1
            else:
                img.set_alpha(255)
            dis.blit(img,[num.x-scrolX,num.y-scrolY])
            num.img=img
            num.render_rect(scrolX,scrolY,dis)
        pygame.draw.rect(dis,[255,255,255],[num.x-scrolX,(num.y-10)-scrolY,124,10])
        pygame.draw.rect(dis,[255,100,100],[(num.x-scrolX)+5,(num.y-7)-scrolY,(114*num.hp)/100,3])
        num.last_hp=num.hp

    def update(num,hit_list):
        if num.hp<0:num.state_of_anim="die"
        if num.state_of_anim!="die":
            if num.ataktimer>0:
                num.ataktimer-=1
                if num.ataktimer==0:num.state_of_anim="idle"
            num.inair+=1
            if num.ataktimer==0:
                if num.mouve[1]-num.mouve[3]!=0 and num.touching==True:
                    if num.state_of_anim!="kik":
                        num.state_of_anim="run"
                        num.inerci=(num.mouve[1]-num.mouve[3])*num.sx
                elif num.touching==False:
                    if num.state_of_anim!="kik":
                        num.inerci*=0.99
                        if abs(num.inerci) < 1:
                            num.state_of_anim="jump"
                        else:
                            num.state_of_anim="jump forward"
                else:
                    num.inerci*=0.95
                    if num.state_of_anim!="kik":
                        num.state_of_anim="idle"
            else:
                if num.flip==False:
                    num.inerci=50
                else:
                    num.inerci=-50
                num.state_of_anim="kik"
            
            num.x+=num.inerci
            num.collisions_x(hit_list,num.get_hit_player())
            num.sy+=0.2
            num.y+=num.sy
        if num.y>550:
            num.y=550
            num.sy=0
            num.inair=0
        else:
            num.touching=False
        if num.mouve[1]==True:
            num.flip=False
        if num.mouve[3]==True:
            num.flip=True
        if num.state_of_anim!="die":
            num.collisions_y(hit_list,num.get_hit_player())
        num.anims[num.state_of_anim].update()
        if num.inair<6:num.touching=True 
        else:num.touching=False
        if num.hp<101:
            num.hp+=0.02

    def get_rect(num):
        pbbx=num.img.get_rect(topleft=[num.x,num.y])
        return(pbbx)
    
    def render_rect(num,scrolX,scrolY,dis):
        mpbb=num.get_rect()
        mpbb.x-=scrolX
        mpbb.y-=scrolY
        #pygame.draw.rect(dis,[255,0,0],mpbb,3)
        
    def jumper_3500(num):
        if num.state_of_anim!="die":
            num.sy=-7

    def collisions_x(num,ob_lis:list[Obstacle],hit_player:pygame.Rect):
        for numi in ob_lis:
            if hit_player.colliderect(numi.big_hit):
                for numii in numi.splited_hits:
                    if hit_player.colliderect(numii):
                        for numiii in range(20):
                            hit_player.y-=1
                            if not hit_player.colliderect(numii):
                                break
                        else:
                            hit_player.y+=5
                            if num.inerci<0:
                                hit_player.left=numii.right
                            if num.inerci>0:
                                hit_player.right=numii.left
                                
        num.x=hit_player.x

    def collisions_y(num,ob_lis:list[Obstacle],hit_player:pygame.Rect):
        for numi in ob_lis:
            if hit_player.colliderect(numi.big_hit):
                for numii in numi.splited_hits:
                    if hit_player.colliderect(numii):
                        if num.sy<0:
                            hit_player.top=numii.bottom
                            num.sy=0
                            num.y+=num.sy
                            num.y=hit_player.y
                            break
                        if num.sy>=0:
                            hit_player.bottom=numii.top
                            num.inair=0
                            num.sy=0
        num.y=hit_player.y

    def get_hit_player(num):
        img:pygame.Surface=num.anims[num.state_of_anim].get_current_img()
        return pygame.Rect(num.x,num.y,img.get_width(),img.get_height())
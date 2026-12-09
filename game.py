import pygame
from scripts import utils
import pickle
from scripts.player import Player
from scripts.npc import Npc
from obstacle import Obstacle
from scripts import zombalien
from random import randint
from scripts import dialog
from scripts import numshare
from scripts import lava
from obstacle import Portal
from scripts import tram
from scripts import elevator
from scripts import spike
from scripts import dissparation_cube
from scripts import ui
from scripts import expander_button
pygame.init()

dis=pygame.display.set_mode([0,0],pygame.FULLSCREEN)
disWidth=dis.get_width()
disHeight=dis.get_height()-55
dis=pygame.display.set_mode([disWidth,disHeight])
pygame.display.set_caption("Alien platformer")
icon=pygame.image.load("img/player/a run/01.png")
pygame.display.set_icon(icon)
clock=pygame.time.Clock()

GAME=0
PAUSE=1
MAIN_MENU=2
state=2
#----------------------------------MAP-----------------------------------------------------------
def cube_loader_500():
    global cubes
    try:
        f=open("levels/"+str(level),"rb")
        cubes=pickle.load(f)
        f.close()
    except:
        print("error big error")

def save_to_file():
    global level
    f=open("progres","wb")
    pickle.dump(level,f)
    f.close()

def load_from_file():
    global level
    try:
        f=open("progres","rb")
        level=pickle.load(f)
        f.close()
    except:
        print("error big error")
#------------------------------colisins----------------------------------------------------------------------------------------

resume=ui.Image_button([500,50],"img/level/menu/pause/selected_resume.png","img/level/menu/pause/resume.png",)


def render_cubes():
    for numi in obstacles:
        if not isinstance(numi,dissparation_cube.Disappear):
            numi.render(dis,scrolX,scrolY)
    for numi in portalis:
        numi.render(dis,scrolX,scrolY)

clic=False
cubeimgs=utils.load_imgs("img/level/cubes")
portal_imgs=utils.load_imgs("img/level/depth portal")
alimgs=utils.load_imgs("img/zombaliens/zombaliens")
levimgs=utils.load_imgs("img/level/strange")

imgs=cubeimgs+portal_imgs+alimgs+levimgs
alienfont=pygame.font.Font("fonts/alien font.ttf",50)
text="press E"
pressimg=alienfont.render(text,False,[175,255,175])
numshare.lavaimg=levimgs[1]
def enemy_loader3601():
    for numi in cubes.copy():
        if numi[2]==9:
            glupix=zombalien.Glupix(numi[0],numi[1],3,0)
            zombaliens.append(glupix)
            cubes.remove(numi)
        if numi[2]==10:
            glupon=zombalien.Glupon(numi[0],numi[1],4,0)
            zombaliens.append(glupon)
            cubes.remove(numi)
        if numi[2]==11:
            glupglup=zombalien.Glupglup(numi[0],numi[1],4,0)
            zombaliens.append(glupglup)
            cubes.remove(numi)
        if numi[2]==12:
            gost_cube=dissparation_cube.Disappear(numi[0],numi[1],numi[3])
            gostlis.append(gost_cube)
            cubes.remove(numi)
        if numi[2]==13:
            lavalist.append(lava.Lava(numi[0],numi[1],numi[3]))
            cubes.remove(numi)
        if numi[2] in[6,7,8]:
            new_img=pygame.transform.scale(imgs[numi[2]],[imgs[numi[2]].get_width()*numi[3]/50,imgs[numi[2]].get_height()*numi[3]/50])
            obstacle=Portal(numi[0],numi[1],new_img)
            portalis.append(obstacle)
            cubes.remove(numi)
        if numi[2] in[15,16]:
            if numi[2]==15:
                tram.trams.append(tram.Tram(numi[0],numi[1],[numi[3]*tram.tram1.get_width()/50,numi[3]*tram.tram2.get_height()/50],"right"))
            if numi[2]==16:
                tram.trams.append(tram.Tram(numi[0],numi[1],[numi[3]*tram.tram1.get_width()/50,numi[3]*tram.tram2.get_height()/50],"left"))
            cubes.remove(numi)
        if numi[2]==17:
            tram.trams.append(elevator.Elevator(numi[0],numi[1],[numi[3]*elevator.elevator.get_width()/50,numi[3]*elevator.elevator.get_height()/50]))
            cubes.remove(numi)
        if numi[2]==18:
            spikes.append(spike.Spike(numi[0],numi[1],numi[3]/50))
            cubes.remove(numi)
        if numi[2]==19:
            spikes.append(spike.Faling_spike(numi[0],numi[1],numi[3]/50))
            cubes.remove(numi)

def cube_siser2050():
    for numi in cubes:
        new_img=pygame.transform.scale(imgs[numi[2]],[imgs[numi[2]].get_width()*numi[3]/50,imgs[numi[2]].get_height()*numi[3]/50])
        obstacle=Obstacle(numi[0],numi[1],new_img)
        obstacles.append(obstacle)

def resume():
    global state
    state=GAME

def menurer():
    global state,clic
    state=MAIN_MENU
    clic=False

def play():
    global state
    state=GAME
    level_setter256(level)

def exit():
    save_to_file()
    quit()
shaketimer=0
stars=pygame.image.load("img/level/overs imgs/stars me.png")
npctext=pygame.transform.scale(stars,[disWidth,disHeight])

numshare.dis=dis

def level_setter256(next_level):
    global cubes,zombaliens,yoda,mp,level,scrolX,scrolY,lavalist,obstacles,portalis,spikes,gostlis,button1,button2,button3,button01,button02,button03
    cubes=[]
    zombaliens=[]
    scrolX,scrolY=0,0
    mp=Player(0,-500,5,False)
    yoda=Npc(0,-500,5,False)
    level=next_level
    lavalist=[]
    obstacles=numshare.obstacles=[]
    portalis=[]
    gostlis=[]
    tram.trams=[]
    spikes=[]
    cube_loader_500()
    enemy_loader3601()
    cube_siser2050()

    button1=ui.Image_button([disWidth/2-206,disHeight/2-200-61],"img/level/menu/pause/selected_resume.png","img/level/menu/pause/resume.png")
    button1.slot=resume
    button2=ui.Image_button([disWidth/2-206,disHeight/2-61],"img/level/menu/pause/selected_menu.png","img/level/menu/pause/menu.png")
    button2.slot=menurer
    button3=ui.Image_button([disWidth/2-206,disHeight/2+200-61],"img/level/menu/pause/selected_exit.png","img/level/menu/pause/exit.png")
    button3.slot=exit

    img_play=pygame.image.load("img/level/menu/menu/01.png")
    img_settings=pygame.image.load("img/level/menu/menu/02.png")
    img_exit=pygame.image.load("img/level/menu/menu/03.png")

    button01=expander_button.Button_expander(disWidth/2,disHeight/2,img_play)
    button01.slot=play
    button02=expander_button.Button_expander(disWidth/2-500,disHeight/2,img_settings)
    button03=expander_button.Button_expander(disWidth/2+500,disHeight/2,img_exit)
    button03.slot=exit

    for numi in spikes:
        if isinstance(numi,spike.Faling_spike):
            numi.fz_hit=numi.spike_descent(10,obstacles)

menumg=pygame.image.load("img/level/menu/menu/01.jpeg")
menumg=pygame.transform.scale(menumg,dis.get_size())
load_from_file()
level_setter256(level)
while True:
    clock.tick(60)
    if state==GAME:
        dis.fill([0,0,0])
        mp.update(obstacles+tram.trams)
        numshare.mp=mp
        yoda.update(obstacles)
        if mp.state_of_anim=="die" and mp.anims["die"].finish==True:
            zombaliens.append(zombalien.Glupon(mp.x,mp.y,5,0))
            mp.__init__(0,-500,5,False)
            for numi in zombaliens:
                numi.state_of_anim="idle"
        for numi in zombaliens:
            if mp.state_of_anim=="kik":
                if mp.get_hit_player().colliderect(numi.get_hit_player()):
                    numi.hp-=mp.ataktimer*2
                    mp.ataktimer-=1
                    if mp.ataktimer<0:
                        mp.ataktimer=0
                        mp.state_of_anim="idle"
            if numi.hp<0:
                numi.state_of_anim="die"
                if numi.delet==True:
                    zombaliens.remove(numi)
            if numi.mphp!=0:
                shaketimer=5
            mp.hp+=numi.mphp
            numi.mphp=0
            numi.ai(mp.get_hit_player())
            numi.update(obstacles)
            numi.render(dis,scrolX,scrolY)

            for numi1 in portalis:
                if numi.get_hit_player().colliderect(numi1.big_hit):
                    for numhit in numi1.splited_hits:
                        if numi.get_hit_player().colliderect(numhit):
                            numi.hp=-1
        break2=False
        for numi in portalis:
            if break2==True: break
            if mp.get_hit_player().colliderect(numi.big_hit):
                for numhit in numi.splited_hits:
                    if break2==True: break
                    if mp.get_hit_player().colliderect(numhit):
                        level_setter256(level+1)
                        break2=True
                        break

        for numi in tram.trams:
            numi.render(dis,scrolX,scrolY)
            numi.update(mp.get_hit_player())
            numihit=numi.get_special_hit()
            if mp.get_hit_player().colliderect(numihit):
                mp.x+=numi.speed
                scrolX+=(mp.x-disWidth/2-scrolX)
                scrolY+=(mp.y-disHeight/2-scrolY)

            for numi1 in obstacles:
                if numi1.big_hit.colliderect(numi.get_hit_cube()):
                    numi.speed=0

        for numi in spikes:
            numi.render(dis,scrolX,scrolY)
            numi.update(mp.get_hit_player())
            if mp.get_hit_player().colliderect(numi.big_hit):
                for numii in numi.small_hits:
                    if mp.get_hit_player().colliderect(numii):
                                    if isinstance(numi,spike.Spike):
                                        if mp.sy>0:
                                            mp.hp-=mp.sy/50
                                        mp.hp-=abs(mp.inerci/70)
                                    if isinstance(numi,spike.Faling_spike):
                                        if numi.falling==True:
                                            mp.hp-=numi.sy/50

        if shaketimer!=0:
            shaketimer-=1
        scrolX+=randint(-shaketimer,shaketimer)
        scrolY+=randint(-shaketimer,shaketimer)
        render_cubes()
        for numi in lavalist:
            numi.update(mp)
            numi.render(dis,scrolX,scrolY)

        for numi in gostlis:
            numi.update(mp.get_hit_player())
            numi.render(dis,scrolX,scrolY)
        pygame.draw.rect(dis,[150,133,255],[0,654-scrolY,disWidth,disHeight+scrolY])#grond
        pygame.draw.rect(dis,[250,250,250],[-3,654-scrolY,disWidth+6,disHeight+scrolY],3)#grond
        mp.render(dis,scrolX,scrolY)
        yoda.render(dis,scrolX,scrolY)
        if mp.ataktimer<5:
            scrolX+=(mp.x-disWidth/2-scrolX)/30
            scrolY+=(mp.y-disHeight/2-scrolY)/30
        else:
            scrolX+=(mp.x-disWidth/2-scrolX)
            scrolY+=(mp.y-disHeight/2-scrolY)

        if mp.get_hit_player().colliderect(yoda.get_interaction_area()) and dialog.indialog!=True:
            if numshare.Epress==True:
                dialog.load_dialog()
            else:
                dis.blit(pressimg,[yoda.x-scrolX,yoda.y-50-scrolY])
        if numshare.Epress==False:
            dialog.indialog=False
        if dialog.indialog==True and mp.state_of_anim!="die":
            dis.blit(npctext,[(disWidth/2)-npctext.get_width()/2,disHeight-npctext.get_height()])
        dialog.render(dis,clic)
        clic=False
        for numi1 in pygame.event.get():
            if numi1.type==pygame.MOUSEBUTTONDOWN:
                clic=True
            if numi1.type==pygame.QUIT:
                exit()            
            if numi1.type==pygame.KEYDOWN:
                if numi1.key==pygame.K_ESCAPE:
                    state=PAUSE
                if numi1.key==pygame.K_RIGHT:
                    mp.flip=False
                    mp.mouve[1]=True
                if numi1.key==pygame.K_LEFT:
                    mp.flip=True
                    mp.mouve[3]=True
                if numi1.key==pygame.K_UP:
                    if mp.touching==True:
                        mp.jumper_3500()
                if numi1.key==pygame.K_DOWN:
                    pass
                if numi1.key==pygame.K_e:
                    if mp.state_of_anim!="die":
                        numshare.Epress=not numshare.Epress
                if numi1.key==pygame.K_x:
                    if mp.ataktimer==0:
    #                   mp.mptak()
                        mp.ataktimer=15
                if numi1.key==pygame.K_r:
                    level_setter256(level)
            if numi1.type==pygame.KEYUP:
                if numi1.key==pygame.K_RIGHT:
                    mp.mouve[1]=False
                if numi1.key==pygame.K_LEFT:
                    mp.mouve[3]=False
                if numi1.key==pygame.K_UP:
                    mp.mouve[0]=False
                if numi1.key==pygame.K_DOWN:
                    mp.hp=1000
                    mp.mouve[2]=False
        numshare.See=0
    if state==PAUSE:
        button1.render(dis,clic)
        button2.render(dis,clic)
        button3.render(dis,clic)
        for numi1 in pygame.event.get():
            if numi1.type==pygame.MOUSEBUTTONDOWN:
                clic=True
            if numi1.type==pygame.QUIT:
                exit()
    if state==MAIN_MENU:
        dis.blit(menumg)
        button01.render(dis)
        button02.render(dis)
        button03.render(dis)

        button01.update(clic)
        button02.update(clic)
        button03.update(clic)
        
        for numi1 in pygame.event.get():
            if numi1.type==pygame.MOUSEBUTTONDOWN:
                clic=True
            else:
                clic=False
            if numi1.type==pygame.QUIT:
                save_to_file()
                exit()
    pygame.display.update()
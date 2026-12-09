level=1

import pygame
import pickle
import os
from random import randint
from scripts import utils
from slider import Slider
pygame.init()
slider=Slider("sise",[200,50],[50,50],[200,200,200],[150,150,150],[255,50,255],[50,255,50],[255,50,255],7)
p2c={
    "img/level/cubes/01.png":0,
    "img/level/cubes/02.png":1,
    "img/level/cubes/03.png":2,
    "img/level/cubes/04.png":3,
    "img/level/cubes/05.png":4,
    "img/level/cubes/06.png":5,
    "img/level/depth portal/01.png":6,
    "img/level/depth portal/02.png":7,
    "img/level/depth portal/03.png":8,
    "img/zombaliens/zombaliens/1.png":9,
    "img/zombaliens/zombaliens/2.png":10,
    "img/zombaliens/zombaliens/3.png":11,
    "img/level/strange/dissparation cube.png":12,
    "img/level/strange/lava.png":13,
    "img/level/strange/platform.png":14,
    "img/level/mouving cubes/gender_fluid/01.png":15,
    "img/level/mouving cubes/gender_fluid/02.png":16,
    "img/level/mouving cubes/gender_fluid/03.png":17,
    "img/level/spikes/01.png":18,
    "img/level/spikes/02.jpeg":19,
}
selecter0=pygame.image.load("img/level/overs imgs/selecter 0.png")
selecter1=pygame.image.load("img/level/overs imgs/selecter 1.png")

menuHeight=400
class Button:
    def __init__(num,img_path,x,y):
        num.slot=None
        num.activated=False
        num.hover=False
        num.img=pygame.image.load(img_path)
        num.img=pygame.transform.scale(num.img,[40,30])
        num.x=x
        num.y=y
        num.bbb=pygame.Rect(x,y,num.img.get_width(),num.img.get_height())
    def render(num):
        if num.hover==True or num.activated==True:
            pygame.draw.rect(dis,[230,230,230],[num.x-5,num.y-5,num.bbb.width+10,num.bbb.height+10],border_radius=10)
        dis.blit(num.img,[num.x,num.y])
    def update(num):
        global selected
        mpos=pygame.mouse.get_pos()
        if num.bbb.collidepoint(mpos):
            num.hover=True
        else:
            num.hover=False
        if num.bbb.collidepoint(mpos) and click:
            if num.slot!=None:
                num.slot()
            num.activated=True
            if selected!=None:
                selected.activated=False
            selected=num
class Ddm_button(Button):
    def __init__(num,img_path,x,y):
        super().__init__(img_path,x,y)
        num.index=p2c[img_path]
        num.slot=num.fnum
    def update(num):
        mpos=pygame.mouse.get_pos()
        if num.bbb.collidepoint(mpos) and click:
            if num.slot!=None:
                num.slot()
        if num.bbb.collidepoint(mpos):
            num.hover=True
        else:
            num.hover=False
    def fnum(num):
        global curent
        curent=num.index
class Drop_down_menu:
    def __init__(num,x,y,imgs_path):
        num.w=50
        num.buttons=[]
        num.x,num.y=x,y
        num.imgnames=os.listdir(imgs_path)
        num.h=5+(40*len(num.imgnames))
        height=y+5
        num.ddmbbx=pygame.Rect(num.x,num.y,num.w,num.h)
        for numi in num.imgnames:
            numnum=Ddm_button(imgs_path+"/"+numi,num.x+5,height)
            num.buttons.append(numnum)
            height+=40

    def render(num):
        pygame.draw.rect(dis,[255]*3,[num.x,num.y,num.w,num.h],border_radius=20)
        for numi in num.buttons:
            numi.render()

    def update(num):
        for numi in num.buttons:
            numi.update()

scrolX=0
scrolY=0

cr=cl=cu=cd=False

dis=pygame.display.set_mode([0,0],pygame.FULLSCREEN)
disWidth=dis.get_width()
disHeight=dis.get_height()-55
dis=pygame.display.set_mode([disWidth,disHeight])
pygame.display.set_caption("Alien platformer")
icon=pygame.image.load("img/player/a run/01.png")
pygame.display.set_icon(icon)
cubeimgs=utils.load_imgs("img/level/cubes")
portal_imgs=utils.load_imgs("img/level/depth portal")
alimgs=utils.load_imgs("img/zombaliens/zombaliens")
levimgs=utils.load_imgs("img/level/strange")
non_binary=utils.load_imgs("img/level/mouving cubes/gender_fluid")
spikes=utils.load_imgs("img/level/spikes",0.2)

imgs=cubeimgs+portal_imgs+alimgs+levimgs+non_binary+spikes
curent=0
selected_cube=None
menu_y=(disHeight/2)-menuHeight/2
stbddm=Drop_down_menu(53,menu_y+5,"img/level/cubes")
dpbddm=Drop_down_menu(53,menu_y+4,"img/level/depth portal")
albddm=Drop_down_menu(53,menu_y+125,"img/zombaliens/zombaliens")
lebddm=Drop_down_menu(53,menu_y+200,"img/level/strange")
mcbddm=Drop_down_menu(53,menu_y+250,"img/level/mouving cubes/gender_fluid")
ssbddm=Drop_down_menu(53,menu_y+285,"img/level/spikes")
selected=None
stb=Button("img/level/cubes/01.png",3,menu_y+5)
dpb=Button("img/level/depth portal/01.png",3,menu_y+45)
tbb=Button("img/level/overs imgs/trash bin.png",3,menu_y+85)
mpb=Button("img/level/overs imgs/cursor.png",3,menu_y+125)
alb=Button("img/zombaliens/glupix/a run/01.png",3,menu_y+165)
leb=Button("img/level/icon.png",3,menu_y+205)
mcb=Button("img/level/mouving cubes/tram/right/02.png",3,menu_y+245)
ssb=Button("img/level/spikes/01.png",3,menu_y+285)
def menu_renderer_820():
    pygame.draw.rect(dis,[255,255,255],[0,(disHeight/2)-menuHeight/2,50,menuHeight],border_bottom_right_radius=25,border_top_right_radius=25)
    stb.render()
    stb.update()
    tbb.render()
    tbb.update()
    dpb.render()
    dpb.update()
    mpb.render()
    mpb.update()
    alb.render()
    alb.update()
    leb.render()
    leb.update()
    mcb.render()
    mcb.update()
    ssb.render()
    ssb.update()
    if stb.activated==True:
        stbddm.render()
        stbddm.update()
    if dpb.activated==True:
        dpbddm.render()
        dpbddm.update()
    if alb.activated==True:
        albddm.render()
        albddm.update()
    if leb.activated==True:
        lebddm.render()
        lebddm.update()
    if mcb.activated==True:
        mcbddm.render()
        mcbddm.update()
    if ssb.activated==True:
        ssbddm.render()
        ssbddm.update()

def cube_loader_500():
    global cubes
    try:
        f=open("levels/"+str(level),"rb")
        cubes=pickle.load(f)
        f.close()
    except:
        print("error big error")

def cube_saver_3500():
    f=open("levels/"+str(level),"wb")
    pickle.dump(cubes,f)
    f.close()

def cube_deletor_3000(mpos):
    global selected_cube
    for numi0 in cubes:
        bb=imgs[numi0[2]].get_rect(topleft=numi0[:2])
        bb.width=bb.width*numi0[3]/50
        bb.height=bb.height*numi0[3]/50
        if selected_cube==bb:
            selected_cube=None
        if bb.collidepoint([mpos[0],mpos[1]]):
            cubes.remove(numi0)
memubb=pygame.Rect(0,(disHeight/2)-menuHeight/2,50,menuHeight)

selectedllist=None
def selecter_updater_2120(mpos):
    global selected,click,selected_cube,selectedllist
    for numi0 in cubes:
        bb=imgs[numi0[2]].get_rect(topleft=numi0[:2])
        bb.width=bb.width*numi0[3]/50
        bb.height=bb.height*numi0[3]/50
        if not selected_cube==None:
            selected_cube.width=imgs[selectedllist[2]].get_width()*selectedllist[3]/50
            selected_cube.height=imgs[selectedllist[2]].get_height()*selectedllist[3]/50
        if click==True and bb.collidepoint([mpos[0],mpos[1]]) :
            selected_cube=bb
            selectedllist=numi0
            slider.set_value(selectedllist[3])
        if bb.collidepoint([mpos[0]+scrolX,mpos[1]+scrolY]):
            adaptselecter0=pygame.transform.scale(selecter0,[bb.width+20,bb.height+20])
            dis.blit(adaptselecter0,[(bb.x-scrolX)-10,(bb.y-scrolY)-10])
    if selected_cube!=None:
        adaptselecter1=pygame.transform.scale(selecter1,[selected_cube.width+20,selected_cube.height+20])
        dis.blit(adaptselecter1,[(selected_cube.x-scrolX)-10,(selected_cube.y-scrolY)-10])
        slider.updater(click)
        slider.render(dis)
        selectedllist[3]=slider.value

astraunauts=[]
cubes=[]
cube_loader_500()
clock=pygame.time.Clock()
while True:
    clock.tick(60)
    dis.fill([0,0,0])
    mX,mY=pygame.mouse.get_pos()
    if not memubb.collidepoint([mX,mY]) and selected!=tbb and selected!=mpb:
        imgs[curent].set_alpha(100)
        dis.blit(imgs[curent],[mX-imgs[curent].get_width()//2,mY-imgs[curent].get_height()//2])#blit cube mousepos
        imgs[curent].set_alpha(255)
    scrolX+=(cr-cl)*5
    scrolY+=(cd-cu)*5
    for numi0 in cubes:
        new_imgs=pygame.transform.scale(imgs[numi0[2]],[imgs[numi0[2]].get_width()*numi0[3]/50,imgs[numi0[2]].get_height()*numi0[3]/50])
        dis.blit(new_imgs,[numi0[0]-scrolX,numi0[1]-scrolY])
    
    pygame.draw.rect(dis,[150,133,255],[0,654-scrolY,disWidth,disHeight+scrolY])#grond
    pygame.draw.rect(dis,[250,250,250],[-3,654-scrolY,disWidth+6,disHeight+scrolY],3)#grond
    for numi1 in pygame.event.get():
        if numi1.type==pygame.KEYDOWN:
            if numi1.key==pygame.K_RIGHT:
                cr=True
            if numi1.key==pygame.K_LEFT:
                cl=True
            if numi1.key==pygame.K_UP:
                cu=True
            if numi1.key==pygame.K_DOWN:
                cd=True
            if numi1.key==pygame.K_SPACE:
                curent+=1
                if curent==len(imgs):
                    curent=0
        if numi1.type==pygame.KEYUP:
            if numi1.key==pygame.K_RIGHT:
                cr=False
            if numi1.key==pygame.K_LEFT:
                cl=False
            if numi1.key==pygame.K_UP:
                cu=False
            if numi1.key==pygame.K_DOWN:
                cd=False
        if numi1.type==pygame.MOUSEBUTTONDOWN:
            click=True
            if pygame.mouse.get_pressed()[2] or selected==tbb:
                if not memubb.collidepoint([mX,mY]):
                    cube_deletor_3000([mX+scrolX,mY+scrolY])
            elif pygame.mouse.get_pressed()[0]:
                mX+=scrolX
                mY+=scrolY
                if not memubb.collidepoint([mX-scrolX,mY-scrolY]) and not dpbddm.ddmbbx.collidepoint([mX-scrolX,mY-scrolY]) and not stbddm.ddmbbx.collidepoint([mX-scrolX,mY-scrolY]) and selected!=tbb and selected!=mpb and not albddm.ddmbbx.collidepoint([mX-scrolX,mY-scrolY]) and not lebddm.ddmbbx.collidepoint([mX-scrolX,mY-scrolY]):
                    cubes.append([mX-imgs[curent].get_width()//2,mY-imgs[curent].get_height()//2,curent,50,])
        if numi1.type==pygame.QUIT:
            cube_saver_3500()
            exit()
    menu_renderer_820()
    if selected==mpb:
        selecter_updater_2120([mX,mY])
    click=False
    pygame.display.update()
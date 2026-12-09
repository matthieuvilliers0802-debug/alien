import pygame
import json
from scripts import ui
from . import numshare
txtsise=50
dialog=None
curentpoint=None
indialog=False
alienfont=pygame.font.Font("fonts/alien font.ttf",txtsise)
maxsym=0
butlis=[]


def load_dialog():
    global dialog,curentpoint,indialog,maxsym,butlis

    disheight=pygame.display.get_surface().get_height()
    f=open("scripts/dialog.json")
    dialog=json.load(f)
    curentpoint=dialog["start point"]
    indialog=True
    f.close()
    numabc="azertyuiopqsdfghjklmwxcvbn  "
    numsum=0
    for numi in range(len(numabc)):
        numsum+=alienfont.size(numabc[numi])[0]
    maxsym=int(pygame.display.get_surface().get_width()/(numsum/len(numabc)))
    createbuttons()

def render(dis:pygame.surface.Surface,clic):
    global txtsise,maxsym,butlis
    if indialog==False or numshare.mp.state_of_anim=="die":
        return
    yodatext=dialog[curentpoint]["txt"]
    x=0
    y=0
    for numi in butlis:
        numi.render(dis,clic)
    for numi in range(int(len(yodatext)/maxsym)+1):
        yodatextimg=alienfont.render(yodatext[numi*maxsym:(numi+1)*maxsym],0,[255,255,175])
        dis.blit(yodatextimg,[x,y])
        y+=50
def text_swaper(index:int):
    global curentpoint,indialog
    yodachoices=dialog[curentpoint]["choice"]
    chosenchoice=yodachoices[index]
    curentpoint=chosenchoice["next"]
    if curentpoint=="z":
        indialog=False
        numshare.Epress=False
        return
    createbuttons()

def createbuttons():
    butlis.clear()
    choicelis=dialog[curentpoint]["choice"]
    numx,numy=0,0
    for numi in range(len(choicelis)):
        if numi==0:
            numx,numy=0,500
        if numi==1:
            numx,numy=0,600
        butlis.append(ui.Text_buton([200,200,255],choicelis[numi]["text"],[numx,numy]))
        butlis[-1].slot=lambda numi=numi:text_swaper(numi)

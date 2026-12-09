import pygame
pygame.init()

class Slider:
    def __init__(num,name,sise,coordinatis=[0,0],rect_color=[255,255,255],outline_color=[155,133,255],line_color=[0,0,0],fill_color=[255,255,255],circle_color=[0,0,0],circle_radius=7,value=50,max_value=100,font=pygame.font.Font(None,30)):
        num.sise=sise
        num.coordinatis=coordinatis
        num.rect_color=rect_color
        num.outline_color=outline_color
        num.line_color=line_color
        num.circle_radius=circle_radius
        num.max_value=max_value
        num.circle_color=circle_color
        num.state=None
        num.fill_color=fill_color
        num.font=font
        num.name=name
        num.value=value

        num.lbbx=pygame.Rect(num.coordinatis[0]+0.05*num.sise[0],num.coordinatis[1]+(2/3)*num.sise[1],sise[0]*0.9,10)
        num.cbbx=pygame.Rect((num.lbbx.left+num.lbbx.width*value/max_value)-circle_radius,num.lbbx.centery-circle_radius,circle_radius*2,circle_radius*2)
        num.rbbx=pygame.Rect(num.coordinatis,num.sise)
    
    def set_value(num,value):
        num.value=value
        num.cbbx=pygame.Rect((num.lbbx.left+num.lbbx.width*value/num.max_value)-num.circle_radius,num.lbbx.centery-num.circle_radius,num.circle_radius*2,num.circle_radius*2)


    def render(num,dis):
        text=num.font.render(f"{num.name}: {int(num.value)}/{num.max_value}",True,num.line_color)
        num.tbbx=text.get_rect()
        num.tbbx.centerx=num.rbbx.centerx
        num.tbbx.centery=num.rbbx.y+12
        pygame.draw.rect(dis,num.rect_color,num.rbbx,border_radius=10)
        pygame.draw.rect(dis,num.line_color,num.lbbx)
        pygame.draw.rect(dis,num.fill_color,(*num.lbbx.topleft,num.cbbx.centerx-num.lbbx.x,num.lbbx.height))
        pygame.draw.circle(dis,num.circle_color,num.cbbx.center,num.circle_radius)
        dis.blit(text,num.tbbx)
    
    def updater(num,klick):
        mpos=pygame.mouse.get_pos()
        num.klick=klick
        pygame.display.set_caption(str(num.klick))
        num.state_updater()
        num.delta=num.cbbx.centerx-num.lbbx.left
        num.value=(num.cbbx.centerx-num.lbbx.left)*num.max_value/num.lbbx.width

        if num.state=="mouve":
            num.coordinatis[0]=mpos[0]-num.dx
            num.coordinatis[1]=mpos[1]-num.dy
            num.lbbx=pygame.Rect(num.coordinatis[0]+0.05*num.sise[0],num.coordinatis[1]+(2/3)*num.sise[1],num.sise[0]*0.9,10)
            num.cbbx=pygame.Rect(num.lbbx.left-num.circle_radius+num.delta,num.lbbx.centery-num.circle_radius,num.circle_radius*2,num.circle_radius*2)
            num.rbbx=pygame.Rect(num.coordinatis,num.sise)
        
        if num.state=="slide":
            num.cbbx.centerx=mpos[0]
            if num.cbbx.centerx<num.lbbx.left:
                  num.cbbx.centerx=num.lbbx.left

            if num.cbbx.centerx>num.lbbx.right:
                  num.cbbx.centerx=num.lbbx.right            

            
    def state_updater(num):
        mpos=pygame.mouse.get_pos()
        num.mpos=mpos

        if num.rbbx.collidepoint(mpos) and not num.lbbx.collidepoint(mpos) and not num.cbbx.collidepoint(mpos) and num.klick==True:
            num.state="mouve"
            num.dx=mpos[0]-num.rbbx.x
            num.dy=mpos[1]-num.rbbx.y

        elif (num.lbbx.collidepoint(mpos) or num.cbbx.collidepoint(mpos)) and num.klick==True:
                    num.state="slide"

        if not pygame.mouse.get_pressed()[0]:
                        num.state=None
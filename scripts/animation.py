from .utils import load_imgs
class Animation:
    def __init__(num,path,period,rep=True,sise=None):
        num.rep=rep
        num.period=period
        num.Timer=num.period
        num.imgs=load_imgs(path,sise=sise)
        num.current_img=0
        num.finish=False
    def update(num):
        num.Timer-=1
        if num.Timer==0:
            num.current_img+=1
            num.Timer=num.period
        if num.current_img>=len(num.imgs):
            if num.rep==True:
                num.current_img=0
            else:
                num.finish=True
                num.current_img=len(num.imgs)-1
    def get_current_img(num):
        return(num.imgs[num.current_img])
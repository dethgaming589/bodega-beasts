"""Bakes the DETH MEDIA splash from the maker's own Royal Rescue drawing code, plus a Wildspark cannon."""
import os,sys,ast,math,random
os.environ['SDL_VIDEODRIVER']='dummy'; sys.path.insert(0,'/tmp/wsp/pg'); import pygame
pygame.init(); pygame.display.set_mode((8,8))
src=open(__import__('os').environ['ROYAL_RESCUE_PY']).read(); tree=ast.parse(src)
g=dict(pygame=pygame,math=math,random=random,INK=(22,10,40),PIXEL=3,plain={n:getattr(pygame.draw,n) for n in('polygon','circle','ellipse','rect')})
for n in tree.body:
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in('RING','ROUND','LETTERS') or isinstance(n,ast.FunctionDef) and n.name in('make_word','big_sprite','sleeping_dragon','sleeping_monk','draw_void_rift'):
        exec(compile(ast.Module([n],[]),'rr','exec'),g)
class T:                         # keep the sleepers at their native pixel size
    scale=staticmethod(lambda a,s:a)
real=pygame.transform; W,H=1024,768; sheet=pygame.Surface((W,H),pygame.SRCALPHA); info={}
def put(n,im,x,y): sheet.blit(im,(x,y)); info[n]=(x,y,im.get_width(),im.get_height()); assert x+im.get_width()<=W and y+im.get_height()<=H,n
d,m=g['make_word']('DETH',22),g['make_word']('MEDIA',18); put('deth',d,0,0); put('media',m,d.get_width()+4,0)
def rift(x,y,s,paint):
    a=pygame.Surface((160,160),pygame.SRCALPHA); paint(a,80); g['last']=a
g['pixel_blit']=rift
for k in range(6): g['draw_void_rift'](0,0,200,k*31.4/6); put('rift%d'%k,g['last'],k*162,240)
pygame.transform=T
sl={(n,b):g['sleeping_'+n](b) for n in('dragon','monk') for b in(0,1)}; pygame.transform=real
x=0
for n in('dragon','monk'):
    for b in(0,1): put(f'{n}{b}',sl[n,b],x,404); x+=sl[n,b].get_width()+4
    put(n+'_white',pygame.mask.from_surface(sl[n,0]).to_surface(setcolor=(255,)*4,unsetcolor=(0,0,0,0)),x,404); x+=sl[n,0].get_width()+4
arms=pygame.image.load('pocket/T_PocketArms.png').convert_alpha(); i=int(sys.argv[1]) if len(sys.argv)>1 else 21
gun=arms.subsurface((i%8*48,i//8*32,48,32)); gun=real.rotate(real.scale(gun,(48*8,32*8)),32); gun=real.scale(gun,(gun.get_width()//2,gun.get_height()//2)); put('gun',gun,0,450)
fl=pygame.Surface((48,40),pygame.SRCALPHA)
for c,s in(((255,90,180),1),((255,214,90),.76),((255,250,225),.45)):
    q=[]
    for k in range(18):
        a=k*math.tau/18; r=(1 if k%2==0 else .5)*(1.35 if abs(math.cos(a))>.9 and math.cos(a)>0 else .9)*17*s; q.append((19+math.cos(a)*r,20+math.sin(a)*r*.8))
    pygame.draw.polygon(fl,c,q)
put('flash',real.rotate(real.scale(fl,(192,160)),32),gun.get_width()+8,450)
pygame.image.save(sheet,'pocket/T_PocketSplash.png')
import json; json.dump(info,open('pocket/splash.json','w')); print(info)

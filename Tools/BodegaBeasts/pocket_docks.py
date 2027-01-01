# 1.11.0: a shoreline and a wooden pier on the south edge of every town that lies by the sea.  Art only; collision is patched by dock_sol() in edit_holo_1110.py
import json,subprocess,os,shutil,random
T=json.load(open('pocket/tables.json')); SK=dict(zip(T['SKey'],T['SId'])) if 'SKey' in T else None
KEEP='pocket/predock/'; os.makedirs(KEEP,exist_ok=True)
def load(n):
    f='pocket/'+n+'.png'
    if not os.path.exists(KEEP+n+'.png'): shutil.copy2(f,KEEP+n+'.png')      # always start from the sheet without a dock
    return bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',KEEP+n+'.png','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
def save(n,b): subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1024x768','-i','-','pocket/'+n+'.png'],input=bytes(b),check=True)
def at(b,x,y): i=(y*1024+x)*4; return tuple(b[i:i+4])
def put(b,x,y,c):
    if 0<=x<1024 and 0<=y<768: i=(y*1024+x)*4; b[i:i+4]=bytes(c[:3])+b'\xff'
def mul(c,k): return tuple(min(255,int(v*k)) for v in c[:3])
def lum(c): return c[0]*3+c[1]*6+c[2]
def top(b,x0,x1,y0,y1,n=4):
    d={}
    for y in range(y0,y1):
        for x in range(x0,x1): c=at(b,x,y); d[c]=d.get(c,0)+1
    return sorted(sorted(d,key=lambda c:-d[c])[:n],key=lum)
AV=json.load(open('pocket/docks.json'))                 # area -> first tile of the pier (four wide)
NEW=(2,5,6,7,9,11,12,14); OLD=(8,10,13)
def name(a): return 'Heights' if a==2 else 'Town%d'%(a-5)
def over(a): return 'HeightsOver' if a==2 else 'TownOver%d'%(a-5)
def pier(b,city,px,y0):
    for y in range(y0,752):
        sy=640+((y-y0)%48)
        for x in range(64): put(b,px+x,y,at(city,496+x,sy))
    for y in range(y0,752):                             # rope-dark edges, posts and the shadow on the water
        put(b,px,y,mul(at(b,px,y),.62)); put(b,px+63,y,mul(at(b,px+63,y),.62))
    for x in range(64): put(b,px+x,751,mul(at(b,px+x,751),.55)); put(b,px+x,750,mul(at(b,px+x,750),.7))
    for y in range(752,757):
        for x in range(-1,65): put(b,px+x,y,mul(at(b,px+x,y),.62))
    for yy in (724,746):
        for xx in (-4,62):
            for y in range(-9,7):
                for x in range(6): put(b,px+xx+x,yy+y,(36,28,60) if x in(0,5) or y in(-9,6) else (214,150,98) if y<-5 else (126,78,62) if x<3 else (98,58,54))
def sign(b,x,y):                                        # a blue board with an anchor, one tile wide
    for v in range(3): 
        for u in range(3,14): put(b,x+u,y+14+v,mul(at(b,x+u,y+14+v),.8))
    for v in range(9,16):
        for u in (7,8): put(b,x+u,y+v,(90,58,60))
    A=['0011000','0011000','1111110','0011000','1011010','1111110','0111100']
    for v in range(-3,10):
        for u in range(0,16):
            e=u in(0,15) or v in(-3,9); put(b,x+u,y+v,(36,28,60) if e else (58,120,196))
    for v,r in enumerate(A):
        for u,c in enumerate(r):
            if c=='1': put(b,x+5+u,y-1+v+0,(255,248,232))
def rocks(b,x0,x1,base):
    q=random.Random(x0+7)
    for cx,cy,rx,ry in [(x0+(x1-x0)*f_,732+g_,11+q.random()*3,9+q.random()*3) for f_,g_ in ((.2,4),(.8,6),(.5,0),(.45,14))]:
        for y in range(int(cy-ry)-1,int(cy+ry)+2):
            for x in range(int(cx-rx)-1,int(cx+rx)+2):
                d=((x-cx)/rx)**2+((y-cy)/ry)**2
                if d<1: put(b,x,y,(52,44,76) if d>.8 else base[2] if (x-cx)*.6+(y-cy)<-3.5 else base[1] if (x-cx)*.5+(y-cy)<3 else base[0])
SPOTS={}
def town(a,se):
    n='T_Pocket'+name(a)+se; b=load(n); city=load('T_PocketCity'+se); px=AV[str(a)]*16
    if a in NEW:
        pal=top(city,0,480,660,760); own=pal
        if POND.get(a) and a!=2: x0,x1,y0,y1=POND[a]; own=top(b,x0*16+8,x1*16,y0*16+8,y1*16-4)
        mp=dict(zip(pal,own)) if len(own)==len(pal)==4 else {}
        o=load('T_Pocket'+over(a)+se)
        for y in range(716,768):
            for x in range(1024): i=(y*1024+x)*4; o[i:i+4]=b'\0\0\0\0'
        sand=((255,244,220),(240,214,164)) if a!=14 else ((244,250,255),(206,222,240))
        for x in range(1024):
            m_=__import__('math'); j=720+int(1.5*m_.sin(x*.09)+1.2*m_.sin(x*.031+a)); w_=737+int(1.5*m_.sin(x*.07+2)+1.2*m_.sin(x*.023+a))
            if x<34 or x>=990: j=727
            for y in range(j,768):                      # a strip of beach, a foam line, then the sea
                c=sand[0] if y<w_-3 else sand[1] if y<w_ else (236,248,255) if y<w_+2 else mp.get(at(city,x,y),at(city,x,y))
                if y<w_-3 and (x*7+y*13)%61==0: c=sand[1]
                put(b,x,y,c)
        base={5:((108,100,120),(146,138,150),(190,182,184))}.get(a,((104,100,124),(142,140,158),(196,194,204)))
        rocks(b,-4,34,base); rocks(b,990,1028,base)
        save('T_Pocket'+over(a)+se,o)
    pier(b,city,px,(44 if a==2 else 42)*16)
    sign(b,px-32,44*16) if a==2 else sign(b,px-16,42*16)
    save(n,b)
sols=json.load(open('pocket/presol.json'))
def SOL(a,x,y): return sols[str(a)][y*64+x]
POND={}
for a in NEW:
    w=[(x,y) for y in range(20,45) for x in range(64) if SOL(a,x,y)=='w']
    if w: xs=[p for p in w if p[1]==(42 if a!=2 else 31)]; POND[a]=(min(p[0] for p in xs)+2,max(p[0] for p in xs)-1,(41 if a!=2 else 30),(43 if a!=2 else 33))
if __name__=='__main__':
    for a in NEW+OLD:
        for se in ('','_Sp','_Au','_Wi'):
            if os.path.exists('pocket/T_Pocket'+name(a)+se+'.png'): town(a,se)
    print('docks painted',POND)

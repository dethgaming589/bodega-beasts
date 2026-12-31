# Store thumbnail for Bodega Beasts, painted at 480x270 from the game's own art and enlarged 4x
import subprocess,math,random
D='pocket/'; W,H=480,270; random.seed(9)
def load(f,vf='null'):
    p=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.split(',')
    w,h=int(p[0]),int(p[1]); b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    return w,h,b
def crop(im,x,y,w,h): W0,_,b=im; return [[tuple(b[((y+j)*W0+x+i)*4:((y+j)*W0+x+i)*4+4]) for i in range(w)] for j in range(h)]
C=[[(0,0,0)]*W for _ in range(H)]
def put(x,y,c,a=1.0):
    if 0<=x<W and 0<=y<H: o=C[y][x]; C[y][x]=tuple(int(o[k]+(c[k]-o[k])*a) for k in range(3))
mix=lambda p,q,t:tuple(p[k]+(q[k]-p[k])*t for k in range(3))
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
INK=hx('140a22')
# street at sunset: the city battle backdrop, doubled
ar=load(D+'T_PocketArenas.png'); bg=crop(ar,384+60,432+0,240,135)
for y in range(H):
    for x in range(W):
        c=bg[y//2][x//2][:3]
        if y>=196: c=crop_road if False else mix(hx('5a4c78'),hx('32224e'),(y-196)/74); c=mix(c,(0,0,0),.12*(((x//2*7+y//2*13)%29)<3))
        c=mix(c,hx('3a1660'),.38 if y<196 else 0)
        C[y][x]=tuple(map(int,c))
# light fanning out behind the title
for y in range(H):
    for x in range(W):
        dx,dy=x-240,y-150; a=math.atan2(dy,dx); r=math.hypot(dx,dy)
        if y<196 and int((a+math.pi)*18/math.pi)%2: put(x,y,hx('ffb45a'),.16*min(1,r/60))
def shadow(cx,cy,rx,ry):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: put(x,y,INK,.55)
def sprite(px,x,y,s,flip=False,glow=(255,255,255)):
    h,w=len(px),len(px[0]); m={(i,j) for j in range(h) for i in range(w) if px[j][i][3]>200}
    at=lambda i:(w-1-i if flip else i)
    on={(x+at(i)*s+u,y+j*s+v) for i,j in m for u in range(s) for v in range(s)}
    ring={(a+u,b+v) for a,b in on for u in range(-2,3) for v in range(-2,3)}-on
    for a,b in ring: put(a,b,glow)
    for i,j in m:
        for u in range(s):
            for v in range(s): put(x+at(i)*s+u,y+j*s+v,px[j][i][:3])
bt=load(D+'T_PocketBattlers.png')
def beast(sp,pose=0):
    q=crop(bt,(sp%5)*480+pose*80,sp//5*80,80,80)
    return [[(c if c[3]>200 else (0,0,0,0)) for c in r] for r in q]
def base(px): return max(j for j in range(80) if any(c[3]>200 for c in px[j]))
def place(sp,cx,foot,s=2,flip=False,sh=36,glow=(255,255,255)):
    px=beast(sp); shadow(cx,foot-2,sh,7); sprite(px,cx-40*s,foot-(base(px)+1)*s,s,flip,glow)
# the hunter with the cannon, lifted from the splash card and returned to single art pixels
sp=load(D+'ls_sp3.png'); w0,h0,b=sp
def at(x,y): x=int(x);y=int(y); return tuple(b[(y*w0+x)*4:(y*w0+x)*4+3])
NW,NH=66,80; X0,Y0=48.0,270.0
raw=[[at(X0+(i+.5)*4.5,Y0+(j+.5)*4.5) for i in range(NW)] for j in range(NH)]
bgc=at(20,300); seen=set(); todo=[(i,j) for i in range(NW) for j in range(NH) if i in(0,NW-1) or j in(0,NH-1)]
near=lambda c:sum(abs(c[k]-bgc[k]) for k in range(3))<26 or (c[2]>150 and c[2]-c[1]>40 and c[0]<190)
lim=max(j for j in range(NH) if near(raw[j][2]))+1
while todo:
    i,j=todo.pop()
    if (i,j) in seen or not(0<=i<NW and 0<=j<NH) or not (near(raw[j][i]) or j>=lim): continue
    seen.add((i,j)); todo+=[(i+1,j),(i-1,j),(i,j+1),(i,j-1)]
hero=[[(0,0,0,0) if (i,j) in seen else raw[j][i]+(255,) for i in range(NW)] for j in range(NH)]
ys=[j for j in range(NH) if any(c[3] for c in hero[j])]; hf=max(ys)+1
WH=(255,255,255)
place(4,408,232,2,False,44)          # Monolo at the back
place(3,292,182,2,False,1)           # Vesperoo in the air
place(0,336,263,2,False,38)          # Drumlo up front
shadow(74,258,44,8); sprite(hero,14,260-hf*2,2)
# muzzle flash
xs=max(i for j in range(NH) for i in range(NW) if hero[j][i][3]); my=[j for j in range(NH) if hero[j][xs][3]]; mx,mz=14+xs*2+18,260-hf*2+(my[0]+my[-1])+1
for y in range(H):
    for x in range(W):
        dx,dy=x-mx-16,y-mz; a=math.atan2(dy,dx); r=math.hypot(dx,dy); k=1+.55*abs(math.cos(a*4))**6
        for R,c in ((30,'ff4fae'),(23,'ffd23c'),(14,'ffffff')):
            if r<R*k*.8: put(x,y,hx(c))
for _ in range(26):
    a=random.uniform(-.9,.9); r=random.uniform(34,74); c=hx(random.choice(['ff4fae','ffd23c','4dff8f'])); n=random.choice((2,2,4)); x=int((mx+16+math.cos(a)*r)//2*2); y=int((mz+math.sin(a)*r)//2*2)
    for u in range(n):
        for v in range(n): put(x+u,y+v,c)
# title in the game's own lettering
fo=load(D+'T_PocketFont.png')
def word(t,cx,y,s,top,bot,ext):
    on=set(); w=len(t)*6*s-s
    for n,ch in enumerate(t):
        g=crop(fo,(ord(ch)-32)%16*8,(ord(ch)-32)//16*8,8,8)
        if ch=='D':
            top0=min(j for j in range(8) if any(c[3]>128 for c in g[j])); l0=min(i for r in g for i in range(8) if r[i][3]>128)
            pat=['11110','10011','10001','10001','10001','10011','11110']; g=[[(0,0,0,255 if 0<=j-top0<7 and 0<=i-l0<5 and pat[j-top0][i-l0]=='1' else 0) for i in range(8)] for j in range(8)]
        on|={(n*6*s+i*s+u,j*s+v) for j in range(8) for i in range(8) if g[j][i][3]>128 for u in range(s) for v in range(s)}
    mnx=min(p[0] for p in on); mxx=max(p[0] for p in on); ht=max(p[1] for p in on); ox=cx-(mnx+mxx)//2
    pt={(ox+a+(ht-b_)//9,y+b_) for a,b_ in on}
    side={(a-k,b_+k) for a,b_ in pt for k in range(1,6)}
    full=pt|side
    for a,b_ in {(a+u,b_+v) for a,b_ in full for u in range(-3,4) for v in range(-3,4)}: put(a,b_,INK)
    for a,b_ in side: put(a,b_,ext)
    for a,b_ in pt:
        c=mix(top,bot,((b_-y)//3*3)/ht); 
        if (a,b_-1) not in pt or (a,b_-2) not in pt: c=WH
        put(a,b_,c)
word('BODEGA',126,14,6,hx('ff9ad2'),hx('ff2f98'),hx('8a1260'))
word('BEASTS',354,14,6,hx('a8ff9c'),hx('22d868'),hx('0c6a3c'))
raw=bytes(v for r in C for c in r for v in c)
for n,o in ((4,'thumb_1920.png'),):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-i','-','-vf',f'scale=iw*{n}:-1:flags=neighbor','-frames:v','1',D+o],input=raw,check=True)

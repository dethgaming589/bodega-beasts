"""Wildspark Pocket: original map, tiles, font and music."""
import random,zlib,struct,math,array,wave,os,collections,json
from concurrent.futures import ProcessPoolExecutor
D='pocket/'; W,H=64,48; R=random.Random(7)
def png(fn,w,h,px):
    raw=b''.join(b'\0'+bytes(px[y*w*4:(y+1)*w*4]) for y in range(h)); c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(raw,9))+c(b'IEND',b''))
class Im:
    def __init__(s,w,h): s.w,s.h,s.p=w,h,bytearray(w*h*4)
    def set(s,x,y,c,a=255):
        if 0<=x<s.w and 0<=y<s.h: i=(y*s.w+x)*4; s.p[i:i+4]=bytes((*c,a))
    def save(s,n): png(D+n+'.png',s.w,s.h,s.p)
SEASON=int(__import__('os').environ.get('SEASON','1')); SWAP={}
def _t(h): return [int(h[i:i+2],16) for i in (0,2,4)]
def _mix(h,k,u): return '%02x%02x%02x'%tuple(int(a+(b-a)*u) for a,b in zip(_t(h),_t(k)))
def _sw(a,b): SWAP.update(zip(a.split(),b.split()))
LAWN='8cdcae 9ce6ba 78cc9c c8f6d2 b4f0c6'; WILD='72cdb8 84dac6 56b4a0 b4f0dc 96e4d2'; HILL='94deb0 a4e8bc 80d0a0 e0f8e8 bcf4cc'
GREEN='a0dc98 b0e6a4 8ccc88 a4e8b8 b4f0c4 90d8a8 b8e4d4 c8f0e0 a0d4c4 80d09c 90dcaa 6cc08c'
DRY='bccab8 ccd8c6 a6b8a4 f8e6b4 fff0c8 e8d098 f4cc8c fcd8a0 e0b474 f0b088 f8c09c dc9874 f0cc8c f8dca4 deb270 fff2cc b2ccb4 c2dac2 9cbaa2 e2f2dc'
DUSK='8898d0 98a8dc 7484c0 82b8d8 92c6e2 6ea4c8 c4e6f8'
PATHS='dcc090 e8d0a4 a87c50 f2e0ac f8eabe dcc084 f8e8c0 fff2d6 e0c08c bcb8e4 cac8ee 9c98cc f4dca4 fae8bc dcbc80 e8b080 f4c494 cc946c f8d8ac ffe6c4 dcb088 e0d0a4 ecdeb8 bca87c f0d8a4 f8e4b8 d8b880'
BUSHY='2f7a44 4fa648 86cc4c d0ee7c'; PINY='14584c 1f8060 38ac70 84dc84'; PINKY='b8508c f088b4 ffb4d4 ffe8f4'
SHRUB={'g':'1f6e54 35986a 7cd48c','p':'2c5684 4684aa 90c8dc','c':'5a9448 90c054 f4ea80','a':'c06a30 ec9c48 ffe08c','v':'5058b8 8078e0 c8ccff','s':'5e8a70 8cb486 dcf0b0'}
if SEASON==0:
    _sw(LAWN,'9ce49c b2eeaa 82d08a dcfac8 ccf6bc'); _sw(WILD,'86deaa 9ae8b8 66c490 ccf6d2 aef0c6'); _sw(HILL,'a4e6a4 b6f0b2 88d492 e8fadc d0f8c4')
    for h in GREEN.split(): SWAP[h]=_mix(h,'c0f49c',.35)
    _sw(BUSHY,'3c8a48 66bc54 a4de60 e8fa94'); _sw(PINY,'1c6c4c 34985c 60c46c b0ee8c'); _sw(SHRUB['g'],'2c8450 52b464 a8ea88'); _sw(SHRUB['p'],'2c6a84 4c9cac a4e0d8')
if SEASON==2:
    _sw(LAWN,'dcd488 e8e09a c4b86c f4eec4 f0e8b0'); _sw(WILD,'ccc078 d8cc88 a89858 ece2b4 e2d898'); _sw(HILL,'dcd084 e8dc96 c0b068 f4ecc4 f2e6ac')
    for h in GREEN.split(): SWAP[h]=_mix(h,'e8cc70',.68)
    _sw(BUSHY,'a43c2c d8642c f29a3a ffd87c'); _sw(PINY,'6a3c24 a85c2c d88a38 f8c864'); _sw(PINKY,'8c2c3c c84440 ec7450 ffbc88')
    _sw(SHRUB['g'],'7a4424 b46c2c f0b454'); _sw(SHRUB['p'],'6c3c54 a05c64 e0a088'); _sw(SHRUB['c'],'8a642c c49440 f8dc84')
    _sw('447a66 669c7c 98c49c dcf0c4','7c5c34 a88448 d4b468 f4e4a4')
if SEASON==3:
    for h in (LAWN+' '+WILD+' '+HILL+' '+GREEN).split(): SWAP[h]=_mix(h,'f0f6ff',.80)
    for h in (DRY+' '+DUSK).split(): SWAP[h]=_mix(h,'eef4ff',.62)
    for h in PATHS.split(): SWAP[h]=_mix(h,'e4e8f4',.52)
    for ramp in (BUSHY,PINY,PINKY,'447a66 669c7c 98c49c dcf0c4','3a56a4 5480cc 82b4ec d2f0ff','b0502c e07c34 f8ac48 ffe494'):
        a,b,c,d=ramp.split(); _sw(ramp,' '.join((_mix(a,'34506c',.35),_mix(b,'7c9cb8',.45),'cfe2f2','ffffff')))
    for ramp in SHRUB.values():
        a,b,c=ramp.split(); _sw(ramp,' '.join((_mix(a,'4c6c8c',.4),_mix(b,'a4c0d8',.55),'f4faff')))
    _sw('4c9cf0 5cacf8 a8dcff','78b4e8 8cc4f0 dcf2ff')
_HX={}
def hx(h):
    c=_HX.get(h)
    if c is None: q=SWAP.get(h,h); c=_HX[h]=tuple(int(q[i:i+2],16) for i in (0,2,4))
    return c
# ---------------------------------------------------------------- layout
g=[['.']*W for _ in range(H)]; bio=[['m']*W for _ in range(H)]
def rect(x0,y0,x1,y1,c,keep=''):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if 0<=x<W and 0<=y<H and g[y][x] not in keep: g[y][x]=c
def blob(cx,cy,rx,ry,c,on='.',n=.25,s=1):
    q=random.Random(s); a=[q.uniform(0,6.28) for _ in range(3)]
    for y in range(H):
        for x in range(W):
            t=math.atan2(y-cy,x-cx); r=math.hypot((x-cx)/rx,(y-cy)/ry)
            if r<1+n*(math.sin(3*t+a[0])*.5+math.sin(5*t+a[1])*.3) and g[y][x] in on: g[y][x]=c
for y in range(H):
    for x in range(W):
        if math.hypot((x-13)/15,(y-12)/13)<1: bio[y][x]='v'
        elif math.hypot((x-52)/13,(y-31)/11)<1: bio[y][x]='a'
        elif x>30 and y<15: bio[y][x]='s'
def path(*pts):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]): rect(min(x0,x1),min(y0,y1),max(x0,x1)+1,max(y0,y1)+1,'P')
path((32,41),(32,24)); path((14,24),(50,24)); path((24,41),(40,41)); path((44,24),(44,8)); path((14,24),(14,10)); path((50,24),(50,32)); path((18,24),(18,31))
# summit plateau ringed by cliffs, one gate
for x in range(33,58):
    for y in (4,15): g[y][x]='C'
for y in range(4,16): g[y][33]='C'; g[y][57]='C'
rect(44,15,45,15,'P'); g[15][44]='G'; g[15][45]='G'
blob(12,33,6.5,4.2,'w',s=3); blob(13,33,10,6.6,'p',s=4,n=.2)
blob(24,20,7,3.2,'g',s=5); blob(38,29,5,4,'g',s=6); blob(26,30,4,4,'g',s=9)
blob(53,34,6.5,5,'a',s=7); blob(56,26,4,3,'a',s=8); blob(9,12,5.5,5,'v',s=2); blob(20,11,4.5,4.5,'v',s=11); blob(38,9,3.5,3,'s',s=12); blob(52,9,3.6,3,'s',s=13)
# village (houses, spring, fence gardens)
B=[(25,36,0),(37,36,1),(20,42,2)]
for x,y,k in B: rect(x,y,x+4,y+3,'B')
path((27,40),(27,41)); path((39,40),(39,41)); 
rect(24,41,24,42,'P'); rect(32,38,33,43,'P'); rect(31,43,34,45,'P')
H0=(36,43); rect(35,42,38,45,'O')
for x,y in ((36,43),(37,43),(36,44),(37,44)): g[y][x]='H'
# NPCs, signs, guardian
NPC={(30,39):'1',(18,30):'2',(43,17):'3'}; 
for (x,y),c in NPC.items(): g[y][x]=c
SIGN={(31,25):'4',(13,22):'5',(52,24):'6'}
for (x,y),c in SIGN.items(): g[y][x]=c
rect(43,6,46,8,'O'); g[7][44]='M'; g[7][45]='M'; rect(43,8,46,9,'P')
# trees: thick border, scattered woods on 2x2 cells
def free(x,y): return all(0<=x+i<W and 0<=y+j<H and g[y+j][x+i]=='.' for i in(0,1) for j in(0,1))
trees=[]
def tree(x,y):
    if free(x,y): 
        for i in(0,1):
            for j in(0,1): g[y+j][x+i]='T'
        trees.append((x,y))
for y in range(0,H,2):
    for x in range(0,W,2):
        if x<2 or y<2 or x>=W-2 or y>=H-2: tree(x,y)
for y in range(2,H-2,2):
    for x in range(2,W-2,2):
        near=any(g[min(H-1,max(0,y+j))][min(W-1,max(0,x+i))] in 'PBHO123456' for i in(-1,0,1,2) for j in(-1,0,1,2)); p=.62 if not near else .10
        if 16<=x<=42 and 34<=y<=45: p=.06 if near else .22
        if bio[y][x]=='s' and 4<y<15: p=.10
        if R.random()<p: tree(x,y)
rocks=[(x,y) for y in range(2,H-2) for x in range(2,W-2) if g[y][x]=='.' and R.random()<(.13 if bio[y][x] in 'as' else .03) and not any(g[y+j][x+i] in 'P123456HG' for i in(-1,0,1) for j in(-1,0,1))]
for x,y in rocks: g[y][x]='r'
trees.remove((32,46)); rect(32,46,33,46,'P'); rect(32,47,33,47,'E'); SIGN[(35,45)]='7'; g[45][35]='7'
for x in range(W):
    for y in range(H):
        if g[y][x]=='.' and (x in(0,W-1) or y in(0,H-1)): g[y][x]='#'
# rock terraces: each run crosses a path, where plank stairs go up; nothing may be cut off
STAIR=[]; MOUTH=[(41,34),(42,34),(20,17),(21,17)]
def flood0():
    q=collections.deque([(32,42)]); seen={(32,42)}
    while q:
        x,y=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+a,y+b)
            if n not in seen and 0<=n[0]<W and 0<=n[1]<H and g[n[1]][n[0]] in '.PgpavsOEG': seen.add(n); q.append(n)
    return seen
for y,x0,x1,p in((34,28,43,32),(26,7,28,18),(17,6,24,14),(20,34,49,44),(29,47,54,50)):
    STAIR.append((p,y)); left=[x for x in range(p-1,x0-1,-1)]; right=[x for x in range(p+2,x1+1)]
    for run in(left,right):
        for x in run:
            if g[y][x] not in '.r': break
            was=g[y][x]; base=flood0(); g[y][x]='C'
            if len(flood0())<len(base)-(was=='.'): g[y][x]=was; break
for y,x0,x1,p in((34,28,43,32),(26,7,28,18),(17,6,24,14),(20,34,49,44),(29,47,54,50)):   # turn the ends down the slope
    X_=[x for x in range(x0,x1+1) if g[y][x]=='C']
    for x in (X_[0],X_[-1]):
        for k_ in(1,2):
            if (x,y) in MOUTH or g[y+k_][x] not in '.r' or y+k_>34 and k_>1: break
            was=g[y+k_][x]; base=flood0(); g[y+k_][x]='C'
            if len(flood0())<len(base)-(was=='.'): g[y+k_][x]=was; break
for x,y in MOUTH:
    if g[y-1][x]=='r': g[y-1][x]='.'
rocks=[q for q in rocks if g[q[1]][q[0]]=='r']
for x,y in MOUTH:
    if g[y+1][x] in 'gr': g[y+1][x]='.'
assert all(g[y][x]=='C' and g[y+1][x]=='.' for x,y in MOUTH),[g[y][x]+g[y+1][x] for x,y in MOUTH]
for y in range(H):
    for x in range(W):
        if bio[y][x]=='m' and not(15<=x<=45 and y>=35): bio[y][x]='f'
# the cottage for sale sits beside the village path, and the ridge road runs east to Drumhollow
B[2]=(18,37,2); rect(20,42,24,45,'.'); 
for t_ in [t for t in trees if 17<=t[0]<=23 and 35<=t[1]<=41 or t[0]>=52 and 23<=t[1]<=26]: trees.remove(t_); rect(t_[0],t_[1],t_[0]+1,t_[1]+1,'.')
rect(18,37,22,40,'B'); rect(19,41,24,42,'P'); rect(50,24,63,25,'P'); g[24][52]='P'; g[23][52]='6'; SIGN.pop((52,24)); SIGN[(52,23)]='6'
rocks=[q for q in rocks if g[q[1]][q[0]]=='r']; EXITS=((63,24),(63,25))
sol=''.join(c if c in '123456HMGgpavs' else '.' if c in '.PO' else c.lower() if c in 'E7' else '#' for r in g for c in r)
for x_,y_ in EXITS: sol=sol[:y_*W+x_]+'>'+sol[y_*W+x_+1:]
def reach(gate):
    q=collections.deque([(32,42)]); seen={(32,42)}
    while q:
        x,y=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+a,y+b)
            if n in seen or not(0<=n[0]<W and 0<=n[1]<H): continue
            c=sol[n[1]*W+n[0]]
            if c in '.gpavse' or (gate and c=='G'): seen.add(n); q.append(n)
    return seen
a,b=reach(False),reach(True); touch=lambda s,c:any(sol[y*W+x]==c and any((x+i,y+j) in s for i,j in((1,0),(-1,0),(0,1),(0,-1))) for y in range(H) for x in range(W))
print('zones before gate',{c:sum(sol[y*W+x]==c for x,y in a) for c in 'gpavs'},'summit after',sum(sol[y*W+x]=='s' for x,y in b))
print({c:(touch(a,c),touch(b,c)) for c in '123456HGM'}); assert touch(b,'M') and not touch(a,'M') and all(touch(a,c) for c in '1234567HG')
print('\n'.join(''.join(r) for r in g))
GD_=lambda x,y:g[y][x]=='.' and bio[y][x]=='m'
# ---------------------------------------------------------------- painting
G={'m':('8cdcae','9ce6ba','78cc9c','c8f6d2'),'v':('82b8d8','92c6e2','6ea4c8','c4e6f8'),'a':('f0cc8c','f8dca4','deb270','fff2cc'),'s':('b2ccb4','c2dac2','9cbaa2','e2f2dc')}
TF={'m':('2f7a44','4fa648','86cc4c','d0ee7c'),'v':('3a56a4','5480cc','82b4ec','d2f0ff'),'a':('b0502c','e07c34','f8ac48','ffe494'),'s':('447a66','669c7c','98c49c','dcf0c4')}
TG={'g':('1f6e54','35986a','7cd48c'),'p':('2c5684','4684aa','90c8dc'),'a':('c06a30','ec9c48','ffe08c'),'v':('5058b8','8078e0','c8ccff'),'s':('5e8a70','8cb486','dcf0b0'),'c':('5a9448','90c054','f4ea80')}
G['f']=('72cdb8','84dac6','56b4a0','b4f0dc'); TF['f']=('14584c','1f8060','38ac70','84dc84')
im=Im(W*16,H*16); ov=Im(W*16,H*16)
def n2(x,y,s=0): 
    v=math.sin(x*127.1+y*311.7+s*74.7)*43758.5453; return v-math.floor(v)
def vn(x,y,s=0):
    i,j=math.floor(x),math.floor(y); f,h=x-i,y-j; f=f*f*(3-2*f); h=h*h*(3-2*h); L=lambda a,b,t:a+(b-a)*t
    return L(L(n2(i,j,s),n2(i+1,j,s),f),L(n2(i,j+1,s),n2(i+1,j+1,s),f),h)
at=lambda x,y:g[min(H-1,max(0,y))][min(W-1,max(0,x))]
def sea(px,py,c=('4c9cf0','5cacf8','a8dcff','ffffff')):
    # bright water: broad bands with short curved glints
    q=(px+(py//10%2)*13)%26; y=py%10; v=vn(px/30,py/16,8); gl=n2((px+(py//10%2)*13)//26,py//10,9)>.35
    return c[3] if gl and y==4 and 6<=q<=10 else c[2] if gl and (y==4 and 4<=q<=13 or y==5 and q in(3,4,13,14)) else c[1] if v>.5 else c[0]
def tuft(px,py):
    if n2(px//16,py//16,9)<.72: return False
    a,b=px%16-6,py%16-7
    return (a,b) in((0,0),(1,1),(2,1),(3,0),(4,1),(-1,1))
def mid(z): return tuple(int(a*.75+b*.25) for a,b in zip(hx(TG[z][0]),hx(TG[z][1])))
def soft(px,py,chars): # organic tile mask
    qx=px+3.2*(vn(px/7,py/7,1)-.5)*2; qy=py+3.2*(vn(px/7,py/7,2)-.5)*2; return at(int(qx//16),int(qy//16)) in chars
BEDS=[]
for py in range(H*16):
    for px in range(W*16):
        jx=px+14*(vn(px/20,py/20,5)-.5); jy=py+14*(vn(px/20,py/20,6)-.5); bb=bio[min(H-1,max(0,int(jy//16)))][min(W-1,max(0,int(jx//16)))]
        c=G[bb]; v=vn(px/26,py/26,3); k=c[1] if v>.62 else c[0]
        if bb=='f' and vn((px+py)/5,(px-py)/46,14)>.72: k=c[1] if k==c[0] else '96e4d2'
        if tuft(px,py): k=c[2]
        if bb=='m' and any(soft(px+a,py+b,'PGE') for a,b in((7,0),(-7,0),(0,7),(0,-7))): k='b4f0c6'
        k=hx(k)
        if soft(px,py,'PG123456'if False else 'PGE'):
            e=not(soft(px+2,py,'PGE') and soft(px-2,py,'PGE') and soft(px,py+2,'PGE') and soft(px,py-2,'PGE')); b={'f':('dcc090','e8d0a4','a87c50'),'m':('f2e0ac','f8eabe','dcc084'),'v':('bcb8e4','cac8ee','9c98cc'),'a':('f8e8c0','fff2d6','e0c08c'),'s':('dcd8c8','e8e6d8','bcb8a8')}[bb]
            k=hx(b[2] if e else b[1] if vn(px/18,py/14,4)>.55 else b[0]); 
            if n2(px//2,py//2,12)>.975: k=hx(b[2])
        if soft(px,py,'w'):
            e=not soft(px,py-4,'w'); e2=not(soft(px+2,py,'w') and soft(px-2,py,'w') and soft(px,py+2,'w')); w=math.sin(py*.55+3*vn(px/14,py/10,7))
            k=hx('b88c68' if e and py%16>1 else 'e8dcc0' if e2 else sea(px,py))
        im.set(px,py,k)
def shadow(cx,cy,rx,ry):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<1 and 0<=x<im.w and 0<=y<im.h: i=(y*im.w+x)*4; im.p[i:i+3]=bytes(int(im.p[i+t]*(.66,.76,.80)[t]) for t in range(3))
def grassTile(t,ox,oy,z,seed,low=False):
    d,m,l=map(hx,TG[z]); k0=tuple(int(a*.62+b*.10) for a,b in zip(d,m)); P={'l':l,'m':m,'d':d,'k':k0}
    # leafy shrubs: two staggered rows, side leaves fanning out from a bright heart
    ART=('.....k.ll.k.....','..kll.klmk.llk..','.klllmklmkmlllk.','kllmmmdlmdmmmllk','klmmddkmmkddmmlk','kmmdkkmmmmkkdmmk','.kdkkmmddmmkkdk.','kkkkkddkkddkkkkk')
    for r_ in (0,1):
        for b,row in enumerate(ART):
            for a,ch in enumerate(row):
                if ch!='.' and not(low and r_*8+b<8): t.set(ox+(a+r_*8)%16,oy+r_*8+b,P[ch])
for y in range(H):
    for x in range(W):
        if g[y][x] in 'gpavs':
            for a in range(16):
                for b in range(16):
                    im.set(x*16+a,y*16+b,mid(g[y][x]))
            grassTile(im,x*16,y*16,g[y][x],y*99+x)
        elif g[y][x]=='.' and bio[y][x]=='f':
            if n2(x//2,y//2,23)>.74 and n2(x,y,24)>.35:       # drifts of daisies
                for fx,fy in((4,5),(11,11)):
                    for a in range(-3,4):
                        for b in range(-2,4):
                            t_=abs(a)+abs(b); k='ffffff' if t_<=2 and (a or b) and b<3 else '3f9c8c' if t_==3 and b>0 else None
                            if k: im.set(x*16+fx+a,y*16+fy+b,hx(k))
                    im.set(x*16+fx,y*16+fy,hx('ffcc48'))
        elif g[y][x]=='.' and n2(x,y,21)>.86:
            c=hx({'m':('fff2f8','ffd65a','ff9cb4')[int(n2(x,y,22)*3)],'v':'bff4ff','a':'fff0b0','s':'f4f4e0'}[bio[y][x]])
            for fx,fy in((4,5),(11,10)):
                for a,b in((1,0),(-1,0),(0,1),(0,-1)): im.set(x*16+fx+a,y*16+fy+b,c)
                im.set(x*16+fx,y*16+fy,hx('f0a030'))
def rockface(X,Y):
    # rounded boulders: nearest of a jittered grid of stones, lit from the upper left
    best=(99,0,0)
    for j in range(Y//7-1,Y//7+2):
        for i in range(X//9-1,X//9+2):
            cx=i*9+4+(j%2)*4+3*(n2(i,j,31)-.5); cy=j*7+3+2*(n2(i,j,32)-.5); d=((X-cx)/5.4)**2+((Y-cy)/4.4)**2
            if d<best[0]: best=(d,(X-cx)/5.4,(Y-cy)/4.4)
    d,u,v=best; l=-.5*u-.8*v
    return '5c3a34' if d>.98 else 'e0a870' if l>.62 else 'c08050' if l>.12 else '9c6040' if l>-.45 else '7a4a38'
for y in range(H):
    for x in range(W):
        if g[y][x]!='C': continue
        up,dn,lf,rt=at(x,y-1)!='C',at(x,y+1)!='C',at(x-1,y)!='C',at(x+1,y)!='C'
        if dn:
            for a in range(16):
                for b in range(16,20):
                    i=((y*16+b)*im.w+x*16+a)*4
                    if y*16+b<im.h and not(at(x,y+1) in 'P'): im.p[i:i+3]=bytes(int(im.p[i+t]*(.66,.76,.80)[t]) for t in range(3))
        for a in range(16):
            for b in range(-6 if up else 0,16):
                X,Y=x*16+a,y*16+b; wob=int(2*vn(X/5,y,34))
                if (lf and a<1+int(2*n2(Y//4,x,35))) or (rt and a>14-int(2*n2(Y//4,x,36))) : continue
                k=rockface(X,Y)
                if up and b<-1+wob: k='4a302e' if b==-6 else 'f0c890' if b<-3 else 'd49c64'
                if dn and b>=14: k='4a302e'
                if lf and a<3 or rt and a>12: k='4a302e' if (lf and a<2 or rt and a>13) else '7a4a38'
                im.set(X,Y,hx(k))
for x,y in STAIR:                                       # split-log steps between two posts
    for a in range(-3,35):
        for b in range(-8,19):
            X,Y=x*16+a,y*16+b
            if a<1 or a>30: k='3c2c34' if a in(-3,34) or b in(-8,18) else 'e8dcc4' if b<-5 else '9a7058' if a%4 else '7c5648'
            else:
                q=(b+8)%6; k='6a4a40' if q==5 else 'fff0cc' if q==0 else 'c89c6c' if q==4 else 'e4c490' if n2(X//7,(b+8)//6,37)>.35 else 'd8b47e'
            im.set(X,Y,hx(k))
for x,y in MOUTH[::2]:                                  # tunnel mouths, two tiles wide
    for a in range(-6,38):
        for b in range(-12,18):
            u=(a-15.5)/21; v=(b-17)/29; d=math.hypot(u,v)
            if d<1 and b<17:
                k='4a302e' if d>.95 else rockface(x*16+a,y*16+b) if d>.70 else '3a2632' if d>.62 else '1c1424' if b<8 else '2a1e30'
                im.set(x*16+a,y*16+b,hx(k))
def blobshade(t,cx,cy,r,cols,seed,ry=None,clip=None):
    ry=ry or r; q=random.Random(seed); lumps=[(0,0,1)]+[(math.cos(i*.9)*.62,math.sin(i*.9)*.55,.52+q.random()*.1) for i in range(7)]; px={}
    for Y in range(int(cy-ry*1.3),int(cy+ry*1.3)+1):
        for X in range(int(cx-r*1.3),int(cx+r*1.3)+1):
            best=None
            for i,(a,b,s) in enumerate(lumps):
                u,v=((X-cx)/r-a*.8)/s*1.25,((Y-cy)/ry-b*.8)/s*1.25; d=u*u+v*v
                if d<1: z=math.sqrt(1-d)*s+.2*b; best=max(best or (-9,),(z,-.45*u-.75*v+.45*math.sqrt(1-d)+.28*(n2(X,Y,seed)-.5)-.35*(Y-cy)/ry))
            if best: px[X,Y]=best[1]
    for (X,Y),l in px.items():
        edge=any((X+a,Y+b) not in px for a,b in((1,0),(-1,0),(0,1),(0,-1))); c='241c3c' if edge else cols[3] if l>.95 else cols[2] if l>.50 else cols[1] if l>.02 else cols[0]
        t(X,Y,hx(c))
BUSH={}
def bush(X,Y,cols,seed):
    # one plump tree: overlapping leaf clumps, each lit from the upper left
    if SEASON==0 and seed%3==0 and cols==TF['m']: cols=('b8508c','f088b4','ffb4d4','ffe8f4')
    key=(cols,seed%5)
    if key not in BUSH:
        q=random.Random(seed%5+3); L=[]; px={}
        for r_,yy in enumerate(range(-13,15,6)):
            half=17*math.sqrt(max(0,1-(yy/18)**2)); n=max(1,round(half*2/8.5)); I=list(range(n)); q.shuffle(I)
            for i in I: L.append(((i+.5)*2*half/n-half+q.uniform(-1,1),yy+q.uniform(-1,1),5.9+q.random()*.9))
        for a,b,s_ in L:
            for y in range(int(b-s_)-1,int(b+s_)+2):
                for x in range(int(a-s_)-1,int(a+s_)+2):
                    u,v=(x-a)/s_,(y-b)/s_; d=u*u+v*v
                    if d<1: px[x,y]=-.35*u-.8*v-(.7 if d>.66 and v>0 else 0)-y*.034-x*.014
        out={}
        for (x,y),l in px.items():
            e=any((x+a,y+b) not in px for a,b in((1,0),(-1,0),(0,1),(0,-1)))
            out[x,y]=tuple(int(c*.52) for c in hx(cols[0])) if e else hx(cols[3] if l>.78 else cols[2] if l>.18 else cols[1] if l>-.48 else cols[0])
        BUSH[key]=out
    shadow(X+2,Y+27,17,6)
    for b in range(19,31):
        for a in range(-4,5): im.set(X+a,Y+b,hx('4a3440' if abs(a)==4 or b==30 else 'a87850' if a<0 else '7a5440'))
    for (x,y),c in BUSH[key].items():
        im.set(X+x,Y+8+y,c)
        if y<-2: ov.set(X+x,Y+8+y,c)
PINE={}
def pine(X,Y,cols,seed):
    # stacked skirts of drooping boughs, drawn bottom to top
    key=(cols,seed%4)
    if key not in PINE:
        q=random.Random(seed%4+11); px={}
        for yb,hw,ht in((25,15.5,17),(17,14,16),(9,11.5,15),(1,8.5,14),(-6,5,11)):
            ph=q.uniform(0,6); n=hw/2.6
            for x in range(-17,18):
                f=abs(x)/hw
                if f>1: continue
                drop=2.4*abs(math.sin(x/hw*n+ph)); bot=yb-5*f*f+drop; top=yb-ht*(1-f**1.25)
                for y in range(int(math.floor(top)),int(bot)+1):
                    t=(y-top)/max(1,bot-top); l=.62-.75*t-.42*x/hw+.5*(abs(math.sin(x/hw*n+ph+y*.25))-.5)
                    px[x,y]=-1 if y>=int(bot)-0 else l
        out={}
        for (x,y),l in px.items():
            e=any((x+a,y+b) not in px for a,b in((1,0),(-1,0),(0,1),(0,-1)))
            out[x,y]=tuple(int(c*.55) for c in hx(cols[0])) if e else hx(cols[3] if l>.66 else cols[2] if l>.26 else cols[1] if l>-.2 else cols[0])
        PINE[key]=out
    shadow(X+3,Y+27,17,6)
    for b in range(24,32):
        for a in range(-3,4): im.set(X+a,Y+b,hx('3c2830' if abs(a)==3 or b==31 else '94644a' if a<0 else '6c4640'))
    for (x,y),c in PINE[key].items():
        im.set(X+x,Y+2+y,c)
        if y<4: ov.set(X+x,Y+2+y,c)
def cottage(X,Y,w,c,wall,d0,d1,over=True):
    # hipped shingle roof with a round attic window, chimney, stone footing and window boxes
    d,m,l=c; shadow(X+w//2+3,Y+61,w//2+3,6); K='40384e'
    def p(a,b,k):
        im.set(X+a,Y+b,hx(k)); (ov.set(X+a,Y+b,hx(k)) if over and b<14 else None)
    for b in range(-7,10):
        for a in range(12,22): p(a,b,K if a in(12,21) or b in(-7,-3) else 'e4dcd4' if b<-3 else 'b86a5c' if (b%4 and (a+b//4*3)%5) else '94504a')
    for b in range(37):
        ins=max(0,int((1-b/30)*13)) if b<30 else 0
        for a in range(ins,w-ins):
            k=l if b<4 else d if b%6==3 else m
            if b%6==4 and b>4: k=l
            if (a+(b//6%2)*5)%10==0 and b%6 in(5,0,1,2) and b>4: k=d
            if a>w-ins-2-(w-2*ins)*.24 and k!=d: k=m if k==l else d if (a+b)%2 else m
            if SEASON==3 and b<8+int(5*n2(a//4,w,61)): k='c8dcf0' if b>6 and b==7+int(5*n2(a//4,w,61)) else 'f8fcff'
            if b in(33,34): k='fff8ec'
            if b==35: k='c8bcc4'
            if a in(ins,w-1-ins) or b in(0,36): k=K
            p(a,b,k)
    cx=w//2
    for b in range(11,28):
        for a in range(-9,10):
            t=math.hypot(a,b-19)
            if t<8.6: p(cx+a,b,K if t>7.6 else 'fff8ec' if t>5.4 else 'fff8ec' if a==0 or b==19 else 'b8c8ff' if a+b<18 else '8a98e8')
    for b in range(37,64):
        for a in range(4,w-4):
            k=wall if (b-37)%5 else 'd8c8b8'
            if b<40: k='b8a4a4'
            if b>=57: k='a8a4b8' if (b-57)%4==3 or (a+(b//4%2)*4)%8==0 else 'c8c6d4'
            if a in(4,w-5) or b==63: k=K
            if d0<=a<d1 and b>=43: k=K if a in(d0,d1-1) or b==43 else 'fff8ec' if a in(d0+1,d1-2) or b==44 else 'ffe49a' if (a,b)==(d1-5,54) else d if (a-d0)%5==0 else m
            p(a,b,k)
    for wx in (9,w-26):
        if wx+17>d0 and wx<d1: continue
        for b in range(42,58):
            for a in range(17):
                k='fff8ec' if a in(0,16,8) or b in(42,53) else 'c4d0ff' if a%8+b<49 else '8a98e8'
                if b>53: k='8a5a48' if b>55 else ('ff8aa8','78c860','ffe070','78c860')[(a+b)%4]
                p(wx+a,b,K if b==57 else k)
def fence(x,y,n):
    X,Y=x*16,y*16; shadow(X+n*8+2,Y+14,n*8,3)
    for a in range(n*16):
        q=a%8
        for b in range(1,15):
            k=None
            if b in(6,7,11): k='d4dcec' if b!=7 else 'a4acc8'
            if q<6 and b>=(3 if q in(0,5) else 2 if q in(1,4) else 1): k='8088a8' if q in(0,5) or b==14 or b==(2 if q in(1,4) else 1) else 'ffffff' if q<3 else 'dce4f4'
            if k: im.set(X+a,Y+b,hx(k))
def bed(x,y,seed,cols=('ffffff','ff9c80','ffe070')):
    for i,(a,b) in enumerate(((4,4),(12,5),(3,11),(11,12))):
        X,Y=x*16+a,y*16+b; c=cols[int(n2(x*2+i,y,seed)*len(cols))]
        for u,v in((-2,2),(-1,3),(2,2),(1,3),(0,3)): im.set(X+u,Y+v,hx('4cae74'))
        for u in(-1,0,1):
            for v in(-1,0,1): im.set(X+u,Y+v,hx(c))
        for u,v in((-2,0),(2,0),(0,-2),(0,2)): im.set(X+u,Y+v,hx(c))
        im.set(X,Y,hx('f8a838' if c!='ffe070' else 'e87848'))
def gardens(sol,open_,start,walk,seed,n=9,keep=(),deep=4):
    # fenced flower beds on empty lawn; a fence tile turns solid only if everywhere stays reachable
    def flood(t):
        q_=collections.deque([start]); see={start}
        while q_:
            x,y=q_.popleft()
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                z=(x+a,y+b)
                if z not in see and 0<=z[0]<W and 0<=z[1]<H and t[z[1]*W+z[0]] in walk: see.add(z); q_.append(z)
        return see
    q=random.Random(seed); out=[]; base=flood(sol); C=[(x,y) for x in range(3,W-9) for y in range(3,H-4)]; q.shuffle(C)
    for x,y in C:
        if len(out)>=n: break
        w=q.choice((3,4,4,5))
        if not all(open_(x+a,y+b) for a in range(-1,w+1) for b in range(0,deep)) or any(abs(x-o[0])<8 and abs(y-o[1])<5 for o in out) or any(x-1<=a<=x+w and y-1<=b<=y+1 for a,b in keep): continue
        t=list(sol)
        for a in range(w): t[y*W+x+a]='#'
        t=''.join(t)
        if len(flood(t))==len(base)-w: sol=t; base=flood(t); out.append((x,y,w))
    return sol,out
def plant_gardens(L,seed,cols=('ffffff','ff9c80','ffe070')):
    for x,y,w in L:
        for a in range(w):
            for b in(1,2): bed(x+a,y+b,seed,cols)
        fence(x,y,w)
for x,y in sorted(trees,key=lambda t:t[1]):
    (bush if bio[y][x]=='m' else pine)(x*16+16,y*16,TF[bio[y][x]],x*7+y); continue
    X,Y=x*16+16,y*16; b=bio[y][x]; shadow(X+1,Y+28,14,5)
    for b2 in range(14):
        for a in range(-4,5):
            if abs(a)<=3+(b2>10): im.set(X+a,Y+17+b2,hx('241c3c' if abs(a)==3+(b2>10) or b2==13 else '8a5a3c' if a<0 else '5e3a34'))
    split=Y # rows above the solid tiles go on the overlay so walkers pass behind
    def put(px,py,c,split=split): im.set(px,py,c); (ov.set(px,py,c) if py<split+6 else None)
    blobshade(put,X,Y+5,15,TF[b],x*7+y,18)
for x,y in rocks: shadow(x*16+8,y*16+13,7,3); blobshade(lambda a,b,c:im.set(a,b,c),x*16+8,y*16+8,7,('6a7090','9aa4bc','c4ccdc','f4f8fc') if bio[y][x] not in 'af' else ('6a4438','a06c4a','cc9464','f0cc98') if bio[y][x]=='f' else ('9a4a20','d87a28','ffb040','fff0b0'),x+y*3,6)
roofs=(('b83c5c','e8647c','ffa8b0'),('2c78a8','4ca8d8','a0e0f8'),('a86c1c','e8a438','ffe08c'))
for x,y,k in B: cottage(x*16,y*16,80,roofs[k],('fff4dc','f4f0fc','fff0e0')[k],32 if k==2 else 34,48)
sol,BEDS=gardens(sol,GD_,next((x,40) for x in range(28,40) if sol[40*W+x]=='.'),'.gpavse',5,8,(),3); plant_gardens(BEDS,5)
X,Y=36*16,43*16; shadow(X+16,Y+20,24,14)
for b in range(-8,34):
    for a in range(-8,40):
        r=math.hypot((a-16)/22,(b-14)/17)
        if r<1: im.set(X+a,Y+b,hx('241c3c' if r>.95 else 'e8e0d0' if r>.80 and b<14 else 'b8b0b0' if r>.74 else '2a88b8' if r>.68 else 'c8f8ff' if vn(a/4,b/3,41)>.66 else '64d4f0'))
blobshade(lambda a,b,c:im.set(a,b,c),X+16,Y+9,6,('2a88b8','64d4f0','a8f0ff','ffffff'),5,10)
for (x,y) in SIGN:
    for a in range(1,15):
        for b in range(2,15):
            c='241c3c' if a in(1,14) and b<10 or b in(2,10) else 'c89058' if b<10 else '5e3a34' if 6<=a<=9 else None
            if b in(5,7) and 4<=a<=11: c='5e3a34'
            if c: im.set(x*16+a,y*16+b,hx(c))
for px in range(44*16-22,46*16+22):
    for py in range(6*16,9*16+6):
        r=math.hypot((px-45*16)/36,(py-8*16)/18)
        if .82<r<.92 or .5<r<.56: im.set(px,py,hx('ffd65a'))
im.save('T_PocketMap'); ov.save('T_PocketOver')
# small tiles: 0-4 grass fronts, 5 gate, 6-7 shadow, 8-12 element badges
ti=Im(256,32)
for i,z in enumerate('gpavs'): grassTile(ti,i*16,0,z,i+3,True)
grassTile(ti,176,0,'c',8,True)
for a in range(32):
    for b in range(16):
        if (a//2)%4==0 or b in(3,4,11,12): ti.set(80+a,b,hx('ffd65a' if (a//2)%4==0 and b<14 else 'c08a30'))
for a in range(24):
    for b in range(8):
        if ((a-11.5)/11)**2+((b-3.5)/3.4)**2<1: ti.set(112+a,b,(20,14,40),110)
for a in range(16):
    for b in range(16):
        d=abs(a-7.5)+abs(b-7.5); m=min(abs(a-7.5),abs(b-7.5))
        if d<7 and m<1.6 or d<4: ti.set(144+a,b,hx('ffffff' if d<3 else '9cf0ff'))
        r=math.hypot(a-7.5,b-7.5)
        if 3.6<r<7.6: ti.set(160+a,b,hx('241c3c' if r>6.8 or r<4.4 else 'ffffff'))
        if r<1.2: ti.set(160+a,b,hx('ffd65a'))
ti.save('T_PocketTiles')
# battle backdrops 5 x 384x216
bb=Im(384*2,216*4)
for i,z in enumerate('mpavs'):
    ox,oy=(i%2)*384,(i//2)*216; sky={'m':('6cc4f0','d8f4f4'),'p':('5ab0e8','c8f0f4'),'a':('f0a060','ffe8b0'),'v':('2c2a6c','8878d0'),'s':('88a8d8','f0e8e4')}[z]; gz={'m':'f','p':'f','a':'a','v':'v','s':'s'}[z]; c=G[gz]; f=TF[gz]
    for y in range(216):
        for x in range(384):
            t=int(y/92*7+n2(x%2,y%2,3)*.9)/7; t=min(1,t); k=tuple(int(p+(q-p)*t) for p,q in zip(hx(sky[0]),hx(sky[1])))
            hill=66+14*vn(x/60,1,50+i)+5*vn(x/14,2,51+i); u_=x/17+i*.3; tl=88-(16+14*n2(int(u_),i,4))*(1-abs(u_%1-.5)*2)-2*((x//2)%2)
            if y>hill: k=tuple((p+q)//2 for p,q in zip(k,hx(f[2])))
            if y>tl: k=hx(f[1] if n2(x//2,y//2,5)>.3 and y<tl+6 else f[0])
            if y>94+2*vn(x/9,3,7): k=hx(c[1] if vn(x/50,y/9,8)>.55 else c[0]); k=hx(c[2]) if n2(x//3,y,9)>.97 else k
            for cx,cy,rx,ry in((278,118,86,17),(100,154,92,19)):
                r=math.hypot((x-cx)/rx,(y-cy)/ry)
                if r<1: k=hx(c[2] if r>.93 else c[3] if r<.78 and vn(x/12,y/5,9)>.35 else c[1])
            if z=='v' and y<60 and n2(x,y,60)>.996: k=(255,255,255)
            bb.set(ox+x,oy+y,k)
for y in range(216):
    for x in range(384):
        t=min(1,int(y/92*7+n2(x%2,y%2,3)*.9)/7); k=tuple(int(p+(q-p)*t) for p,q in zip(hx('f08a6a'),hx('ffe2b8')))
        u=x//22; top=20+int(26*n2(u,1,71))
        if y>top: k=hx('b87a88' if not(x%22 in(5,6,12,13) and y%8 in(2,3,4) and n2(x//7,y//8,72)>.45) else 'ffe08a')
        h=x//32; q=x%32; r0=46+int(5*n2(h,2,73)); br=('a8483e','c0604a','7e3a4a','c89a6a','5a8a8c')[int(n2(h,3,74)*5)]
        if r0<=y<95:
            k=hx(br); k=tuple(int(c*(.86 if (y-r0)%4==3 or (x+(y//4%2)*4)%8==0 else 1)) for c in k)
            if y<r0+5: k=hx('f0e4cc' if y>r0 and (x//2)%2 or y==r0+1 else '5a3a44')
            for wx in(5,18):
                if wx<=q<wx+8 and r0+9<=y<r0+20: k=hx('f4ecdc' if q in(wx,wx+7) or y in(r0+9,r0+19) else '7ab8d8' if q+y<wx+r0+18 else '4a7ea8')
            if 5<=q<13 and y>=r0+27: k=hx('f4ecdc' if y>=89 else '3a2a4a' if q in(5,12) else '7a3040')
            if 18<=q<28 and r0+26<=y<r0+36: k=hx('f4ecdc' if q in(18,27) or y in(r0+26,r0+35) else 'ffe08a')
            if q==0: k=hx('4a2a3a')
        if y>=95: k=hx('c8bcb4' if y<104 and x%24 else '8a8088' if y<106 else '6a6678' if vn(x/40,y/9,75)>.5 else '625e70')
        if y>=106 and n2(x//2,y,76)>.97: k=hx('545064')
        for cx,cy,rx,ry in((278,118,86,17),(100,154,92,19)):
            r=math.hypot((x-cx)/rx,(y-cy)/ry)
            if r<1: k=hx('f4e8d0' if r>.94 else '9a90a0' if vn(x/12,y/5,77)>.5 else '928898')
        bb.set(384+x,432+y,k)
for ox in (0,384):
    pg=ox>0; A=('2a1840','5a2a4a','8a3a3a','c8a060') if pg else ('241a3a','3a2a5a','7a4a30','d8a868')
    for y in range(216):
        for x in range(384):
            k=hx(A[0] if y<14 else A[1])
            if not pg and 14<=y<70:                    # cheering stands
                r=(y-14)//11; cx=(x+r*7)%15; cy=(y-14)%11; w=n2((x+r*7)//15,r,81); d=math.hypot(cx-7,cy-4); b=1 if n2((x+r*7)//15,r,82)>.5 else 0
                if d<3.4: k=hx(('5a3426','7a4a32','9a6844','c08a5e')[int(w*4)])
                if d<4.2 and cy<3: k=hx('241c2c')
                if cy>=8 and abs(cx-7)<6: k=hx(('c04a5c','3a6aa8','e0b040','3a8a6a','8a5ac0')[int(n2((x+r*7)//15,r,83)*5)])
            if pg and 14<=y<78:                        # paper screens and pillars
                q=x%48; k=hx('f0dcae' if vn(x/18,y/14,84)>.4 else 'e6cc98') if 7<q<47 else hx('8a2f3a' if 1<q<6 else '4a1a2a')
                if 7<q<47 and (q%10==0 or (y-14)%16==0): k=hx('5a3a34')
            if y in(70,71,78,79): k=hx('241c3c')
            if (70 if not pg else 78)<y<92: k=hx(A[2] if (x//32)%2 else '6a3a28' if not pg else '702c34')
            for lx in range(36,384,78):                # lanterns
                r=math.hypot((x-lx)/9,(y-20)/11)
                if r<1: k=hx('241c3c' if r>.88 else 'fff0b0' if r<.5 else 'ff8a4a')
                if abs(x-lx)<1 and y<10: k=hx('241c3c')
            if y>=92:
                k=hx('c89a5c' if ((x//48)+(y//14))%2 else 'be8e52') if not pg else hx('7a3440' if ((x//40)+(y//12))%2 else '6c2c3a')
                if y%14==0 and not pg or y==92: k=hx('8a5a34')
            for cx,cy,rx,ry in((278,118,86,17),(100,154,92,19)):
                r=math.hypot((x-cx)/rx,(y-cy)/ry)
                if r<1: k=hx('f4e8d0' if .86<r<.93 else 'ffd65a' if r>.95 else 'e2c48a' if not pg else 'a8505a')
            bb.set(ox+x,648+y,k)
bb.save('T_PocketArenas')
# ---------------------------------------------------------------- pixel font, 5x7 drawn as columns
F='''00000 0005f00 0700070 147f147f14 242a7f2a12 2313086462 3649552250 0005030000 001c224100 0041221c00 14083e0814 08083e0808 0050300000 0808080808 0060600000 2010080402
3e5149453e 00427f4000 4261514946 2141454b31 1814127f10 2745454539 3c4a494930 0171090503 3649494936 064949291e 0036360000 0056360000 0814224100 1414141414 0041221408 0201510906
324979413e 7e1111117e 7f49494936 3e41414122 7f4141221c 7f49494941 7f09090901 3e4149497a 7f0808087f 00417f4100 2040413f01 7f08142241 7f40404040 7f020c027f 7f0408107f 3e4141413e
7f09090906 3e4151215e 7f09192946 4649494931 01017f0101 3f4040403f 1f2040201f 3f4038403f 6314081463 0708700807 6151494543 007f414100 0204081020 0041417f00 0402010204 4040404040
0001020400 2054545478 7f48444438 3844444420 384444487f 3854545418 087e090102 0c5252523e 7f08040478 00447d4000 2040443d00 7f10284400 00417f4000 7c04180478 7c08040478 3844444438
7c14141408 081414187c 7c08040408 4854545420 043f444020 3c4040207c 1c2040201c 3c4030403c 4428102844 0c5050503c 4464544c44 0008364100 00007f0000 0041360800 1008081008 0000000000'''.split()
F[0]='0000000000'; F[1]='00005f0000'; F[2]='0007000700'
fo=Im(128,64)
for i,h in enumerate(F):
    for a in range(5):
        v=int(h[a*2:a*2+2],16)
        for b in range(8):
            if v>>b&1: fo.set(i%16*8+a+1,i//16*8+b,(255,255,255))
fo.save('T_PocketFont'); json.dump(sol,open(D+'solid.json','w'))
# ---------------------------------------------------------------- original music
SR=22050; N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def hz(n): 
    s=N[n[0]]+(1 if '#' in n else -1 if 'b' in n else 0)+12*(int(n[-1])+1); return 440*2**((s-69)/12)
def render(name,bpm,lead,chords,drum,duty,rep):
    q=60/bpm; total=sum(d for _,d in lead)*q; n=int(total*SR); o=[0.0]*n
    def note(f,t,d,v,k):
        a=int(t*SR); m=int(d*SR)
        for i in range(m):
            j=a+i
            if j>=n: break
            s=i/SR; e=min(1,s*120)*math.exp(-s*(2.2 if k!='b' else 1.6))*min(1,(d-s)*60); ph=(s*f*(1+.004*math.sin(s*34)*min(1,s*3)))%1
            w=(1 if ph<duty else -1)*.6+math.sin(6.283*ph)*.4 if k=='l' else 4*abs(ph-.5)-1 if k=='b' else (1 if ph<.25 else -.33)
            o[j]+=w*e*v
    t=0
    for p,d in lead:
        if p!='-': note(hz(p),t*q,d*q*.96,.20,'l'); note(hz(p)*1.004,t*q+.17,d*q*.8,.055,'l')
        t+=d
    beats=int(sum(d for _,d in lead)); 
    for b in range(beats):
        ch=chords[(b//4)%len(chords)]; r=ch[0]
        note(hz(r+'2')*(1.5 if b%4==2 else 1),b*q,q*.9,.26,'b')
        for h in range(2): note(hz(ch[(b*2+h)%3+0]+('4' if len(ch[(b*2+h)%3])<3 else '')),(b+h/2)*q,q*.42,.055,'a')
        if drum:
            for h,(vv,dec) in enumerate(((.20,60),(.07,150)) if b%2==0 else ((.17,35),(.07,150))):
                a=int((b+h/2)*q*SR); rr=random.Random(b*2+h)
                for i in range(int(.09*SR)):
                    if a+i<n: o[a+i]+=(math.sin(6.283*(55*i/SR+2.2*(1-math.exp(-i/SR*40)))) if h==0 and b%2==0 else rr.uniform(-1,1))*vv*math.exp(-i/SR*dec)
    pk=max(map(abs,o)); a=array.array('h',(int(x/pk*20000) for x in o)); w=wave.open(D+name+'.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes()); w.close(); return name,round(total,1)
P=lambda s:[(x.split(':')[0],float(x.split(':')[1])) for x in s.split()]
trail=P('A4:1.5 C5:.5 E5:1 D5:1 B4:1.5 G4:.5 A4:2 F4:1 A4:1 C5:1.5 B4:.5 G4:3 -:1 A4:.5 B4:.5 C5:1 E5:2 G5:1.5 F5:.5 E5:1 C5:1 D5:1 F5:.5 E5:.5 D5:1 B4:1 C5:3 -:1 E5:1 G5:.5 E5:.5 C5:1 A4:1 F5:1.5 E5:.5 D5:2 D5:1 F5:.5 D5:.5 B4:1 G4:1 E5:1.5 D5:.5 C5:2 A4:1 C5:1 F5:1 A5:1 G5:1.5 E5:.5 C5:2 D5:1 E5:.5 D5:.5 B4:1 G4:1 A4:3 -:1')
tc=[('A','C','E'),('G','B','D'),('F','A','C'),('G','B','D'),('A','C','E'),('E','G','B'),('F','A','C'),('G','B','D')]
fight=P('E5:.5 E5:.5 G5:.5 F#5:.5 E5:.5 B4:.5 D5:1 E5:.5 B4:.5 G4:.5 A4:.5 B4:2 C5:.5 C5:.5 E5:.5 D5:.5 C5:.5 G4:.5 B4:1 A4:.5 B4:.5 C5:.5 D5:.5 D#5:2 E5:.5 G5:.5 B5:1 A5:.5 G5:.5 F#5:1 G5:.5 F#5:.5 E5:.5 D5:.5 E5:2 C5:.5 E5:.5 A5:1 G5:.5 F#5:.5 E5:1 D#5:.5 E5:.5 F#5:.5 A5:.5 B5:2')
fc=[('E','G','B'),('E','G','B'),('C','E','G'),('B','D#','F#'),('E','G','B'),('D','F#','A'),('A','C','E'),('B','D#','F#')]
title=P('C5:2 E5:1 G5:1 F5:2 D5:2 E5:1.5 D5:.5 B4:1 G4:1 A4:4 F4:1 A4:1 C5:1 E5:1 D5:2 G5:2 E5:1 D5:1 C5:1 B4:1 C5:4')
tt=[('C','E','G'),('D','F','A'),('E','G','B'),('A','C','E'),('F','A','C'),('G','B','D'),('G','B','D'),('C','E','G')]
city=P('E4:.75 G4:.75 B4:.5 A4:1 G4:.5 E4:.5 D4:.75 E4:.75 G4:.5 E4:2 C5:.75 B4:.75 G4:.5 A4:1 B4:.5 G4:.5 F#4:.75 A4:.75 D5:.5 B4:2 E5:.5 D5:.5 B4:1 -:.5 G4:.5 A4:1 B4:.75 A4:.75 G4:.5 E4:2 C4:.5 E4:.5 G4:.5 B4:.5 A4:1.5 G4:.5 F#4:.75 G4:.75 A4:.5 B4:1 D5:1')
cc=[('E','G','B'),('D','F#','A'),('C','E','G'),('B','D','F#'),('E','G','B'),('A','C','E'),('C','E','G'),('D','F#','A')]
import sys
if __name__=='__main__' and 'music' in sys.argv:
    with ProcessPoolExecutor(4) as ex: print([f.result() for f in (ex.submit(render,'S_PocketCity',92,city,cc,True,.25,1),ex.submit(render,'S_PocketTrail',104,trail,tc,True,.5,1),ex.submit(render,'S_PocketFight',152,fight,fc,True,.25,1),ex.submit(render,'S_PocketTitle',84,title,tt,False,.5,1))])

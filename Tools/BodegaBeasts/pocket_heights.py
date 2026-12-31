"""Wildspark Pocket: Lotus Heights (area 2), sixteen interiors (area 3), gear icons, and the tables that join doors to rooms."""
import random,json,math,collections,zlib,struct
src=open('pocket_world.py').read(); cut=lambda a,b:src[src.index(a):src.index(b)]
D='pocket/'; W,H=64,48; R=random.Random(4)
exec(cut('def png(','# -----')); exec(cut("G={'m'","im=Im(")); exec(cut('def n2(','at=lambda')); exec(cut('def sea(','def soft(')); exec(cut("F='''","fo=Im("))
SHD=cut('def shadow(','def grassTile'); GRS=cut('def grassTile(',"for y in range(H):\n    for x in range(W):\n        if g[y][x] in 'gpavs'"); BLB=cut('def blobshade(','for x,y in sorted(trees')
SPOT={}; WARP={}                                      # (area,x,y) -> action id / (area,x,y,dir)
def paint(t):
    def box(x0,y0,x1,y1,c):
        c=hx(c)
        for y in range(int(y0),int(y1)):
            for x in range(int(x0),int(x1)): t.set(x,y,c)
    def frame(x0,y0,x1,y1,c,l=None,o='241c3c'):
        box(x0,y0,x1,y1,o); box(x0+1,y0+1,x1-1,y1-1,c)
        if l: box(x0+1,y0+1,x1-1,y0+3,l)
    def text(s,x,y,c):
        for i,ch in enumerate(s):
            h=F[ord(ch)-32]
            for a in range(5):
                for b in range(8):
                    if int(h[a*2:a*2+2],16)>>b&1: t.set(x+i*6+a,y+b,hx(c))
    return box,frame,text
# =============================================================== Lotus Heights
g=[['.']*W for _ in range(H)]; gr=[['.']*W for _ in range(H)]
def rect(x0,y0,x1,y1,c,t=None):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if c: g[y][x]=c
            if t: gr[y][x]=t
rect(0,23,61,26,'.','S'); rect(29,15,34,43,'.','S'); rect(23,15,40,17,'.','S')
for q_ in ((2,8,22,9),(2,15,22,16),(21,8,22,22),(41,8,61,9),(41,15,61,16),(41,8,42,22)): rect(*q_,'.','S')
rect(5,37,25,43,'v','v'); rect(38,37,58,43,'v','v'); rect(44,29,52,34,'w','w')
rect(23,1,40,14,'B'); DOJO=[(3,17),(13,17),(43,17),(53,17),(3,10),(13,10),(43,10),(53,10),(13,3),(43,3)]; BLD=[(*p_,6,'home',i_) for i_,p_ in enumerate(DOJO) if i_ in (1,2,3,4,6,9)]+[(3,18,6,'rides',0),(53,3,7,'villa',0),(5,29,6,'heal',0),(15,29,6,'keys',0),(37,29,6,'gun',0)]
for x,y,w,k,i in BLD: rect(x,y,x+w-1,y+(4 if k in('dojo','villa') else 3),'B')
def door(a,xs,y,to):
    for x in xs: g[y][x]='>'; WARP[a,x,y]=to
room=lambda r,d=3:(3,(r%4)*16+7,(r//4)*12+10,d)
for x in (5,6): g[21][x]='@'; SPOT[2,x,21]=31
rect(3,3,10,7,'B')
for x in (6,7): g[7][x]='@'; SPOT[2,x,7]=32
door(2,(7,8),32,room(5)); door(2,(17,18),32,room(6)); door(2,(39,40),32,room(4)); door(2,(0,),24,(1,62,12,1)); door(2,(0,),25,(1,62,13,1))
def spot(a,x,y,i):
    if a==2: g[y][x]='@'
    SPOT[a,x,y]=i
spot(2,56,7,2); spot(2,31,14,3); spot(2,32,14,3); spot(2,58,30,4); spot(2,3,22,22); spot(2,36,19,22)
rect(56,28,60,29,'B')
trees=[]
def tree(x,y):
    if all(0<=x+i<W and 0<=y+j<H and g[y+j][x+i]=='.' and gr[y+j][x+i]=='.' for i in(0,1) for j in(0,1)): rect(x,y,x+1,y+1,'T'); trees.append((x,y))
for x in range(0,W,2): tree(x,0); tree(x,46)
for x in range(18,46):
    if g[0][x]=='.': g[0][x]='#'
for y in range(0,H,2): tree(0,y); tree(62,y)
for x,y in ((11,11),(11,18),(51,11),(51,18),(11,4),(51,4),(24,30),(26,34),(35,33),(13,34),(3,34),(12,28),(22,34),(54,34),(27,17),(36,18),(49,20)): tree(x,y)
LANT=[(28,y) for y in (18,21,28,33,38)]+[(35,y) for y in (21,28,36,41)]+[(x,22) for x in (10,21,46,56)]
LANT=[p for p in LANT if g[p[1]][p[0]]=='.']
for x,y in LANT: g[y][x]='X'
for y in range(H):
    for x in (0,1,62,63):
        if g[y][x] in '.v' and not(x<2 and 23<=y<=26): g[y][x]='#'
g[23][0]=g[26][0]='#'
def solid(g): return ''.join(c if c in 'v@>' else '.' if c=='.' else '#' for r in g for c in r)
sol2=solid(g); seen={(1,24)}; q=collections.deque(seen)
while q:
    x,y=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        n=(x+a,y+b)
        if n not in seen and 0<=n[0]<W and 0<=n[1]<H and sol2[n[1]*W+n[0]] in '.v>': seen.add(n); q.append(n)
for (a,x,y) in list(WARP)+list(SPOT):
    if a==2: assert any((x+i,y+j) in seen for i,j in((1,0),(-1,0),(0,1),(0,-1))),(x,y)
im=Im(W*16,H*16); ov=Im(W*16,H*16); exec(SHD); exec(GRS); exec(BLB); box,frame,text=paint(im)
at=lambda x,y:gr[min(H-1,max(0,y))][min(W-1,max(0,x))]
for py in range(H*16):
    for px in range(W*16):
        t=at(int((px+6*(vn(px/7,py/7,1)-.5))//16),int((py+6*(vn(px/7,py/7,2)-.5))//16)); v=vn(px/26,py/26,3)
        k='a4e8bc' if v>.6 else '94deb0'
        if tuft(px,py): k='80d0a0'
        if n2(px//2,py//2,19)>.991: k='ffc8dc'
        if t=='.' and any(at((px+a)//16,(py+b)//16)=='S' for a,b in((6,0),(-6,0),(0,6),(0,-6))): k='bcf4cc'
        if t=='v': k='7074d0'
        if t=='S':
            u=(py//12); q=(px+(u%2)*10)%20; k='f0e8dc' if n2((px+(u%2)*10)//20,u,5)>.5 else 'e6dcd2'
            if py%12==0 or q==0: k='ccc0bc'
            if any(at((px+a)//16,(py+b)//16)!='S' for a,b in((3,0),(-3,0),(0,3),(0,-3))): k='c0b0b0'
        if t=='w':
            w=math.sin(py*.5+3*vn(px/16,py/10,7)); k=sea(px,py)
            if n2(px//9,py//7,31)>.9 and math.hypot(px%9-4,py%7-3)<3.3: k='5ab86a' if n2(px//9,py//7,32)>.4 else 'ffb0d0'
            if any(at((px+a)//16,(py+b)//16)!='w' for a,b in((3,0),(-3,0),(0,4),(0,-4))): k='c4b4a4'
        im.set(px,py,hx(k))
for y in range(H):
    for x in range(W):
        if g[y][x]=='v': grassTile(im,x*16,y*16,'v',y*99+x)
def roof(X,Y,w,h,c,lip=6):                             # upswept tiled roof
    d,m,l=map(hx,c)
    for b in range(h):
        t=b/(h-1); ins=int((1-t)**1.6*w*.16)-(lip if b>h-4 else 0); 
        for a in range(ins,w-ins):
            up=int(5*max(0,(abs(a-w/2)/(w/2))-.72)/.28) if b>h-8 else 0
            q_=(a-w//2)%8; k=l if b<3 or q_ in(2,3) and b%7<5 else d if q_==7 or b%7==6 else m
            if a>w-ins-(w-2*ins)*.2 and k==l and b>2: k=m
            if SEASON==3 and b<6+int(4*n2(a//4,w,61)): k=hx('c8dcf0' if b>4 and b==5+int(4*n2(a//4,w,61)) else 'f8fcff')
            if a in(ins,w-ins-1) or b in(0,h-1): k=hx('241c3c')
            im.set(X+a,Y+b-up,k)
            if b==h-1:
                for e in range(up): im.set(X+a,Y+b-e,hx('241c3c' if e==0 else 'ffd65a' if up>3 else c[0]))
RC={'red':('7a2430','b83c48','ec7a78'),'jade':('1e5a54','2e8a7a','74ccb0'),'plum':('3c2c6a','5c4a9c','9c8cdc'),'gold':('9a6420','d89a34','ffdc7a'),'blue':('1e4a7a','3478b8','84c4ec'),'amber':('8a4418','d0702c','ffb468'),'moon':('24285a','444c94','98a0e0'),'sky':('3a7a8a','68b4c4','c0ecf0'),'pink':('8a2c60','c8508c','f49cc4'),'moss':('38501c','647e30','a8c45c'),'ink':('2a2430','4c4458','8c8098')}
RC={k_:tuple('%02x%02x%02x'%tuple(int(c_+(255-c_)*u_) for c_ in hx(z_)) for z_,u_ in zip(v_,(.14,.20,.30))) for k_,v_ in RC.items()}
def lantern(X,Y,c='ff6a4a'):
    for b in range(10):
        for a in range(8):
            r=math.hypot((a-3.5)/4,(b-4.5)/5)
            if r<1.05: im.set(X+a,Y+b,hx('241c3c' if r>.85 else 'ffe49a' if r<.5 else c))
def pagoda(X,Y):
    shadow(X+144,Y+220,146,9)
    for i in range(7):
        w=112+i*22; x=X+144-w//2; y=Y+18+i*28
        box(x+8,y+12,x+w-8,y+34,'241c3c'); box(x+9,y+12,x+w-9,y+33,'b83c48')
        for a in range(x+12,x+w-14,14): frame(a,y+17,a+10,y+31,'ffe6a8'); box(a+4,y+17,a+6,y+31,'7a2430')
        roof(x-6,y-4,w+12,18,RC['jade'])
        lantern(x-4,y+16); lantern(x+w-4,y+16)
    box(X+142,Y,X+146,Y+16,'ffd65a'); [im.set(X+144+a,Y+b,hx('ffd65a')) for b in(2,5,8,11) for a in range(-7+b//3,8-b//3)]
    box(X+20,Y+217,X+268,Y+224,'a89ca0'); frame(X+118,Y+192,X+170,Y+224,'8a2f3a','ffd65a'); frame(X+124,Y+197,X+164,Y+224,'5a2430'); box(X+143,Y+197,X+145,Y+224,'241c3c'); box(X+138,Y+210,X+141,Y+214,'ffd65a'); box(X+147,Y+210,X+150,Y+214,'ffd65a')
pagoda(23*16,1*16)
def building(x,y,w,k,i):
    if k=='home': return cottage(x*16,y*16,96,RC[list(RC)[i%len(RC)]],('fff4dc','eef4fc','fcecec','eefaec')[i%4],38,58)
    X,Y=x*16,y*16; w*=16; h=80 if k in('dojo','villa') else 64; shadow(X+w//2+2,Y+h-1,w//2+2,5)
    if k=='dojo':
        c,s=(('plum','THUNDER DOJO'),('pink','PETAL DOJO'),('red','STONE DOJO'),('blue','TIDE DOJO'),('amber','AMBER DOJO'),('moon','MOON DOJO'),('sky','WING DOJO'),('gold','ECHO DOJO'),('moss','BRAMBLE DOJO'),('ink','DRAKE DOJO'))[i]
        frame(X+4,Y+26,X+w-4,Y+h,'e8d8b4')
        for a in range(X+8,X+w-20,20):
            frame(a,Y+46,a+16,Y+70,'fff4d8'); box(a+7,Y+46,a+9,Y+70,'7a5a44'); box(a,Y+57,a+16,Y+59,'7a5a44')
        roof(X-4,Y,w+8,32,RC[c]); frame(X+w//2-len(s)*3-5,Y+33,X+w//2+len(s)*3+5,Y+45,'3a2438'); text(s,X+w//2-len(s)*3,Y+36,'ffe08a')
        frame(X+48,Y+50,X+80,Y+80,RC[c][0]); box(X+50,Y+52,X+63,Y+80,'241c3c'); box(X+65,Y+52,X+78,Y+80,'241c3c'); lantern(X+38,Y+48); lantern(X+82,Y+48)
    elif k=='villa':
        frame(X+4,Y+24,X+w-4,Y+h,'f4ecdc'); box(X+5,Y+50,X+w-5,Y+52,'8a5a3c'); roof(X-3,Y,w+6,28,RC['plum'])
        for a in (12,72,90): frame(X+a,Y+31,X+a+13,Y+46,'8fd4ec'); box(X+a+6,Y+31,X+a+7,Y+46,'5a3a34')
        for a in (10,78): frame(X+a,Y+56,X+a+24,Y+72,'ffe6a0'); box(X+a,Y+72,X+a+24,Y+76,'4fae58')
        frame(X+48,Y+54,X+66,Y+80,'3a7a9a'); im.set(X+62,Y+67,hx('ffd65a'))
    else:
        c,s,wl=dict(heal=('red','HEAL HOUSE','f8f0f0'),keys=('gold','KEY REALTY','d8ecdc'),gun=('plum','VOLT BOLT','b8b4d0'),blade=('blue','IRON PETAL','d8e0ec'),rides=('amber','RIDES','ecd8c0'),home=(list(RC)[i%len(RC)],'',('f0e4d0','dce4ec','ecd8d8','e0ecd8')[i%4]))[k]
        frame(X+2,Y+18,X+w-2,Y+h,wl); roof(X-2,Y,w+4,20,RC[c]); s and frame(X+w//2-len(s)*3-4,Y+21,X+w//2+len(s)*3+4,Y+33,'2a2248'); text(s,X+w//2-len(s)*3,Y+24,'ffe08a')
        for a in (8,70): frame(X+a,Y+38,X+a+18,Y+54,'a4b4f8'); box(X+a+1,Y+39,X+a+17,Y+41,'d4dcff'); box(X+a+8,Y+38,X+a+10,Y+54,'fff8ec'); box(X+a,Y+54,X+a+18,Y+57,'c8c6d4')
        frame(X+32,Y+38,X+64,Y+64,'4a4058'); box(X+34,Y+40,X+47,Y+64,'8fd4ec'); box(X+49,Y+40,X+62,Y+64,'8fd4ec')
        if k=='heal': [box(X+12+a,Y+41+b,X+13+a,Y+42+b,'e0506a') for a in range(10) for b in range(9) if (b<3 and (a-2.5)**2+(b-3)**2<9 or b<3 and (a-6.5)**2+(b-3)**2<9) or b>=3 and abs(a-4.5)<5.5-(b-3)*.95]
for b in BLD: building(*b)
# rune stone in a small cliff
for b in range(48):
    for a in range(80):
        if b>6*vn(a/9,1,40)+(4 if a in(0,79) else 0): v=vn(a/8,b/6,41); im.set(56*16+a,28*16-8+b,hx('241c3c' if b>46 or a in(0,79) else 'b8b2b8' if v>.65 else '948c9c' if v>.35 else '766e84'))
box(58*16+1,30*16-6,59*16-1,30*16+15,'241c3c'); box(58*16+2,30*16-5,59*16-2,30*16+14,'3a3060')
for b in range(14):
    for a in range(10):
        if (a-5)**2+(b-6)**2 in range(9,18) or a==5 and b%3: im.set(58*16+3+a,30*16-4+b,hx('7ae8ff'))
PINK=('b8508c','f088b4','ffb4d4','ffe8f4')
for b in range(96):
    for a in range(128):
        if b>8*vn(a/11,1,77)+(5 if a<3 or a>124 else 0): v=vn(a/10,b/7,78); im.set(48+a,32+b,hx('241c3c' if b>93 or a in(0,127) else 'd4c8bc' if v>.64 else 'b4a8a4' if v>.36 else '908490'))
for b in range(40):
    for a in range(-4,36):
        r=math.hypot((a-15.5)/19,max(0,16-b)/18) if b<16 else abs(a-15.5)/19
        if r<1: im.set(96+a,88+b,hx('6a4a34' if r<.72 and (a//6)%2 else '583c2c' if r<.72 else 'ffd65a' if r<.86 else '241c3c'))
sol2,BEDS=gardens(sol2,lambda x,y:g[y][x]=='.' and gr[y][x]=='.',(1,24),'.v>',6,6); plant_gardens(BEDS,6,('ffffff','ffb0d0','ffe070'))
for x,y in sorted(trees,key=lambda t:t[1]):
    bush(x*16+16,y*16,PINK if (x*3+y)%4 else TF['m'],x*7+y); continue
    X,Y=x*16+16,y*16; shadow(X+1,Y+28,14,5); box(X-4,Y+17,X+5,Y+31,'241c3c'); box(X-3,Y+17,X+4,Y+30,'6a4048'); box(X-3,Y+17,X,Y+30,'8a5a5c')
    def put(px,py,c,split=Y): im.set(px,py,c); (ov.set(px,py,c) if py<split+6 else None)
    blobshade(put,X,Y+5,15,PINK if (x*3+y)%4 else TF['m'],x*7+y,18)
for x,y in LANT:
    X,Y=x*16,y*16; shadow(X+8,Y+14,6,2); frame(X+5,Y+4,X+11,Y+15,'a89ca8'); frame(X+2,Y-6,X+14,Y+5,'ffe08a'); box(X+7,Y-6,X+9,Y+5,'8a8090'); frame(X,Y-10,X+16,Y-5,'8a8094')
for x,y in ((3,22),(36,19)): X,Y=x*16,y*16; box(X+6,Y+9,X+10,Y+15,'5a3a34'); frame(X+1,Y+2,X+15,Y+10,'b83c48'); box(X+4,Y+4,X+12,Y+5,'ffe08a'); box(X+4,Y+7,X+12,Y+8,'ffe08a')
im.save('T_PocketHeights'); ov.save('T_PocketHeightsOver')
# =============================================================== interiors: 4 x 4 rooms of 16 x 12 tiles
g=[['#']*W for _ in range(H)]; im=Im(W*16,H*16); exec(SHD); box,frame,text=paint(im)
FL={'wood':('c08a58','b47e4e','8a5a38'),'tile':('e8f0f0','d4e4e8','b0c4cc'),'mat':('d8c888','ccba78','8a7a48'),'dark':('6a4a5c','60425a','443048'),'cave':('4a4a7a','424070','343060'),'plush':('5a4a8a','524280','3c3064')}
ROOM=['wood','wood','wood','wood','dark','tile','wood','mat','mat','mat','plush','plush','plush','cave','dark','cave']
WALL=['c8d8a8','c86a5a','a8b8e0','8ab0a0','7a78a8','f4e4ea','f0dca0','a890d0','a0d0b0','d8a890','7a2c40','7a2c40','7a2c40','3a3868','4a3c74','3a3868']
AR_=3
def rm(r,cell=None,own=None):
    cell=r if cell is None else cell; ox,oy=(cell%4)*16,(cell//4)*12; X,Y=ox*16,oy*16; fl_=own[1] if own else ROOM[r]; a,b,c=FL[fl_]; wl_=own[2] if own else WALL[r]
    for y in range(oy+3,oy+11):
        for x in range(ox+1,ox+15): g[y][x]='.'
    for y in range(192):
        for x in range(256):
            if y<48: k=wl_; k='241c3c' if y in(0,47) else k; k='f4ecdc' if 40<=y<47 and r not in(13,15) else k
            else:
                k=a if ((x//(16 if fl_!='wood' else 48)+y//(16 if fl_!='wood' else 8))%2) else b
                if fl_=='wood' and y%8==7 or fl_=='mat' and (x%64==0 or y%32==0): k=c
                if y<54: k=c
            if r in(13,15): k='2c2a54' if y<48 and vn(x/12,y/8,r)>.5 else '3a3868' if y<48 else a if vn(x/14,y/10,r)>.5 else b
            if x<14 or x>241 or y>178 and not 110<=x<146: k='1a1433' if x<12 or x>243 or y>180 else '241c3c'
            im.set(X+x,Y+y,hx(k))
    box(X+112,Y+176,X+144,Y+192,'b83c48'); box(X+114,Y+178,X+142,Y+190,'e87a72')
    def put(t,c='X'):
        for (x,y) in t: g[oy+y][ox+x]=c
    def sp(x,y,i): g[oy+y][ox+x]='@'; SPOT[AR_,ox+x,oy+y]=i
    for x in (7,8): g[oy+11][ox+x]='>'
    fr=lambda x0,y0,x1,y1,c,l=None:frame(X+x0,Y+y0,X+x1,Y+y1,c,l)
    bx=lambda x0,y0,x1,y1,c:box(X+x0,Y+y0,X+x1,Y+y1,c)
    def plant(x,y):
        shadow(X+x*16+8,Y+y*16+14,7,3); fr(x*16+4,y*16+6,x*16+12,y*16+15,'c0684a','e08a68')
        for i in range(9): a=i*.7; bx(x*16+7+6*math.cos(a),y*16+1+5*math.sin(a),x*16+10+6*math.cos(a),y*16+4+5*math.sin(a),('2f8050','4fae58','9be070')[i%3])
        put([(x,y)])
    def counter(x0,x1,y,c,l): shadow(X+(x0+x1)*8+8,Y+y*16+15,(x1-x0)*8+9,4); fr(x0*16,y*16-4,x1*16+16,y*16+15,c,l); put([(x,y) for x in range(x0,x1+1)])
    if r<3:                                            # homes: trophy shelf, bed, sofa, wrist-screen
        fr(56,8,200,40,'8a5a3c','c08a58'); bx(58,24,198,26,'5e3a28')
        for x in range(4,12): sp(x,2,19)
        for x in (2,3): sp(x,4,18); sp(x,5,18)
        fr(30,48,66,98,('4a8ac8','c04a5c','7a5ac0')[r],'ffffff'); bx(33,51,63,62,'f8f4ff'); bx(31,64,65,67,'e8d890')
        shadow(X+216,Y+120,20,4); fr(196,92,234,118,('3a8a6a','e0a040','3a6aa8')[r]); fr(192,96,200,120,('3a8a6a','e0a040','3a6aa8')[r]); fr(230,96,238,120,('3a8a6a','e0a040','3a6aa8')[r]); put([(12,6),(13,6),(14,6),(12,7),(13,7),(14,7)])
        for y in range(112,160):
            for x in range(80,176):
                q=math.hypot((x-128)/47,(y-136)/23)
                if q<1: im.set(X+x,Y+y,hx('f4ecdc' if .8<q<.88 else ('c04a5c','3a8a9a','5c4a9c')[r] if q>.5 else 'ffd65a' if q<.2 else ('e87a72','6cc0c4','9c8cdc')[r]))
        plant(1,9); plant(14,9); fr(212,14,236,38,'86cce8'); bx(223,14,225,38,'f4ecdc'); fr(18,14,42,38,'86cce8'); bx(29,14,31,38,'f4ecdc')
        if r==2: plant(1,3); plant(14,3); fr(100,68,156,84,'d8d0e8','ffffff'); put([(x,5) for x in (6,7,8,9)]); shadow(X+128,Y+90,28,3)
    elif r in(3,4):                                    # weapon stores
        for i in range(6): fr(20+i*37,8,50+i*37,38,'3a3458','5a5480')
        for i in range(6):
            for j in range(18): bx(26+i*37+j,32-j,29+i*37+j,35-j,'e8f0f8' if r==3 else '9aa0b8'); 
            bx(25+i*37,30,33+i*37,34,'ffd65a' if r==3 else '5a5480')
        counter(4,11,5,'8a5a3c','c08a58') if r==3 else counter(4,11,5,'5a5480','7ae8ff')
        for x in (1,13): 
            for y in (7,9): fr(x*16+2,y*16-6,x*16+30,y*16+14,'6a4a38','a87850'); bx(x*16+6,y*16-10,x*16+9,y*16+2,'c8d8e8'); bx(x*16+16,y*16-12,x*16+19,y*16+2,'ffd65a'); put([(x,y),(x+1,y)])
        for x in (7,8): sp(x,5,6 if r==3 else 7)
    elif r==5:                                         # healing house
        for x in (24,196): fr(x,10,x+36,38,'ffffff'); [bx(x+9+a,16+b,x+9+a+1,16+b+1,'e0506a') for a in range(18) for b in range(16) if (b<6 and (math.hypot(a-4.5,b-5)<4.8 or math.hypot(a-12.5,b-5)<4.8)) or (b>=6 and abs(a-8.5)<9-(b-5)*.95)]
        counter(5,10,5,'f8f0f8','ff9cb8')
        for x in (7,8): sp(x,5,8)
        for x in (1,13):
            for y in (7,): fr(x*16+2,y*16-6,x*16+30,y*16+30,'9ad8f0','ffffff'); bx(x*16+5,y*16-3,x*16+27,y*16+6,'ffffff'); put([(x,y),(x+1,y),(x,y+1),(x+1,y+1)])
        for i in range(5): fr(92+i*15,66,104+i*15,74,'7ae8ff','ffffff')
        plant(1,3); plant(14,3)
    elif r==6:                                         # realty: little models of homes
        fr(24,8,120,40,'fff8e0'); fr(136,8,232,40,'8ad0e8')
        for i in range(3): bx(32+i*30,22,52+i*30,36,('5a7a34','a8483e','5c4a9c')[i]); [bx(32+i*30+j,21-j,52+i*30-j,22-j,'241c3c') for j in range(8)]; bx(40+i*30,28,45+i*30,36,'ffe08a')
        for i in range(12): bx(142+i*7,14+(i*5)%16,147+i*7,36,('4a8ac8','3a6aa8')[i%2])
        counter(5,10,5,'c89058','ffd65a')
        for x in (7,8): sp(x,5,9)
        plant(1,9); plant(14,9); plant(1,3); plant(14,3)
    elif 7<=r<=12:                                     # dojos and pagoda floors
        pg=r>=10; c=('7a5ac0','3a9a6a','b8503c','40b0d0','5a5ac8','ffc040')[r-7]; c=own[0] if own else c
        for i in range(5): fr(22+i*46,6,48+i*46,42,c); [bx(35+i*46-w,24-9+w if 0 else 24+e*(9-w)-(1 if e>0 else 0),36+i*46+w,25+e*(9-w),'fff4d8') for w in range(9) for e in(-1,1)]; bx(34+i*46,22,37+i*46,27,c)
        for y in range(56,176):
            for x in range(40,216):
                q=math.hypot((x-128)/86,(y-116)/52)
                if .93<q<1 or .46<q<.51: im.set(X+x,Y+y,hx('fff4d8' if q>.9 else c))
        if not pg:
            for y in range(3,10):                      # spectators along both walls
                for x in (1,14):
                    a,b=X+x*16,Y+y*16; k=('5a3426','7a4a32','9a6844','c08a5e')[(x*3+y*5+r)%4]; shadow(a+8,b+14,6,2); frame(a+3,b+5,a+13,b+15,('c04a5c','3a6aa8','e0b040','3a8a6a','8a5ac0')[(y*2+x+r)%5]); frame(a+4,b-4,a+12,b+6,k); box(a+4,b-5,a+12,b-1,'241c2c'); box(a+6,b+1,a+7,b+3,'241c3c'); box(a+9,b+1,a+10,b+3,'241c3c'); put([(x,y)])
        else:
            for x in (2,13):
                for y in (4,8): shadow(X+x*16+8,Y+y*16+14,8,3); fr(x*16+3,y*16-22,x*16+13,y*16+15,'b83c48','ff8a7a'); put([(x,y)])
            if r<12:
                for i in range(4): fr(198+i*3,40+i*4,234-i*3,46+i*4,'c08a58','e8b888')
                sp(13,3,20+r-10); sp(12,3,20+r-10)
        sp(8,5,own[3] if own else 3+r)
        shadow(X+136,Y+94,9,3)
    elif r in(13,14):                                  # hidden places
        if r==13:
            for i in range(26):
                a,b=20+int(214*n2(i,1,90)),50+int(120*n2(i,2,90))
                if not 100<a<156: [bx(a+j//3,b-j,a+4-j//3,b-j+1,('7ae8ff','c89cff','ffffff')[(i+j//4)%3]) for j in range(9)]
            for i in range(18): bx(20+i*12,6+(i*7)%30,23+i*12,9+(i*7)%30,'7ae8ff')
        else:
            for y in (8,24):
                for i in range(26): bx(18+i*8.5,y,24+i*8.5,y+13,('e0503c','f0b040','5ab060','6a8ae0','c86ac0')[i%5]); bx(20+i*8.5,y+3,22+i*8.5,y+9,'f4ecdc')
            for x in (2,12): fr(x*16,100,x*16+32,130,'3a3458','5a5480'); [bx(x*16+8+math.cos(i*.4)*7,115+math.sin(i*.4)*7,x*16+10+math.cos(i*.4)*7,117+math.sin(i*.4)*7,'c8c4d0') for i in range(16)]; put([(x,6),(x+1,6),(x,7),(x+1,7)])
        sp(7,4,16+r-13); shadow(X+120,Y+78,11,3); fr(108,58,132,78,'b8733a','ffd65a'); bx(109,66,131,68,'5e3a28'); bx(118,64,122,71,'ffe08a')
for r in range(15):
    if r not in (7,8,9): rm(r)
for r in (3,4,5,6): g[(r//4)*12+4][(r%4)*16+7]='X'
out={0:(0,22,46,0),1:(1,46,11,0),2:(2,56,8,0),3:(1,40,36,0),4:(2,39,33,0),5:(2,7,33,0),6:(2,17,33,0),10:(2,31,15,0),11:room(10,0),12:room(11,0),13:(2,58,31,0),14:(1,23,36,0)}
for r,t in out.items():
    for x in (7,8): WARP[3,(r%4)*16+x,(r//4)*12+11]=t
im.save('T_PocketInside'); sol3=solid(g)
# ten dojos on their own sheet (area 4)
AR_=4; g=[['#']*W for _ in range(H)]; im=Im(W*16,H*16); exec(SHD); box,frame,text=paint(im)
for i,o_ in enumerate((('7a5ac0','mat','a890d0',10),('d8609c','mat','f4c0d8',11),('b8503c','mat','d8a890',12),('3a8ac8','tile','a0d0e8',23),('d8803c','wood','f0c890',24),('5a5ac8','plush','8088c8',25),('40a0b8','tile','c8ecf0',26),('d8a030','wood','f0dc98',27),('5a8a34','mat','b0cc88',28),('6a5a80','dark','9a8cac',29))): rm(7,i,o_)
for i,(x,y) in enumerate(DOJO):
    for q_ in (7,8): WARP[4,(i%4)*16+q_,(i//4)*12+11]=(2,x+3,y+5,0)
im.save('T_PocketDojos'); sol4=solid(g)
for x in (40,41): WARP[1,x,35]=room(3)
for y in (12,13): WARP[1,63,y]=(2,1,y+12,2)
SPOT.update({(0,22,45):0,(1,46,10):1,(1,23,35):5,(1,24,35):5})
exec(open('pocket_towns.py').read())
k=lambda t:t[0]*4096+t[2]*64+t[1]
json.dump(dict(s2=sol2,s3=sol3,s4=sol4,**extra,spots=[t for t in SPOT],warps=[t for t in WARP],D=dict(SKey=[k(t) for t in SPOT],SId=list(SPOT.values()),WKey=[k(t) for t in WARP],WA=[v[0] for v in WARP.values()],WX=[v[1] for v in WARP.values()],WY=[v[2] for v in WARP.values()],WD=[v[3] for v in WARP.values()])),open(D+'heights.json','w'))
# =============================================================== gear icons, 32 x 32, 8 per row
im=Im(256,96); box,frame,text=paint(im)
def cell(i,shape):                                     # shape(u,v): u along the weapon, v across; drawn on the diagonal with an ink edge
    ox,oy=(i%8)*32,(i//8)*32; px={}
    for y in range(32):
        for x in range(32):
            a,b=x-15.5,15.5-y; u,v=(a+b)/1.4142,(b-a)/1.4142; c=shape(u,v)
            if c: px[x,y]=c
    for y in range(32):
        for x in range(32):
            if (x,y) in px: im.set(ox+x,oy+y,hx(px[x,y]))
            elif any((x+p,y+q) in px for p,q in((1,0),(-1,0),(0,1),(0,-1))): im.set(ox+x,oy+y,hx('241c3c'))
def blade(w,c,l,grip='8a5a3c',guard='ffd65a',tip=18,curve=0,flare=0):
    def s(u,v):
        v-=curve*(u/18)**2
        if -17<u<-9 and abs(v)<1.6: return grip
        if -9<=u<-6 and abs(v)<5: return guard
        if -6<=u<tip:
            ww=w+flare*(u+6)/24; ww=ww if u<tip-5 else ww*(tip-u)/5
            if abs(v)<ww: return l if v>ww*.2 else c
    return s
def gun(L,w,c,l,glow,stock=True):
    def s(u,v):
        if -4<u<L and abs(v-1)<w: return glow if abs(v-1)<.8 and u>2 else l if v>1+w*.3 else c
        if L-3<=u<L+1 and abs(v-1)<w+1.2: return glow
        if -12<u<=-4 and -4<v<3: return c if stock else None
        if -8<u<-3 and -10<v<=-1: return '8a5a3c'
    return s
S=[blade(2,'9aa8b8','e0ecf4'),blade(2.6,'7ab0c8','d8f4ff',guard='3a6aa8',curve=3),blade(5,'6a5ac8','b8b0ff',guard='ffe08a',flare=1.5),
lambda u,v:('ffe08a' if abs(v)<(18-u)*.6 else None) if 9<u<18 else ('ff8a4a' if abs(v)<4 else None) if 7<u<=9 else ('8a5a3c' if -19<u<=7 and abs(v)<1.3 else None),
lambda u,v:next((('4fae58' if int(math.degrees(math.atan2(v-o,u+4)))//9%2 else 'c8f0a0') if math.hypot(u+4,v-o)>5 else 'ffd65a') for o in(5,-6) if 0) if 0 else (('4fae58' if int(math.degrees(math.atan2(v,u+10))+90)//10%2 else 'c8f0a0') if 6<math.hypot(u+10,v)<20 and abs(math.atan2(v,u+10))<.8 else 'ffd65a' if 0<=u+12<7 and abs(v)<2 else None),
lambda u,v:('ffe04a' if (int(u)+int(v))%5==0 else 'e08a2a' if v<0 else 'ffc04a') if math.hypot((u-3)/9,v/8)<1 else ('5a4a8a' if -13<u<=-3 and abs(v)<5 else None),
gun(9,3,'8a94a8','d0dcec','fff0b0',False),gun(12,5.5,'c04a8a','ff9cc8','7ae8ff'),gun(18,2.6,'c07030','ffb860','fff0b0'),gun(13,7,'7a7480','b8b2c0','ff8a4a'),
lambda u,v:('ff8a4a' if abs(v)<.8 else 'e8f4ff' if v>0 else '9ab0c8') if 0<u<18 and abs(v)<(4 if u<13 else (18-u)*.8) else ('b87a34' if -7<u<=0 and abs(v)<5 else '5a4a5c' if -15<u<=-7 and -5<v<0 else None),
blade(1.9,'d86a9c','ffe0f0',grip='3a2a5a',guard='ff9cc0',curve=4,tip=19)]
for i,s in enumerate(S): cell(i,s)
for y in range(32):
    for x in range(32):
        r=math.hypot(x-15.5,y-15.5)
        if r<11: im.set(4*32+x,32+y,hx('241c3c' if r>10 else 'fff0a0' if r>8 and x+y<30 else 'ffd65a' if r>6 or abs(x-15.5)<2 else 'd89a34'))
        if 8<r<13: im.set(5*32+x,32+y,hx('241c3c' if r>12 or r<9 else '7ae8ff' if abs(x-15.5)<5 and y<12 else '5a5480'))
def trophy(i,c,l,gem):
    ox,oy=(i%8)*32,(i//8)*32; bx=lambda a,b,e,f_,k:box(ox+a,oy+b,ox+e,oy+f_,k)
    for y in range(5,18):
        w=9-max(0,y-9)*.75
        for x in range(32):
            if abs(x-15.5)<w: im.set(ox+x,oy+y,hx('241c3c' if abs(x-15.5)>w-1 or y==5 else l if x<13 else c))
            q=math.hypot(abs(x-15.5)-9,y-9.5)
            if 2.6<q<4.6 and abs(x-15.5)>8: im.set(ox+x,oy+y,hx(c))
    bx(13,18,19,23,'241c3c'); bx(14,17,18,23,c); bx(8,23,24,29,'241c3c'); bx(9,24,23,28,'6a4a5c'); bx(13,8,18,13,'241c3c'); bx(14,9,17,12,gem)
for i,t in enumerate([('d89a34','ffdc7a','ffe04a'),('d89a34','ffdc7a','9cf05a'),('d89a34','ffdc7a','f4ead8'),('a8b8d0','f0f8ff','ff8a3c'),('a8b8d0','f0f8ff','c79bff'),('e8c040','fff8c0','ff5a7a'),('5a9a8a','a0e8d0','f4ead8')]): trophy(16+i,*t)
im.save('T_PocketGear')
im=Im(224,16); box,frame,text=paint(im)
for i in range(14):                                    # small shelf trophies: 10 bronze-gold dojo cups, 3 tall elite stars, 1 stone ring
    X=i*16; c,l=('d89a34','ffdc7a') if i<10 else ('a8b8d0','f8fcff') if i<12 else ('e8c040','fff8c0') if i==12 else ('5a9a8a','a0e8d0'); gem=('b894ff','ff9cc4','f07a68','6ac0ff','ffa860','8c94ff','a8f0ff','fff0a0','a8e070','c8b8e0','ff8a3c','c79bff','ff5a7a','f4ead8')[i]
    for y in range(1,9):
        w=5.5-max(0,y-4)*.8
        for x in range(16):
            if abs(x-7.5)<w: im.set(X+x,y,hx('241c3c' if abs(x-7.5)>w-1 or y==1 else l if x<7 else c))
    box(X+1,3,X+3,6,c); box(X+13,3,X+15,6,c); box(X+7,9,X+9,12,c); box(X+4,12,X+12,15,'241c3c'); box(X+5,13,X+11,14,'8a5a6c'); box(X+6,3,X+10,6,'241c3c'); box(X+7,3,X+9,6,gem)
im.save('T_PocketTrophies'); print('spots',len(SPOT),'warps',len(WARP),'reachable',len(seen))

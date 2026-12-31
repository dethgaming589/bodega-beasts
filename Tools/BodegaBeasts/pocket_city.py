"""Wildspark Pocket: Lanternport, an original rowhouse city by a harbor. Same 64 x 48 size as the valley."""
import random,json,math,collections,re,zlib,struct
src=open('pocket_world.py').read()
cut=lambda a,b:src[src.index(a):src.index(b)]
D='pocket/'; W,H=64,48; R=random.Random(12)
exec(cut('def png(','# -----'))                      # image helpers
exec(cut("G={'m'","im=Im(")); exec(cut('def n2(','at=lambda')); exec(cut('def sea(','def soft(')); exec(cut("F='''","fo=Im("))
g=[['.']*W for _ in range(H)]                         # what blocks or triggers
gr=[['.']*W for _ in range(H)]                        # what the ground looks like
def rect(x0,y0,x1,y1,c,t=None):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if c: g[y][x]=c
            if t: gr[y][x]=t
road=lambda *a:rect(*a,'.','R'); walk=lambda *a:rect(*a,'.','S')
walk(2,11,61,14); walk(2,25,61,28); walk(30,0,35,36); road(2,12,63,13); road(2,26,61,27); road(31,0,34,35)
rect(2,36,61,39,'.','D'); rect(0,40,63,47,'w','w'); rect(31,40,34,44,'.','D')
rect(38,16,47,22,'.','K')
for x0,y0,x1,y1 in ((3,2,26,4),(45,2,60,4),(3,16,17,18),(20,16,27,23),(50,16,60,18),(48,30,60,34)): rect(x0,y0,x1,y1,'c','c')
rect(23,18,24,21,'.','.')
# buildings: (x, y, kind)
ROW=[(x,6) for x in range(3,21,3)]+[(x,6) for x in range(46,61,3)]+[(x,20) for x in range(3,18,3)]+[(x,20) for x in range(49,61,3)]+[(x,31) for x in range(3,18,3)]
for x,y in ROW: rect(x,y,x+2,y+4,'B')
SHOP=[(37,7,'corner'),(21,32,'record'),(38,32,'market')]
for x,y,k in SHOP: rect(x,y,x+5,y+3,'B')
g[10][39]=g[10][40]='y'; g[35][23]=g[35][24]='b'
NPC={(43,11):'j',(29,24):'k',(36,38):'l',(12,25):'n'}
SIGN={(36,2):'q',(29,36):'t',(37,24):'u'}
for d in (NPC,SIGN):
    for (x,y),c in d.items(): g[y][x]=c
g[44][33]='z'
LAMP=[(x,y) for y in (11,25) for x in (8,17,26,38,48,57)]+[(8,39),(20,39),(44,39),(56,39)]
LAMP=[p for p in LAMP if g[p[1]][p[0]]=='.']
for x,y in LAMP: g[y][x]='X'
CAR=[(11,12,0),(21,13,1),(51,12,2),(42,26,3),(8,27,2)]
for x,y,k in CAR: rect(x,y,x+2,y,'X')
PROP=[(29,10,'hyd'),(41,29,'hyd'),(25,29,'bin'),(36,15,'bin'),(47,24,'bench'),(41,24,'bench'),(12,39,'crate'),(13,39,'crate'),(50,39,'crate'),(26,39,'crate')]
for x,y,k in PROP: g[y][x]='X'
for x in (38,39,46,47): g[19][x]='X'
trees=[]
def tree(x,y):
    if all(0<=x+i<W and 0<=y+j<H and g[y+j][x+i]=='.' and gr[y+j][x+i]=='.' for i in(0,1) for j in(0,1)): rect(x,y,x+1,y+1,'T'); trees.append((x,y))
for x in range(0,W,2): tree(x,0)
for y in range(0,40,2): tree(0,y); tree(62,y)
for x,y in ((27,5),(27,8),(23,7),(43,5),(43,8),(18,20),(18,16),(36,18),(36,21),(48,16),(48,19),(28,16),(28,20),(28,30),(28,33),(18,30),(45,30),(45,33),(18,33),(36,30)): tree(x,y)
for x in (32,33): g[0][x]='f'
for y in range(40):
    for x in (0,1,62,63):
        if g[y][x] in '.c' and y not in (12,13): g[y][x]='#'
sol=''.join(c if c in 'cfjklnqtuybz' else '.' if c=='.' else '#' for r in g for c in r)
seen={(32,1)}; q=collections.deque(seen)
while q:
    x,y=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        n=(x+a,y+b)
        if n not in seen and 0<=n[0]<W and 0<=n[1]<H and sol[n[1]*W+n[0]] in '.cf': seen.add(n); q.append(n)
for c in 'jklnqtuybzf': assert any(sol[y*W+x]==c and any((x+i,y+j) in seen for i,j in((1,0),(-1,0),(0,1),(0,-1))) for y in range(H) for x in range(W)),c
print('weed tiles',sol.count('c'),'reachable',sum(sol[y*W+x]=='c' for x,y in seen)); json.dump(sol,open(D+'solid_city.json','w'))
# ------------------------------------------------ painting
im=Im(W*16,H*16); ov=Im(W*16,H*16); exec(cut('def shadow(','def grassTile'))
exec(cut('def grassTile(',"for y in range(H):\n    for x in range(W):\n        if g[y][x] in 'gpavs'")); exec(cut('def blobshade(','for x,y in sorted(trees'))
at=lambda x,y:gr[min(H-1,max(0,y))][min(W-1,max(0,x))]
wob=lambda px,py:at(int((px+5*(vn(px/7,py/7,1)-.5))//16),int((py+5*(vn(px/7,py/7,2)-.5))//16))
for py in range(H*16):
    for px in range(W*16):
        t=at(px//16,py//16)
        if t in '.c':
            t2=wob(px,py); v=vn(px/26,py/26,3)
            if t2=='c': k='74a84e'
            else: k='9ce6ba' if v>.6 else '8cdcae'; k='78cc9c' if tuft(px,py) else k; k='b4f0c6' if any(at((px+a)//16,(py+b)//16)=='S' for a,b in((6,0),(-6,0),(0,6),(0,-6))) else k
        elif t=='S': k='c9c0b7'
        elif t=='R': k='8c90a8' if vn(px/30,py/22,6)>.55 else '868aa2'; k='787c96' if n2(px//2,py,7)>.975 else k
        elif t=='K': k='e08468' if 40*16<=px<46*16 and 17*16<=py<22*16 else '58a89c'
        elif t=='D': k='9c6e50' if py%8==7 or (px+(py//8%2)*24)%48==0 else 'd0a070' if n2(px//12,py//8,5)>.5 else 'c49464'
        else:
            w=math.sin(py*.5+3*vn(px/16,py/10,7)); k=sea(px,py)
            if t=='w' and py<40*16+7: k='3a2c3e' if py<40*16+4 else '245a84'
        if t=='S':
            k='e6e2dc' if vn(px/20,py/20,8)>.4 else 'dedad6'
            if px%16==0 or py%16==0: k='c4c0c4'
            if 'R' in (at((px+2)//16,py//16),at((px-2)//16,py//16),at(px//16,(py+2)//16),at(px//16,(py-2)//16)): k='fcfaf4'
        im.set(px,py,hx(k))
def box(x0,y0,x1,y1,c):
    for y in range(y0,y1):
        for x in range(x0,x1): im.set(x,y,hx(c))
# road markings, court lines
for y in (13*16,27*16):
    for x in range(40,W*16-40,24):
        if not 29*16<x<36*16: box(x,y-1,x+12,y+1,'f0c860')
for y in range(24,35*16,24):
    if not any(a*16-8<y<b*16+8 for a,b in((11,15),(25,29))): box(33*16-1,y,33*16+1,y+12,'f0c860')
for a,b in((11,15),(25,29)):
    for x in range(31*16+4,35*16-4,10): box(x,(a-1)*16+2,x+5,a*16-2,'ece8f0'); box(x,b*16+2,x+5,(b+1)*16-2,'ece8f0')
cx,cy=43*16,19*16+8
for y in range(16*16+4,23*16-4):
    for x in range(38*16+4,48*16-4):
        r=math.hypot(x-cx,y-cy); e=x in(38*16+4,38*16+5,48*16-6,48*16-5) or y in(16*16+4,16*16+5,23*16-6,23*16-5)
        arc=any(41<math.hypot(x-hx_,y-cy)<43.2 for hx_ in(39*16,47*16))
        if e or 20<r<22 or x in(cx,cx-1) or arc: im.set(x,y,hx('f4ecdc'))
def hoop(x,y): 
    shadow(x,y+22,7,3); box(x-1,y-6,x+1,y+22,'3a3450'); box(x-10,y-22,x+10,y-6,'241c3c'); box(x-9,y-21,x+9,y-7,'f4f0f8'); box(x-4,y-16,x+4,y-9,'e0503c'); box(x-3,y-15,x+3,y-10,'f4f0f8'); box(x-5,y-7,x+5,y-5,'f08030')
    for i in range(6): 
        for j in(-4,-2,0,2,4): im.set(x+j+(i%2),y-5+i,hx('ffffff'))
hoop(39*16,18*16+8); hoop(47*16,18*16+8)
# weeds
for y in range(H):
    for x in range(W):
        if g[y][x]=='c':
            for a in range(16):
                for b in range(16):
                    im.set(x*16+a,y*16+b,mid('c'))
            grassTile(im,x*16,y*16,'c',y*99+x)
            if n2(x,y,21)>.75:
                for a,b in((1,0),(-1,0),(0,1),(0,-1),(0,0)): im.set(x*16+8+a,y*16+5+b,hx('fff6b0' if a or b else 'f0a030'))
        elif g[y][x]=='.' and gr[y][x]=='.' and n2(x,y,21)>.85:
            for fx,fy in((4,5),(11,10)):
                for a,b in((1,0),(-1,0),(0,1),(0,-1)): im.set(x*16+fx+a,y*16+fy+b,hx('fff2f8'))
                im.set(x*16+fx,y*16+fy,hx('f0a030'))
def sign_text(s,x,y,c):
    for i,ch in enumerate(s):
        h=F[ord(ch)-32]
        for a in range(5):
            v=int(h[a*2:a*2+2],16)
            for b in range(8):
                if v>>b&1: im.set(x+i*6+a,y+b,hx(c))
BR=[('d06454','b44c44'),('ac5468','924258'),('e48a64','cc7050'),('e8c494','d0a878'),('7cb8b8','649ea0'),('bcacdc','a294c8'),('dcd6d0','c2bab8'),('f4d074','dcb458')]
DOOR=['2f5a8a','c04a5c','3a7a5a','f0b040','5a3a7a','241c3c']
def rowhouse(x,y,s):
    X,Y=x*16,y*16; q=random.Random(s*31+5); m,d=BR[q.choices(range(8),(5,4,4,3,2,2,2,1))[0]]; dr=q.choice(DOOR); flip=q.random()<.5; fx=lambda a:47-a if flip else a; style=q.randrange(3)
    for b in range(80):
        for a in range(48):
            if b<10: c='544a5c' if n2(X+a,Y+b,3)>.2 else '4a4152'; c='241c3c' if b==0 or a in(0,47) else '6a5e70' if b==1 else c
            elif b<17: c='241c3c' if b in(10,16) else 'f4ecdc' if b<13 or (a//3)%2 else 'b8a894'
            else:
                c=d if (b%4==0 or (a+(b//4%2)*4)%8==0) else m
                if a in(0,47): c='3a2438'
                if b==79: c='241c3c'
            im.set(X+a,Y+b,hx(c))
    def win(a0,b0,w,h,lit=False,scene=False):
        for b in range(b0-2,b0+h+3):
            for a in range(a0-1,a0+w+1):
                if b<b0: c='f4ecdc'
                elif b>=b0+h: c='f4ecdc' if b<b0+h+2 else '8a7a78'
                elif a in(a0-1,a0+w) or b==b0+h//2: c='3a2438'
                else: c='ffe08a' if lit else ('86cce8' if a-a0+b-b0<w else '4f8cb4')
                if scene and b0<=b<b0+h and a0<=a<a0+w: c='ff8a6a' if math.hypot(a-a0-w*.7,b-b0-3)<2.2 else '6cc070' if b>b0+h-4+math.sin(a*.8) else '9ce0f4'
                if scene and b0<=b<b0+h and (a in(a0-1,a0+w)): c='3a2438'
                im.set(X+fx(a),Y+b,hx(c))
    for i,a in enumerate((6,20,34)): win(a,23,8,15,q.random()<.2)
    win(26,48,15,14,scene=q.random()<.45)
    if style==0:                                      # striped awning over the door
        for b in range(43,49):
            for a in range(4-(b-43)//3,19+(b-43)//3): im.set(X+fx(a),Y+b,hx('241c3c' if b==43 else 'f4ecdc' if (a//3)%2 else dr))
    for b in range(48,73):
        for a in range(6,18):
            c='f4ecdc' if a in(6,17) or b==48 else ('ffe08a' if b<53 else '241c3c' if b==53 else 'ffd65a' if (a,b)==(15,63) else dr)
            im.set(X+fx(a),Y+b,hx(c))
    for i in range(4):                                # white stone steps
        for b in range(71+i*3,74+i*3):
            for a in range(5-i,19+i):
                if 0<=a<48 : im.set(X+fx(a),Y+b,hx('a8a0ac' if b==73+i*3 else 'ffffff' if a<8 else 'ece6e4'))
    box(X+min(fx(28),fx(38)),Y+71,X+max(fx(28),fx(38)),Y+76,'3a2438')
    if style==1:                                      # flower pots
        for a in (22,24,43):
            for i,j,c in((0,0,'c0684a'),(1,0,'c0684a'),(0,1,'8a4030'),(1,1,'8a4030'),(0,-1,'4fae58'),(1,-1,'4fae58'),(0,-2,'ff7a9c'),(1,-3,'ffd65a')): im.set(X+fx(a)+i,Y+76+j,hx(c))
    if q.random()<.5: a=X+q.randint(6,38); box(a,Y+1,a+6,Y+9,'241c3c'); box(a+1,Y+2,a+5,Y+8,'a8483e')
for i,(x,y) in enumerate(ROW): shadow(x*16+26,y*16+79,26,4)
for i,(x,y) in enumerate(ROW): rowhouse(x,y,i)
def shop(x,y,k):
    X,Y=x*16,y*16; m,d,aw,txt={'corner':('d8c49c','bca67e',('d8433c','fff4e4'),"DOT'S BODEGA"),'record':('5a4a8a','4a3c74',('3fc0b0','241c3c'),'LOOP RECORDS'),'market':('8ab0a0','72988a',('f0a838','fff4e4'),'DOCK MARKET')}[k]
    shadow(X+50,Y+63,50,5)
    for b in range(64):
        for a in range(96):
            c='544a5c' if b<8 else 'f4ecdc' if b<11 else d if (b%6==5 or (a+(b//6%2)*6)%12==0) else m
            if b in(0,8,63) or a in(0,95): c='241c3c'
            if 11<=b<23 and 4<=a<92: c='241c3c' if b in(11,22) or a in(4,91) else '2a2248'
            if 26<=b<35 and 2<=a<94: c='241c3c' if b==34 or b==26 else aw[(a//6)%2]
            if 36<=b<56 and (8<=a<30 or 66<=a<88): c='f4ecdc' if b in(36,55) or a in(8,29,66,87) else '241c3c' if a in(19,76) else 'ffe6a0' if (a+b)%23<15 else 'fff6d8'
            if 36<=b<63 and 34<=a<62: c='f4ecdc' if a in(34,61) or b==36 else '241c3c' if a in(47,48) else '8fd4ec' if b<54 and a%14>2 else '3a3458'
            im.set(X+a,Y+b,hx(c))
    sign_text(txt,X+48-len(txt)*3,Y+13,'ffe08a')
    for i,a in enumerate(range(10,29,5)):
        for A in (a,a+58):
            c=['e0503c','f0b040','5ab060','6a8ae0'][i%4]
            for b in range(4):
                for e in range(4):
                    if k=='record' and math.hypot(e-1.5,b-1.5)<2.2: im.set(X+A+e,Y+48+b,hx('241c3c' if (e,b)!=(1,1) else c))
                    elif k!='record': im.set(X+A+e,Y+50+b,hx(c))
for s in SHOP: shop(*s)
# an original mural: sunrise, waves and sound rings on the record shop's neighbour wall
X,Y=9*16,31*16
for b in range(18,46):
    for a in range(1,95):
        r=math.hypot(a-48,b-46); w=46-7-3*math.sin(a*.22)
        c='ffd65a' if r<12 else 'ff9a5a' if r<17 else 'f0647c' if int(r/6)%2 else '6a4aa8'
        if b>w: c='3fc0d0' if b<w+3 else '2a7aa8'
        if b in(18,45) or a in(1,94): c='f4ecdc'
        im.set(X+a,Y+b,hx(c))
sol,BEDS=gardens(sol,lambda x,y:g[y][x]=='.' and gr[y][x]=='.',(32,1),'.cf',8,7); json.dump(sol,open(D+'solid_city.json','w')); plant_gardens(BEDS,8)
for x,y in sorted(trees,key=lambda t:t[1]):
    bush(x*16+16,y*16,TF['m'],x*7+y); continue
    X,Y=x*16+16,y*16; shadow(X+1,Y+28,14,5)
    for b2 in range(14):
        for a in range(-4,5):
            if abs(a)<=3+(b2>10): im.set(X+a,Y+17+b2,hx('241c3c' if abs(a)==3+(b2>10) or b2==13 else '8a5a3c' if a<0 else '5e3a34'))
    def put(px,py,c,split=Y): im.set(px,py,c); (ov.set(px,py,c) if py<split+6 else None)
    blobshade(put,X,Y+5,15,TF['m'],x*7+y,18)
for x,y in LAMP:
    X,Y=x*16+8,y*16+14; shadow(X,Y,5,2)
    for b in range(-40,1):
        for a in range(-5,6):
            c=None
            if b>-30 and abs(a)<=1+(b>-4): c='241c3c' if abs(a)==1+(b>-4) else '4a7a70'
            if -39<=b<=-30 and abs(a)<=4-(b<-37): c='241c3c' if abs(a)==4-(b<-37) or b in(-39,-30) else 'fff4b0' if abs(a)<2 else 'ffd65a'
            if c: im.set(X+a,Y+b,hx(c)); (ov.set(X+a,Y+b,hx(c)) if b<-14 else None)
for x,y,k in ():                                     # parked cars are drawn by the game now (pocket_rides.cpp)
    X,Y=x*16,y*16-8; m,l=(('c04a5c','e87a82'),('3a6aa8','6a9ad8'),('e8e0d0','ffffff'),('3a8a6a','66b890'))[k]; shadow(X+24,Y+22,23,3)
    for b in range(23):
        for a in range(1,47):
            c=None
            if 0<=b<9 and 12-b//2<=a<=35+b//2: c='241c3c' if b==0 or a in(12-b//2,35+b//2,23) else l if b==1 else '9ad8ec' if a+b<30 else '5a94b8'
            if 8<=b<19: c='241c3c' if b in(8,18) or a in(1,46) else l if b==9 else 'f4ecdc' if b==14 else 'ffe08a' if a>43 and b<13 else 'e0503c' if a<4 and b<13 else '241c3c' if a==23 else m
            for wx in(11,36):
                r=math.hypot(a-wx,b-18)
                if r<5: c='241c3c' if r>2.4 else 'c8c4d0'
            if c: im.set(X+a,Y+b,hx(c)); (ov.set(X+a,Y+b,hx(c)) if b<8 else None)
for x,y,k in PROP:
    X,Y=x*16,y*16
    if k!='bench': shadow(X+8,Y+14,6,2)
    for b in range(16):
        for a in range(16):
            c=None
            if k=='hyd' and (5<=a<=10 and b>2 or 3<=a<=12 and 7<=b<=9 or b in(1,2) and 6<=a<=9): c='241c3c' if a in(5,10,3,12) or b in(1,14) else 'ffb04a' if a<7 else 'e0703a'
            if k=='bin' and 3<=a<=12 and 1<=b<=14: c='241c3c' if a in(3,12) or b in(1,4,14) else '6a9a7a' if a%3 else '4a7a5e'
            if k=='bench' and 4<=b<=12: c='241c3c' if b in(4,9,12) and a not in(0,15) else 'b07848' if b<9 else '4a4058' if a in(2,3,12,13) else None
            if k=='crate' and 1<=a<=14 and 1<=b<=14: c='241c3c' if a in(1,14) or b in(1,14) else '7a4e30' if abs(a-b)<2 or b in(5,10) else 'c89058'
            if c: im.set(X+a,Y+b,hx(c))
for (x,y) in SIGN:
    for a in range(1,15):
        for b in range(2,15):
            c='241c3c' if a in(1,14) and b<10 or b in(2,10) else '3a7a9a' if b<10 else '4a4058' if 6<=a<=9 else None
            if b in(5,7) and 4<=a<=11: c='f4ecdc'
            if c: im.set(x*16+a,y*16+b,hx(c))
X,Y=33*16,44*16                                     # telescope on the pier
for b in range(16):
    for a in range(16):
        c='241c3c' if b>8 and a in(5,8,11) else None
        if abs((b-5)+(a-8)*.35)<3 and 2<=a<=13: c='ffd65a' if a in(2,3,12,13) else '8a6ad0'
        if c: im.set(X+a,Y+b,hx(c))
def boat(X,Y,hull,sail):
    for b in range(56):
        for a in range(56):
            c=None
            if 42<=b<53 and (b-42)*.8<=a<=55-(b-42)*.8: c='241c3c' if b in(42,52) or a<(b-42)*.8+1 or a>54-(b-42)*.8 else 'f4ecdc' if b<45 else hull
            if a in(27,28) and 2<=b<42: c='5e3a34'
            if 4<=b<39 and 30<=a<30+(b-4)*.62: c='241c3c' if a>=29+(b-4)*.62 or b==38 else sail if (b//7)%2 else 'fff8ec'
            if 9<=b<39 and 26-(b-9)*.6<a<=25: c='241c3c' if a<27-(b-9)*.6 or b==38 else 'fff8ec'
            if b>=53 and 6<a<50 and n2(a//3,b,9)>.4: c='bfe8f4'
            if c: im.set(X+a,Y+b,hx(c))
# sailboats are drawn by the game now (pocket_rides.cpp)
im.save('T_PocketCity'); ov.save('T_PocketCityOver')

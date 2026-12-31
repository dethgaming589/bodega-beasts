# Ten towns (areas 5-14), sixteen caves (15-18), twenty ruins (19-20), world map, murals, battle backdrops. Runs inside pocket_heights.py.
import os
TOWN=['Drumhollow','Blossom Ferry','Cobblecrest','Coral Quay','Emberdune','Moonmere','Skyreach','Gonggorge','Thornwick','Frostfang']
TLV=[7,10,13,16,19,22,25,28,31,34]
# ground x3, path x3, trees, grass letters, roofs, water edge / coast
BIO=[('a0dc98','b0e6a4','8ccc88','f4dca4','fae8bc','dcbc80','m','gc','amber',0),('a4e8b8','b4f0c4','90d8a8','fae4dc','fff2ec','e4c4bc','k','gp','pink',0),('bccab8','ccd8c6','a6b8a4','dcd6cc','e8e4dc','b8b0ac','s','sa','red',0),
('f8e6b4','fff0c8','e8d098','f0d8a4','f8e4b8','d8b880','m','pc','blue',1),('f4cc8c','fcd8a0','e0b474','e8b080','f4c494','cc946c','a','ag','amber',0),('8898d0','98a8dc','7484c0','b8b0dc','c8c2e8','9890c4','v','vp','moon',1),
('b8e4d4','c8f0e0','a0d4c4','e6e8f4','f2f4fc','c4c8dc','s','sv','sky',0),('f0b088','f8c09c','dc9874','f8d8ac','ffe6c4','dcb088','a','ca','gold',0),('80d09c','90dcaa','6cc08c','e0d0a4','ecdeb8','bca87c','m','gv','moss',1),('e8f4fc','f8fcff','ccdff0','c8d4e8','d8e2f2','a8b4d0','i','sv','ink',0)]
TF['k']=PINK; TF['i']=('6a90b8','98bcdc','d0e6f6','ffffff'); TG0=dict(TG)
CAVES=[0,1,2,3,4,5,6,7,8,9,0,2,4,6,8]                  # which town each cave belongs to; the sixteenth is in Lotus Heights
CNAME=['Rumble Den','Petal Hollow','Boulder Maw','Tidepool Cave','Cinder Tunnel','Moonwell Cave','Gale Grotto','Whisper Shaft','Briar Burrow','Icicle Hall','Bassline Cavern','Granite Deep','Mirage Mine','Cloudroot Cave','Mosslight Cave','Homecoming Cave']
CLV=[TLV[t]+(1 if i<10 else 4) for i,t in enumerate(CAVES)]+[50]
cdoor=lambda q:(15+q//4,(q%2)*32+15,(q%4//2)*24+22,3)
rdoor=lambda k:(19+k//16,(k%16%4)*16+7,(k%16//4)*12+10,3)
TOWNS=[]; NPCS=[]                                      # NPCS: folk (area,x,y,spot id)
def layout(i):
    for seed in range(200):
        q=random.Random(i*1000+seed); b=BIO[i]; coast=b[9]; vx=q.choice((22,28,34,38)); a=5+i
        g=[['.']*W for _ in range(H)]; gr=[['.']*W for _ in range(H)]
        def rc(x0,y0,x1,y1,c,t=None):
            for y in range(max(0,y0),min(H-1,y1)+1):
                for x in range(max(0,x0),min(W-1,x1)+1):
                    if c: g[y][x]=c
                    if t: gr[y][x]=t
        for y0,y1 in ((11,12),(23,25),(37,38)): rc(3,y0,60,y1,'.','S')
        rc(vx,11,vx+3,41,'.','S')
        items=[]; caves=[c for c,t in enumerate(CAVES) if t==i]
        rows=[(10,[('cave',8,c) for c in caves]+[('ruin',5,2*i),('home',6,0)]),(22,[('dojo',8,i),('heal',6,0),('gun' if i%2 else 'blade',6,0),('grassA',9,0),('mon',3,i)]),(36,[('rides',6,0),('home',6,1),('ruin',5,2*i+1),('grassB',9,0),('home',6,2)])]
        ok=True
        for yb,its in rows:
            for _ in range(60):
                its=its[:]; q.shuffle(its); x=q.randint(3,5); pos=[]; fit=True
                free=59-sum(t[1]+2 for t in its)-6
                for n_,w,p in its:
                    if x+w>vx-1 and x<vx+5: x=vx+5
                    if x+w>61: fit=False; break
                    pos.append((n_,x,w,p)); gap=q.randint(2,max(2,min(5,free//len(its)+2))); x+=w+gap
                if fit: break
            if not fit: ok=False; break
            items+=[(n_,x,yb,w,p) for n_,x,w,p in pos]
        if not ok: continue
        wp={}; sp={}
        for n_,x,yb,w,p in items:
            if n_.startswith('grass'): rc(x,yb-(7 if yb==22 else 8),x+w-1,yb-1,b[7][n_=='grassB'],b[7][n_=='grassB']); continue
            h=5 if n_ in('dojo','cave') else 3 if n_ in('ruin','mon') else 4; rc(x,yb-h+1,x+w-1,yb,'B')
            if n_=='dojo':
                for d in (3,4): g[yb][x+d]='>'; wp[x+d,yb]=(4,(i%4)*16+7,(i//4)*12+10,3)
                TD=(x+3,yb+1)
            if n_=='cave':
                for d in (3,4): g[yb][x+d]='>'; wp[x+d,yb]=cdoor(p)
                OUT[cdoor(p)[0],p]=(a,x+3,yb+1,0)
            if n_=='ruin': g[yb][x+2]='>'; wp[x+2,yb]=rdoor(p); OUT['r',p]=(a,x+2,yb+1,0)
            if n_ in('heal','gun','blade','rides'):
                for d in (2,3): g[yb][x+d]='@'; sp[x+d,yb]=dict(heal=30,gun=7,blade=6,rides=31)[n_]
        # shore, pond and wild grass south of the lower street
        side=q.choice((0,1)); L,Rr=(4,vx-3),(vx+6,59)
        if coast: rc(0,43,63,47,'w','w'); rc(vx,39,vx+3,42,'.','S'); y1=41
        else:
            y1=44; A=(L,Rr)[side if min(L[1]-L[0],Rr[1]-Rr[0])<14 else side]; cx=(A[0]+A[1])/2; rx=min(9,(A[1]-A[0])/2)
            for y in range(39,46):
                for x in range(A[0],A[1]+1):
                    if math.hypot((x-cx)/rx,(y-42)/2.9)<1: g[y][x]=gr[y][x]='w'
        for s_,(x0,x1) in enumerate((L,Rr)):
            if coast or s_!=side: rc(x0,40,min(x1,x0+18),y1,b[7][s_],b[7][s_])
        g[26][vx+4]='@'; sp[vx+4,26]=33
        for n,(x,y) in enumerate(((vx-6,25),(vx+9,38))): g[y][x]='@'; sp[x,y]=130+2*i+n; NP=(x,y)
        tr=[]
        def tree(x,y):
            if all(0<=x+m<W and 0<=y+n<H and g[y+n][x+m]=='.' and gr[y+n][x+m]=='.' for m in(0,1) for n in(0,1)): rc(x,y,x+1,y+1,'T'); tr.append((x,y))
        for x in range(0,W,2): tree(x,0); (None if coast else tree(x,46))
        for y in range(0,42 if coast else H,2): tree(0,y); tree(62,y)
        for _ in range(90):
            x,y=q.randrange(2,61),q.randrange(2,45)
            if all(0<=y+n<H and gr[min(H-1,y+n)][min(W-1,x+m)] in '.' and g[min(H-1,y+n)][min(W-1,x+m)]=='.' for m in(-1,0,1,2) for n in(0,1,2)): tree(x,y)
        for y in range(H):
            for x in (0,1,62,63):
                if g[y][x]=='.': g[y][x]='#'
        for x in range(W):
            for y in (0,H-1):
                if g[y][x]=='.': g[y][x]='#'
            if g[H-1][x]=='w': g[H-1][x]='#'
        for y in range(H):
            for x in (0,63):
                if g[y][x]=='w': g[y][x]='#'
        sol=''.join(c if c in 'gpavscw@>' else '.' if c=='.' else '#' for r in g for c in r); st=(vx+1,24); seen={st}; Q=collections.deque(seen)
        while Q:
            x,y=Q.popleft()
            for m,n in((1,0),(-1,0),(0,1),(0,-1)):
                t=(x+m,y+n)
                if t not in seen and 0<=t[0]<W and 0<=t[1]<H and sol[t[1]*W+t[0]] in '.gpavsc': seen.add(t); Q.append(t)
        if not all(any((x+m,y+n) in seen for m,n in((1,0),(-1,0),(0,1),(0,-1))) for x,y in list(wp)+list(sp)): continue
        gs=sum(sol[y*W+x] in 'gpavsc' for x,y in seen)
        if gs<60: continue
        for k_,v_ in wp.items(): WARP[(a,)+k_]=v_
        for k_,v_ in sp.items(): SPOT[(a,)+k_]=v_
        for q_ in (7,8): WARP[4,(i%4)*16+q_,(i//4)*12+11]=(a,TD[0],TD[1],0)
        for n,(x,y) in enumerate(((vx-6,25),(vx+9,38))): NPCS.append((a,x,y,130+2*i+n))
        return dict(i=i,g=g,gr=gr,items=items,trees=tr,sol=sol,start=st,seen=len(seen),grass=gs)
    raise SystemExit('no layout for %d'%i)
OUT={}
TOWNS=[layout(i) for i in range(10)]
for t_ in TOWNS: t_['sol'],t_['beds']=gardens(t_['sol'],lambda x,y:t_['g'][y][x]=='.' and t_['gr'][y][x]=='.',t_['start'],'.gpavsc',t_['i']+40,6)
TRN=[]                                                 # cave trainers (area,x,y,rival index)
def cavern(c):
    if c==15:
        G=[['#']*32 for _ in range(24)]
        for y in range(4,23):
            for x in range(9 if y<14 else 13,24 if y<14 else 19): G[y][x]='.'
        G[23][15]=G[23][16]='>'; G[6][16]='@'; TRN.append((18,32+16,24+6,43))
        return G
    for seed in range(400):
        q=random.Random(c*777+seed); G=[['#' if x<2 or y<3 or x>29 or y>21 or q.random()<.44 else '.' for x in range(32)] for y in range(24)]
        for _ in range(4): G=[['#' if x<2 or y<3 or x>29 or y>21 or sum(G[min(23,max(0,y+n))][min(31,max(0,x+m))]=='#' for m in(-1,0,1) for n in(-1,0,1))>=5 else '.' for x in range(32)] for y in range(24)]
        for y in range(18,23):
            for x in range(14,18): G[y][x]='.'
        s={(15,22)}; Q=collections.deque(s)
        while Q:
            x,y=Q.popleft()
            for m,n in((1,0),(-1,0),(0,1),(0,-1)):
                t=(x+m,y+n)
                if t not in s and G[t[1]][t[0]]=='.': s.add(t); Q.append(t)
            
        if not 230<len(s)<430: continue
        for y in range(24):
            for x in range(32):
                if (x,y) not in s: G[y][x]='#'
        L=BIO[CAVES[c]][7]
        for x,y in s:
            v=vn(x/4,y/4,c+300)
            if v>.55 and not(y>19 and 13<x<19): G[y][x]=L[vn(x/9,y/9,c+340)>.5]
        spots=[p for p in s if p[1]<17 and all(G[p[1]+n][p[0]+m]!='#' for m in(-1,0,1) for n in(-1,0,1))]
        q.shuffle(spots); pick=[]
        for p in spots:
            if all(abs(p[0]-o[0])+abs(p[1]-o[1])>9 for o in pick): pick.append(p)
            if len(pick)==2: break
        if len(pick)<2: continue
        for n,(x,y) in enumerate(pick): G[y][x]='@'; TRN.append((15+c//4,(c%2)*32+x,(c%4//2)*24+y,13+2*c+n))
        G[23][15]=G[23][16]='>'; return G
    raise SystemExit('cave')
CG=[cavern(c) for c in range(16)]; OUT[18,15]=(2,6,8,0)
for c in range(16):
    for x in (15,16): WARP[15+c//4,(c%2)*32+x,(c%4//2)*24+23]=OUT[15+c//4,c]
for a,x,y,r in TRN: SPOT[a,x,y]=160+r-13
CS=[]
for f_ in range(4): CS.append(''.join(CG[f_*4+(y//24)*2+x//32][y%24][x%32] for y in range(H) for x in range(W)))
RG=[[['#']*W for _ in range(H)] for _ in range(2)]
for k_ in range(20):
    a,X,Y,_=rdoor(k_); ox,oy=X-7,Y-10; G=RG[a-19]
    for y in range(3,11):
        for x in range(2,14): G[oy+y][ox+x]='.'
    for x,y in ((3,4),(12,4),(3,8),(12,8)): G[oy+y][ox+x]='X'
    for x in (7,8): G[oy+2][ox+x]='@'; SPOT[a,ox+x,oy+2]=100+k_; G[oy+11][ox+x]='>'; WARP[a,ox+x,oy+11]=OUT['r',k_]
RS=[''.join(c if c in '.@>' else '#' for r in G for c in r) for G in RG]
# ------------------------------------------------------------------ painting, one process per picture
def rock(X,Y,w,h,pal,seed,dark='241c3c'):
    for b_ in range(h):
        for a_ in range(w):
            if b_>8*vn(a_/11,1,seed)+(5 if a_<3 or a_>w-4 else 0): v=vn(a_/10,b_/7,seed+1)+.25*(vn(a_/3,b_/3,seed+2)-.5); im.set(X+a_,Y+b_,hx(dark if b_>h-3 or a_ in(0,w-1) else pal[2] if v>.64 else pal[1] if v>.36 else pal[0]))
def mouth(X,Y,c='ffd89a'):                             # 32 wide, 40 high dark arch
    for b_ in range(40):
        for a_ in range(-4,36):
            r=math.hypot((a_-15.5)/19,max(0,16-b_)/18) if b_<16 else abs(a_-15.5)/19
            if r<1: im.set(X+a_,Y+b_,hx('100c24' if r<.72 else '4a4060' if r<.84 else c if r<.9 else '241c3c'))
def shrine(x,y,k):
    X,Y=x*16,(y-2)*16; shadow(X+40,Y+46,42,5); frame(X+2,Y+12,X+78,Y+47,'b8a888','dcd0b0')
    for a_ in (6,20,50,64): frame(X+a_,Y+16,X+a_+10,Y+47,'d8c8a0','f4e8c8'); box(X+a_+4,Y+20,X+a_+5,Y+44,'a89870')
    for b_ in range(16): box(X-2+b_*2,Y+12-b_,X+82-b_*2,Y+13-b_,'241c3c'); box(X+b_*2,Y+12-b_,X+80-b_*2,Y+13-b_,'c8b890' if b_%4 else 'e8dcb8')
    frame(X+32,Y+18,X+48,Y+47,'100c24'); box(X+35,Y+4,X+45,Y+10,'241c3c'); box(X+36,Y+5,X+44,Y+9,('ffe04a','f4ead8','ff8a3c','c79bff','9cf05a')[k//4%5])
def monument(x,y,i):
    X,Y=x*16,(y-2)*16; shadow(X+24,Y+45,25,5); frame(X+4,Y+34,X+44,Y+47,'a8a0b0','d8d0dc'); c,l=RC[BIO[i][8]][1:]
    for b_ in range(-22,34):
        for a_ in range(48):
            u,v=a_-23.5,33-b_                        # v: height above the plinth
            f=[lambda:abs(u)<15 and v<26 and (l if v>21 else c if v%9>2 else 'ffe0a0'),lambda:(abs(u)<3 and v<24 and '7a5a44') or (math.hypot(u,v-32)<15 and (l if vn(u/3,v/3,5)>.5 else c)),lambda:abs(u)<16-(v//11)*4 and v<38 and (l if (v%11)>7 else c),
               lambda:(abs(u)<9-v*.07 and v<42 and ('f4ecdc' if v//7%2 else c)) or (42<=v<50 and abs(u)<6 and 'ffe08a'),lambda:(abs(u+v*.5-8)<2+(24-v)*.1 and v<26 and l) or (v<4 and abs(u)<17 and c),lambda:abs(u)<8-v*.1 and v<48 and (l if abs(u)<2 and v%8<5 else c),
               lambda:(abs(u)<4 and v<36 and 'e8e0d8') or (v<54 and math.hypot(u,v-36)<17 and (abs(abs(u)-abs(v-36))<3) and l),lambda:(abs(abs(u)-16)<2 and v<46 and '7a4a34') or (44<v<48 and abs(u)<18 and '7a4a34') or (math.hypot(u,v-26)<13 and (l if math.hypot(u,v-26)<4 else c)),
               lambda:(abs(u-3*math.sin(v*.3))<3 and v<30 and '3a7040') or (v>=24 and math.hypot(u,v-36)<15*(.7+.3*math.cos(6*math.atan2(v-36,u))) and ('ffe08a' if math.hypot(u,v-36)<4 else 'f06a9c')),lambda:v<50-abs(u)*3 and abs(u)<13 and ('f0faff' if u<-1 else '8cc4e8' if u>4 else 'c0e4f8')][i]()
            if f: im.set(X+a_,Y+b_,hx(f))
def outline_done(): pass
def bigtown(t):
    global im,ov,box,frame,text,g,gr
    i=t['i']; g,gr=t['g'],t['gr']; b=BIO[i]; coast=b[9]; im=Im(1024,768); ov=Im(1024,768); box,frame,text=paint(im); G=[hx(c) for c in b[:6]]; fl_=[hx(c) for c in (('ffd65a','ff9c7a'),('ffd0e4','ffffff'),('e8e4c0','c8d0b8'),('ffb0a0','fff4d0'),('e88a5a','fff0b0'),('b4a0ff','8ae8e0'),('ffffff','c0d8ff'),('ffcf70','ff9a70'),('f07aa8','ffe06a'),('ffffff','c8e0f8'))[i]]
    gat=lambda x,y:gr[min(H-1,max(0,y))][min(W-1,max(0,x))]
    for py in range(768):
        for px in range(1024):
            t_=gat(int((px+6*(n2(px//5,py//5,1)-.5))//16),int((py+6*(n2(px//5,py//5,2)-.5))//16)); k=G[1] if vn(px/26,py/26,3)>.6 else G[0]
            r=n2(px//2,py,9)
            if tuft(px,py): k=G[2]
            elif n2(px//2,py//2,19)>.993: k=fl_[(px//2+py//2)%2]
            if t_=='.' and any(gat((px+m)//16,(py+n)//16)=='S' for m,n in((6,0),(-6,0),(0,6),(0,-6))): k=tuple(int(q_+(255-q_)*.35) for q_ in G[1])
            if t_ in 'gpavsc': k=mid(t_)
            if t_=='S':
                e=any(gat((px+m)//16,(py+n)//16)!='S' for m,n in((3,0),(-3,0),(0,3),(0,-3)))
                if i in (2,6,9,5): u=py//12; q_=(px+(u%2)*10)%20; k=G[5] if e or py%12==0 or q_==0 else G[4] if n2((px+(u%2)*10)//20,u,5)>.5 else G[3]
                else: k=G[5] if e else G[4] if vn(px/18,py/14,4)>.55 else G[3]
            if t_=='w':
                w=math.sin(py*.5+3*vn(px/16,py/10,7)); e=any(gat((px+m)//16,(py+n)//16)!='w' for m,n in((3,0),(-3,0),(0,4),(0,-4)))
                k=hx('fff4dc' if e else sea(px,py,('5a78d8','6a88e4','a8b8ff','e8ecff')) if i==5 else sea(px,py,('88ccf4','98d8fa','d4f2ff','ffffff')) if i==9 else sea(px,py))
            im.set(px,py,k)
    for y in range(H):
        for x in range(W):
            if gr[y][x] in 'gpavsc' and gr[y][x]!='.': grassTile(im,x*16,y*16,gr[y][x],y*99+x)
    ROCK={2:('908a98','b4acb4','d8d0d0'),4:('b47c50','d8a068','f4c890'),7:('b06448','d8845c','f4ac80'),9:('6a84a4','98b4cc','e0f0fa'),6:('7a8aa0','a0b0c4','d4e0ea'),5:('34305c','4c4678','6c649c')}.get(i,('8c8488','b0a69c','d4c8b8'))
    for n_,x,yb,w,p in sorted(t['items'],key=lambda q_:q_[2]):
        if n_=='cave': rock(x*16,(yb-5)*16,w*16,96,ROCK,p+60); mouth(x*16+48,(yb+1)*16-40,('ffd89a','8ae8ff')[p>9])
        elif n_=='ruin': shrine(x,yb,p)
        elif n_=='mon': monument(x,yb,i)
        elif n_=='dojo': building(x,yb-4,8,'dojo',p)
        elif n_=='home': building(x,yb-3,6,'home',i+p*4)
        elif not n_.startswith('grass'): building(x,yb-3,6,n_,0)
    plant_gardens(t['beds'],i,(('ffffff','ff9c80','ffe070'),('ffffff','ffb0d0','ffe070'),('ffffff','c8b8ff','ffe070'))[i%3])
    for x,y in sorted(t['trees'],key=lambda q_:q_[1]):
        bush(x*16+16,y*16,TF[b[6]],x*7+y); continue
        X,Y=x*16+16,y*16; shadow(X+1,Y+28,14,5); box(X-4,Y+17,X+5,Y+31,'241c3c'); box(X-3,Y+17,X+4,Y+30,'6a4048'); box(X-3,Y+17,X,Y+30,'8a5a5c')
        def put(px,py,c,split=Y): im.set(px,py,c); (ov.set(px,py,c) if py<split+6 else None)
        blobshade(put,X,Y+5,15,TF[b[6]],x*7+y,18)
    for (x,y),v in [((x,y),v) for (a,x,y),v in SPOT.items() if a==5+i and v==33]: X,Y=x*16,y*16; box(X+6,Y+9,X+10,Y+15,'5a3a34'); frame(X+1,Y+1,X+15,Y+10,b[3]); box(X+4,Y+4,X+12,Y+5,'5a3a34'); box(X+4,Y+7,X+12,Y+8,'5a3a34')
    im.save('T_PocketTown%d'%i); ov.save('T_PocketTownOver%d'%i)
def caves(f_):
    global im,box,frame,text
    im=Im(1024,768); box,frame,text=paint(im)
    for q_ in range(4):
        c=f_*4+q_; G=CG[c]; ox,oy=(q_%2)*512,(q_//2)*384
        fl,wl=[(('5a4038','6a4c40'),('2c1e24','8a6450','b48a68')),(('5c4458','6c5068'),('2c1c30','946080','d090b0')),(('54525c','62606c'),('24222e','7c7888','a8a4b4')),(('3c5868','48687a'),('182838','4a8498','84c0cc')),(('6a4230','7c5038'),('301818','a8603a','e09050')),(('3a3866','464478'),('18163a','5c58a0','948ce0')),(('586a78','687c8a'),('283440','8aa4b4','c8dce8')),(('6a3c34','7a4a3e'),('301818','a8583c','d88858')),(('3c5038','486044'),('1a2820','5c7c4c','90b46c')),(('5c7c9c','6c90b0'),('28405c','90bcdc','e0f4ff'))][CAVES[c] if c<15 else 2]
        if c==15: fl,wl=('6a4a48','785650'),('2a1824','8a5a50','d0a070')
        gt=lambda x,y:G[min(23,max(0,y))][min(31,max(0,x))]
        for py in range(384):
            for px in range(512):
                jx=int((px+4*(vn(px/6,py/6,c+7)-.5))//16); jy=int((py+4*(vn(px/6,py/6,c+8)-.5))//16); t_=gt(jx,jy)
                if t_=='#':
                    if gt(jx,jy+1)!='#' and jy+1<24: v=vn(px/5,py/9,c); k=wl[2] if py%16<3 or v>.7 else wl[1]; k=wl[0] if py%16==15 else k
                    else: k=wl[0] if vn(px/12,py/12,c+2)<.6 else tuple if 0 else wl[0]
                    if k==wl[0] and any(gt((px+m)//16,(py+n)//16)!='#' for m,n in((4,0),(-4,0),(0,-4))): k=wl[1]
                else:
                    k=fl[vn(px/14,py/14,c+3)>.55]
                    if n2(px//2,py//2,c+4)>.982: k=wl[1]
                    if t_ in 'gpavsc': k=TG[t_][0] if n2(px,py,14)>.5 else k
                im.set(ox+px,oy+py,hx(k))
        for y in range(24):
            for x in range(32):
                if G[y][x] in 'gpavsc': grassTile(im,ox+x*16,oy+y*16,G[y][x],y*99+x+c)
                if G[y][x]=='#' and gt(x,y+1)!='#' and y<23 and n2(x,y,c+5)>.72:      # glowing crystals on the walls
                    for h_ in range(10): box(ox+x*16+5+h_//3,oy+y*16+13-h_,ox+x*16+11-h_//3,oy+y*16+14-h_,('ffffff' if h_>6 else ('7ae8ff','ffd65a','c89cff','9cf05a')[(x+c)%4]))
        X,Y=ox+15*16,oy+23*16; box(X,Y,X+32,Y+16,'f4e8c0'); box(X+4,Y+4,X+28,Y+16,'ffffff')
        if c==15:
            for y in (5,9,13):
                for x in (10,22): shadow(ox+x*16+8,oy+y*16+13,6,3); frame(ox+x*16+5,oy+y*16,ox+x*16+11,oy+y*16+14,'8a5a3c'); box(ox+x*16+4,oy+y*16-8,ox+x*16+12,oy+y*16,'ff8a3c'); box(ox+x*16+6,oy+y*16-6,ox+x*16+10,oy+y*16,'ffe88a')
            for py in range(80,190):
                for px in range(170,350):
                    r=math.hypot((px-264)/84,(py-130)/52)
                    if .93<r<1 or .5<r<.55: im.set(ox+px,oy+py,hx('ffd65a'))
    im.save('T_PocketCaves%d'%f_)
def ruins(f_):
    global im,box,frame,text
    im=Im(1024,768); box,frame,text=paint(im)
    for k_ in range(16 if f_==0 else 4):
        K=k_+16*f_; X,Y=(k_%4)*256,(k_//4)*192; a,b_,c=(('8a7850','7a6a46','c8b078'),('6a6a80','5e5e72','a8a8c4'),('8a5844','7a4c3a','c88a68'),('4a4a80','404072','8080c8'),('4c6c4c','426042','88b078'))[K//4]; gl=ECO[K//4]
        for y in range(192):
            for x in range(256):
                if y<48: q_=(x+(y//12%2)*16)%32; k=b_ if q_ and y%12 else '2c2438'; k=c if y in(1,2,45,46) else k
                else: u=((x//16)+(y//16))%2; k=a if u else b_; k='2c2438' if (x%16==0 or y%16==0) and n2(x//16,y//16,K)>.3 else k
                if x<30 or x>=226 or y>178 and not 110<=x<146: k='1a1433' if x<28 or x>227 or y>180 else '241c3c'
                im.set(X+x,Y+y,hx(k))
        frame(X+94,Y+2,X+162,Y+47,c,'fff4d0'); frame(X+100,Y+7,X+156,Y+46,'3a3048')
        for r in range(3):
            for q_ in range(4):
                if (r,q_)!=(2,3): frame(X+103+q_*13,Y+9+r*12,X+115+q_*13,Y+20+r*12,a,gl)
        for x,y in ((3,4),(12,4),(3,8),(12,8)):
            shadow(X+x*16+8,Y+y*16+14,9,3); frame(X+x*16+1,Y+y*16+6,X+x*16+15,Y+y*16+15,c); frame(X+x*16+3,Y+y*16-18,X+x*16+13,Y+y*16+8,a,c); box(X+x*16+5,Y+y*16-12,X+x*16+7,Y+y*16-9,gl); box(X+x*16+9,Y+y*16-12,X+x*16+11,Y+y*16-9,gl)
        for y in range(60,176):
            for x in range(60,196):
                r=math.hypot((x-128)/62,(y-116)/44)
                if .95<r<1 or .62<r<.66 or r<.66 and abs(math.sin(3*math.atan2(y-116,x-128)))<.05: im.set(X+x,Y+y,hx(gl if n2(x//2,y//2,K)>.25 else c))
        box(X+112,Y+176,X+144,Y+192,c); box(X+114,Y+178,X+142,Y+190,a)
    im.save('T_PocketRuins%d'%f_)
ECO=('ffe04a','f4ead8','ff8a3c','c79bff','9cf05a')
def unpng(n):
    import subprocess
    d=open(D+n+'.png','rb').read(24); w,h=struct.unpack('>II',d[16:24]); o=Im(w,h)
    o.p=bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',D+n+'.png','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout); assert len(o.p)==w*h*4; return o
WP=[('Springhollow',0,31,41,176,120,0),('Lanternport',1,32,24,182,146,0),('Lotus Heights',2,31,24,212,134,0),
 ('Drumhollow',5,0,0,138,112,0),('Blossom Ferry',6,0,0,160,88,0),('Cobblecrest',7,0,0,206,92,0),('Coral Quay',8,0,0,122,162,1),('Emberdune',9,0,0,252,122,0),('Moonmere',10,0,0,62,140,1),('Skyreach',11,0,0,312,66,2),('Gonggorge',12,0,0,330,120,2),('Thornwick',13,0,0,284,166,1),('Frostfang',14,0,0,84,48,2)]
WP=[(n,a,*(TOWNS[a-5]['start'] if a>=5 else (x,y)),mx_,my_,k_) for n,a,x,y,mx_,my_,k_ in WP]
def world():
    im=Im(384,216); LAND=[(176,120,46,34),(150,100,34,26),(210,110,38,30),(248,122,30,20),(122,163,15,10),(62,140,24,17),(320,92,34,42),(284,167,22,13),(84,48,34,20)]
    col_=lambda x,y:('e4eef8','c4d4e8') if math.hypot(x-84,(y-48)*1.4)<44 else ('58508c','6a62a0') if math.hypot(x-62,y-140)<34 else ('d8a458','e8bc74') if math.hypot(x-254,y-122)<27 else ('b8623c','cc7a50') if math.hypot(x-332,y-124)<29 else ('98a8b0','b8c8d0') if math.hypot(x-312,y-64)<30 else ('2f7a48','45965a') if math.hypot(x-284,y-166)<30 else ('8a9288','a4aca0') if math.hypot(x-207,y-90)<20 else ('e8c0cc','8cc878') if math.hypot(x-160,y-86)<17 else ('5fae52','7cc468')
    ht=lambda x,y:max(1.25-math.hypot((x-a)/b,(y-c)/d) for a,c,b,d in LAND)+.42*(vn(x/13,y/13,71)-.5)+.2*(vn(x/5,y/5,72)-.5)
    for y in range(216):
        for x in range(384):
            h=ht(x,y)
            if h>.25: c=col_(x,y); k=c[vn(x/6,y/6,73)>.5]; k='efd9a0' if h<.31 else k
            else: k='78c4e0' if h>.17 else '4a9cc8' if vn(x/24,y/14,74)>.5 else '4292be'; k='a8e0f0' if h<=.17 and math.sin(y*.8+4*vn(x/12,y/9,75))>.985 else k
            im.set(x,y,hx(k))
    for n in range(46):
        x,y=int(384*n2(n,1,76)),int(216*n2(n,2,76))
        if ht(x,y)>.55 and all(math.hypot(x-p[4],y-p[5])>12 for p in WP):
            for b in range(6):
                for a in range(-b,b+1): im.set(x+a,y-5+b,hx('f4f4fc' if b<2 else '8a8494' if a<0 else '5e586c'))
    im.save('T_PocketWorld')
def murals():
    B=unpng('T_PocketBattlers'); im=Im(480,384)
    for k_ in range(20):
        ox,oy=(k_%5)*96,(k_//5%4)*96; e=k_//4; c0,c1,c2=[('6a5420','8a7030','b89848'),('5a5868','747284','a09cb0'),('6a3a28','8a5038','c07c50'),('34306a','484488','7068b8'),('2c5234','3e6c42','6c9c58')][e]; i=224+k_; sx,sy=(i%5)*480,(i//5)*80
        for y in range(96):
            for x in range(96):
                an=math.atan2(y-48,x-48); r=math.hypot(x-48,y-48); k=c0 if int((an+math.pi)/(math.pi/8))%2 else c1
                if 40<r<43 or 45<r<46: k=c2
                if x<3 or y<3 or x>92 or y>92: k=c2
                if n2(x//2,y//2,k_)>.95: k=c2
                im.set(ox+x,oy+y,hx(k))
        for y in range(80):
            for x in range(80):
                j=((sy+y)*B.w+sx+x)*4
                if B.p[j+3]==255: im.set(ox+8+x,oy+10+y,tuple(B.p[j:j+3]))
    im.save('T_PocketMurals')
def arenas():
    A=unpng('T_PocketArenas'); im=Im(768,1080); im.p[:768*864*4]=A.p[:768*864*4]
    for n in (0,1):
        ox=n*384
        for y in range(216):
            for x in range(384):
                if n==0:
                    v=vn(x/18,y/10,81); e=70+14*(vn(x/16,1,82)-.5)*2
                    k='1c1830' if v<.35 else '2c2648' if v<.65 else '3a3260'
                    if y<34*vn(x/9,3,83)+6: k='120e22'
                    if y>e: k='5a4a5c' if vn(x/20,y/6,84)>.5 else '504254'
                    if abs(y-e)<2: k='786478'
                else:
                    q_=(x+(y//18%2)*20)%40; k='3a3048' if q_==0 or y%18==0 else '8a7450' if n2((x+(y//18%2)*20)//40,y//18,85)>.5 else '7c6846'
                    if y>=88: k='3a3048' if (x+y)%48==0 or y%22==0 else 'a08a60' if ((x+y)//48+y//22)%2 else '92805a'
                    if 20<y<70 and (x%96) in range(30,66): r=math.hypot((x%96)-48,y-45); k='ffe04a' if 13<r<15 or r<4 else '4a3c4c' if r<17 else k
                    if x%96<14 and y<92: k='241c3c' if x%96 in(0,13) else 'd0bc88' if x%96<6 else 'b09c6c'
                for cx,cy,rx,ry in((278,118,86,17),(100,154,92,19)):
                    r=math.hypot((x-cx)/rx,(y-cy)/ry)
                    if r<1: k=('8a7488' if r>.93 else '746074') if n==0 else ('ffe08a' if r>.94 else 'c8b080')
                im.set(ox+x,864+y,hx(k))
        if n==0:
            for q_ in range(16):
                x=int(8+368*n2(q_,1,86)); y=int(60+16*n2(q_,2,86)); h_=int(10+16*n2(q_,3,86)); c=('7ae8ff','c89cff','ffd65a')[q_%3]
                for b in range(h_):
                    w=max(1,int(4*(1-b/h_)))
                    for a in range(-w,w+1): im.set(ox+min(383,max(0,x+a)),864+y-b,hx('ffffff' if a==-w+1 else c))
    im.save('T_PocketArenas10')
def trophies():
    A=unpng('T_PocketTrophies'); im=Im(240,16)
    for y in range(16):
        for x in range(224): j=(y*224+x)*4; im.p[(y*240+x)*4:(y*240+x)*4+4]=A.p[j:j+4]
    box,_,_=paint(im); X=224
    for b in range(11):                                # a golden heart for the last one
        for a in range(14):
            u,v=(a-6.5)/6.5,(5-b)/6
            if (u*u+v*v-.55)**3-u*u*v**3<0.03 and abs(u)<1: im.set(X+1+a,1+b,hx('ffe88a' if a<6 and b<5 else 'f0a83a'))
    box(X+6,11,X+10,13,'d89a34'); box(X+3,13,X+13,15,'8a5a6c'); im.save('T_PocketTrophies15')
jobs=[lambda t=t:bigtown(t) for t in TOWNS]+[lambda f_=f_:caves(f_) for f_ in range(4)]+[lambda:ruins(0),lambda:ruins(1),world,murals,arenas,trophies]
ONLY=os.environ.get('ONLY')
if ONLY: jobs=[j for n,j in enumerate(jobs) if str(n) in ONLY.split(',')]
live=set(); fail=0; NP=max(2,(os.cpu_count() or 4)-2)
for j in jobs:
    while len(live)>=NP: p_,st_=os.wait(); live.discard(p_); fail|=st_
    p_=os.fork()
    if p_==0:
        try: j(); os._exit(0)
        except BaseException:
            import traceback; traceback.print_exc(); os._exit(1)
    live.add(p_)
while live: p_,st_=os.wait(); live.discard(p_); fail|=st_
assert not fail
extra=dict(towns=[t['sol'] for t in TOWNS],caves=[s.replace('X','#') for s in CS],ruins=RS,npcs=NPCS,trn=TRN,wp=WP,cname=CNAME,clv=CLV,tlv=TLV,town=TOWN)
print('towns',[(t['seen'],t['grass']) for t in TOWNS],'trainers',len(TRN))

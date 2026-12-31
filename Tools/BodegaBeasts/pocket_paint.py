"""Nine original story paintings for Bodega Beasts, 384x216 each, in a 3x3 sheet. The text box covers y 164 and below."""
import subprocess,math,random,zlib,struct
W,H=384,216
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
mix=lambda a,b,t:tuple(a[k]+(b[k]-a[k])*t for k in(0,1,2))
def raw(f,w): 
    d=subprocess.run(['ffmpeg','-loglevel','error','-i','pocket/'+f+'.png','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout; return d,w
FO,BA=raw('T_PocketFolk',480),raw('T_PocketBattlers',2400)
BAY=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
class Pic:
    def __init__(s,seed): s.p=[(0,0,0)]*(W*H); s.R=random.Random(seed)
    def put(s,x,y,c,a=1):
        x=int(x);y=int(y)
        if 0<=x<W and 0<=y<H: s.p[y*W+x]=c if a>=1 else mix(s.p[y*W+x],c,a)
    def sky(s,stops,y0=0,y1=H,n=14):          # dithered bands
        st=[(p,hx(c)) for p,c in stops]
        for y in range(y0,y1):
            for x in range(W):
                t=(y-y0)/(y1-y0)*n+(BAY[y%4][x%4]/16-.5)*.9; t=max(0,min(1,round(t)/n))
                for (a,c),(b,d) in zip(st,st[1:]):
                    if a<=t<=b: s.p[y*W+x]=mix(c,d,(t-a)/(b-a or 1)); break
    def rect(s,x0,y0,x1,y1,c,a=1):
        c=hx(c)
        for y in range(int(y0),int(y1)+1):
            for x in range(int(x0),int(x1)+1): s.put(x,y,c,a)
    def poly(s,v,c,a=1):
        c=hx(c) if isinstance(c,str) else c
        for y in range(max(0,int(min(q[1] for q in v))),min(H,int(max(q[1] for q in v))+1)):
            xs=[]
            for (x1,y1),(x2,y2) in zip(v,v[1:]+v[:1]):
                if (y1>y+.5)!=(y2>y+.5): xs.append(x1+(y+.5-y1)*(x2-x1)/(y2-y1))
            xs.sort()
            for a0,b0 in zip(xs[::2],xs[1::2]):
                for x in range(round(a0),round(b0)): s.put(x,y,c,a)
    def disc(s,cx,cy,rx,c,a=1,ry=None):
        ry=ry or rx; c=hx(c)
        for y in range(int(cy-ry),int(cy+ry)+1):
            for x in range(int(cx-rx),int(cx+rx)+1):
                if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: s.put(x,y,c,a)
    def ring(s,cx,cy,r0,r1,c,a=1,ry=1):
        c=hx(c)
        for y in range(int(cy-r1*ry),int(cy+r1*ry)+1):
            for x in range(int(cx-r1),int(cx+r1)+1):
                if r0<=math.hypot(x-cx,(y-cy)/ry)<=r1: s.put(x,y,c,a)
    def glow(s,cx,cy,r,c,a=.6,ry=1,n=6):
        c=hx(c)
        for y in range(int(cy-r*ry),int(cy+r*ry)+1):
            for x in range(int(cx-r),int(cx+r)+1):
                d=1-math.hypot(x-cx,(y-cy)/ry)/r
                if d>0 and 0<=x<W and 0<=y<H:
                    q=min(n,int(d*n+BAY[y%4][x%4]/16))/n
                    if q>0: s.put(x,y,c,a*q)
    def spr(s,sheet,cx,cy,sz,x,y,k=1,flip=False,f=None,a=1):
        d,w=sheet
        for j in range(int(sz*k)):
            for i in range(int(sz*k)):
                u=int(i/k); u=sz-1-u if flip else u; o=((cy*sz+int(j/k))*w+cx*sz+u)*4
                if d[o+3]>127:
                    c=tuple(d[o:o+3]); s.put(x+i,y+j,f(c) if f else c,a)
    def folk(s,i,x,y,k=1,**q): s.spr(FO,i%6,i//6,80,x,y,k,**q)
    def beast(s,i,x,y,k=1,back=0,**q): s.spr(BA,i%5*6+3*back,i//5,80,x,y,k,**q)
    def ridge(s,y,amp,c,step=9,rough=.5,top=None):
        pts=[];v=0
        for x in range(-step,W+2*step,step): v=v*.7+s.R.uniform(-1,1)*amp; pts.append((x,y+v))
        s.poly(pts+[(W+20,H),(-20,H)],c)
        if top:
            for (a,b),(c2,d) in zip(pts,pts[1:]):
                for x in range(int(a),int(c2)): yy=b+(d-b)*(x-a)/(c2-a); s.put(x,yy,hx(top)); s.put(x,yy+1,hx(top),.5)
    def stars(s,n,y1):
        for _ in range(n): x,y=s.R.randrange(W),s.R.randrange(y1); s.put(x,y,(255,250,230),s.R.choice((.4,.7,1)))
    def note(s,x,y,c):
        s.disc(x,y,2,c); s.rect(x+2,y-8,x+2,y,c); s.rect(x+3,y-8,x+5,y-7,c)
    def vign(s,a=.45):
        for y in range(H):
            for x in range(W):
                d=max(0,math.hypot((x-W/2)/(W/2),(y-90)/130)-.75)
                if d>0: s.put(x,y,(10,6,24),min(a,int(d*8+BAY[y%4][x%4]/16)/8*a*2))
def warm(t,c): return lambda q:mix(q,mix((0,0,0),hx(c),(q[0]*.3+q[1]*.55+q[2]*.15)/200),t)
P=[]
def pic(f): p=Pic(len(P)+7); f(p); P.append(p)
@pic
def jacket(p): # 0: dawn, the jacket on the door
    p.sky([(0,'4a3450'),(.6,'6a4454'),(1,'5a3848')],0,150)
    for x in range(0,W,24): p.rect(x,0,x,149,'3e2a46',.5)
    p.rect(0,146,W,150,'2e1e34'); p.sky([(0,'7a4c3c'),(1,'4a2c34')],151,H)
    for y in(162,178,196): p.rect(0,y,W,y,'3c2430',.7)
    p.rect(24,22,118,104,'2e1e34'); p.sky; q=Pic(1); q.sky([(0,'5a5a9c'),(.45,'e88a8c'),(.8,'ffd48a'),(1,'fff0b8')],26,100)
    for y in range(27,100):
        for x in range(28,115): p.p[y*W+x]=q.p[y*W+x]
    p.glow(84,86,30,'fff8d0',.8)
    for x,h in((28,9),(44,15),(62,8),(80,12),(98,17)): p.poly([(x,100),(x+9,100-h),(x+19,100)],'4a5a6c')
    p.rect(70,24,72,102,'2e1e34'); p.rect(26,60,116,62,'2e1e34'); p.rect(20,103,122,108,'8a5a48'); p.rect(20,103,122,103,'d89a6c')
    p.poly([(120,30),(250,110),(330,216),(170,216),(116,100)],'ffcf8a',.14)
    p.rect(208,8,314,150,'2a1a2c'); p.rect(213,13,309,150,'8c5438'); p.rect(213,13,214,150,'c8845a')
    for y0,y1 in((20,62),(72,140)):
        for x0 in(221,266): p.rect(x0,y0,x0+36,y1,'74422e'); p.rect(x0,y0,x0+36,y0,'5a3024'); p.rect(x0,y1,x0+36,y1,'b0704a')
    p.disc(302,84,3,'f0c860'); p.rect(256,24,266,27,'d8b060'); p.disc(261,30,2,'d8b060')
    J,JD,JL='5a3c9c','3c2670','8c6cd0'     # the jacket
    p.poly([(248,34),(274,34),(292,46),(304,92),(292,97),(283,68),(284,116),(238,116),(239,68),(230,97),(218,92),(230,46)],'1c1028')
    p.poly([(249,36),(273,36),(290,48),(301,91),(293,94),(281,60),(282,114),(240,114),(241,60),(229,94),(221,91),(232,48)],J)
    p.poly([(249,36),(258,36),(246,114),(240,114),(241,60)],JL,.45); p.poly([(273,36),(281,60),(282,114),(272,114)],JD,.7)
    p.poly([(251,35),(271,35),(261,52)],'ff5ab4'); p.poly([(255,35),(267,35),(261,44)],'2a1a2c'); p.rect(260,52,261,114,'f0c860'); p.rect(240,109,282,114,'5ae08a'); p.rect(221,88,229,92,'5ae08a'); p.rect(293,88,301,92,'5ae08a')
    for r in range(5):
        for x in(251,270): p.disc(x,62+r*9,3,'1c1028'); p.disc(x,62+r*9,2,'70688c'); p.put(x-1,61+r*9,(230,230,255))
    p.rect(275,96,281,103,'fff0d0'); p.glow(261,80,64,'ffdca0',.2)
    p.beast(0,128,88,1); p.vign()
@pic
def sleepers(p): # 1: the tiled hall under the ruins
    p.sky([(0,'101838'),(.6,'1c3458'),(1,'0c1830')])
    for y in range(4,160,16):
        for x in range(-8+(y//16%2)*8,W,24):
            c=p.R.choice(('24446c','2a4c74','203c60','2e5880')); p.rect(x,y,x+22,y+14,c); p.rect(x,y,x+22,y,'4a7ca0'); p.rect(x,y+14,x+22,y+14,'142844')
    for i,x,y,k in((227,132,6,1.6),(224,14,46,1.3),(243,268,38,1.3)):
        p.glow(x+40*k,y+42*k,62*k,'4ae0e0',.4); p.beast(i,x,y,k,f=lambda q:mix((20,60,90),(130,255,240),(q[0]*.3+q[1]*.5+q[2]*.2)/255),a=.9)
    for cx,cy in((186,46),(207,46)): pass
    for x in(44,338,112,270): 
        p.rect(x-2,140,x+2,160,'8c98b0'); p.glow(x,134,30,'ffb84a',.6); p.poly([(x-3,140),(x,128),(x+3,140)],'fff0a0')
    p.sky([(0,'1c3450'),(1,'0a1426')],158,H)
    for x in range(-200,W+200,40): p.poly([(192+(x-192)*.5,158),(193+(x-192)*.5,158),(x+2,216),(x,216)],'0a1426')
    for i in range(26): x,y=p.R.randrange(W),p.R.randrange(150); p.disc(x,y,1,'a0fff0',.8)
    p.vign(.6)
@pic
def photo(p): # 2: the Corner Five
    p.sky([(0,'3a2418'),(1,'20120e')])
    p.poly([(38,14),(352,4),(358,168),(44,178)],'120a08',.6); p.rect(34,4,350,166,'f4e6c8'); p.rect(34,4,350,4,'fffaf0')
    q=Pic(3); q.sky([(0,'f0c890'),(1,'e8a878')],0,112)
    for i,x in enumerate(range(0,W,56)): 
        q.rect(x,22,x+54,118,('b86a50','c89070','a85c4c','d0a080')[i%4]); q.rect(x,18,x+54,24,'f0dcb8')
        for wx in(8,32): 
            for wy in(34,68): q.rect(x+wx,wy,x+wx+13,wy+20,'fff0c8'); q.rect(x+wx+2,wy+2,x+wx+11,wy+18,'705868')
        q.rect(x+20,96,x+34,118,'f8f0e0')
    q.sky([(0,'c8b0a0'),(1,'988078')],118,H); q.rect(0,118,W,121,'f0e4d0')
    q.beast(209,30,96,.8); q.beast(45,300,92,.8); q.folk(4,58,66,1); q.folk(17,112,62,1); q.folk(25,162,60,1)
    q.folk(25,157,60,1,a=.3); q.folk(20,214,66,1) if 0 else q.folk(18,212,64,1); q.folk(47,256,66,1); q.beast(0,184,100,.7)
    q.rect(279,117,283,120,'f0c0a0')
    for x,y in((250,58),(262,46),(240,42)): q.note(x,y,'fff8e0')
    for y in range(10,144):
        for x in range(40,345):
            c=q.p[(y+8)*W+x]; g=c[0]*.32+c[1]*.55+c[2]*.13; p.p[y*W+x]=mix(c,(min(255,g*1.12+18),g*.94+8,g*.68),.62)
    for a in range(0,30,1): p.put(344-a,10+30-a,(255,250,230),.7)
    p.rect(150,0,232,9,'f0e0a0',.75); p.vign(.3)
@pic
def verses(p): # 3: ten holograms in the snow
    p.sky([(0,'0c1238'),(.5,'28306c'),(.8,'5a5a9c'),(1,'8c88c0')],0,120); p.stars(90,80)
    for k in range(3):
        for x in range(W):
            y=22+k*13+9*math.sin(x*.02+k*1.3)
            for j in range(16): p.put(x,y+j,hx(('5af0b0','5ac8f0','c07af0')[k]),.22*(1-j/16))
    p.ridge(94,9,'46508c',top='c8d4f4'); p.ridge(112,5,'8c9cd0',top='f0f8ff'); p.sky([(0,'c8d8f8'),(1,'7c90c8')],124,H)
    p.glow(192,140,150,'7af0ff',.45,.34); holo=lambda q:mix((40,120,190),(210,255,255),(q[0]*.3+q[1]*.55+q[2]*.15)/235)
    ids=(12,13,14,18,19,20,21,22,23,24); o=[]
    for n,i in enumerate(ids): t=math.pi*(1.08-1.16*n/9)*1 ; o.append((74-22*math.sin(t) if 0 else 60+18*abs(n-4.5)/4.5*1.2,192-math.cos(math.pi*(n+.5)/10)*168,i))
    for y,x,i in sorted(o): p.glow(x,y+76,24,'9cf8ff',.6,.4); p.folk(i,x-40,y,1,f=holo,a=.8); [p.rect(x-22,y+yy,x+22,y+yy,'0c1238',.16) for yy in range(8,78,3)]
    for _ in range(90): p.put(p.R.randrange(W),p.R.randrange(H),(255,255,255),.9)
    for x,y in((130,40),(250,34),(192,24),(90,52),(300,50)): p.note(x,y,'fff0a0')
@pic
def hush(p): # 4: the machine behind the vault door
    p.sky([(0,'141420'),(1,'262634')])
    for x in range(0,W,32): p.rect(x,0,x,160,'0c0c16'); p.rect(x+1,0,x+1,160,'34344a')
    p.disc(192,72,76,'0a0a12'); p.disc(192,72,73,'4c4c60'); p.disc(192,72,64,'20202c'); p.glow(192,72,62,'5af0a0',.4)
    for k in range(16): 
        a=k*math.pi/8; p.disc(192+68*math.cos(a),72+68*math.sin(a),2,'d8b050')
    for r,c in((52,'70708c'),(40,'3a3a50'),(28,'8c8ca8')):
        p.ring(192,72,r-5,r,c)
        for k in range(14): a=k*math.pi/7+r; p.poly([(192+(r+4)*math.cos(a+q),72+(r+4)*math.sin(a+q)) for q in(-.05,.05)]+[(192+(r-3)*math.cos(a+q),72+(r-3)*math.sin(a+q)) for q in(.1,-.1)],c)
    p.disc(192,72,16,'0a0a12'); p.glow(192,72,18,'a0ffc8',.9); p.disc(192,72,5,'f0fff4')
    for x0,y0 in((12,14),(12,66),(312,14),(312,66)):
        p.rect(x0-2,y0-2,x0+60,y0+40,'0a0a12'); p.rect(x0,y0,x0+58,y0+38,'0c2820')
        for x in range(58): p.put(x0+x,y0+20+(p.R.choice((-2,1,2)) if 24<x<30 else 0),hx('5af0a0'))
        for y in range(0,38,3): p.rect(x0,y0+y,x0+58,y0+y,'000000',.25)
    p.sky([(0,'3a3a4e'),(1,'14141e')],142,H)
    for x in(66,92,274,300):
        p.rect(x,122,x+22,146,'c89a3a'); p.rect(x,122,x+22,124,'ffe08a'); p.rect(x+8,130,x+13,136,'5a4018')
    p.folk(47,216,76,1); p.vign(.6)
@pic
def breaks(p): # 5: all the sound comes back
    p.sky([(0,'2a1450'),(1,'5a2470')])
    for k in range(36):
        a=k*math.pi/18+.05; p.poly([(192,80),(192+320*math.cos(a),80+320*math.sin(a)),(192+320*math.cos(a+.085),80+320*math.sin(a+.085))],('ff5ab4','ffc04a','5af08a','5ad8f0')[k%4],.55)
    p.glow(192,80,120,'fff0c0',.95)
    for r in(60,92,126): p.ring(192,80,r-2,r,'ffffff',.6)
    for k in range(22):
        a=p.R.uniform(0,6.28); r=p.R.uniform(50,150); x,y=192+r*1.2*math.cos(a),80+r*.6*math.sin(a); s=p.R.uniform(4,10); b=p.R.uniform(0,3)
        p.poly([(x+s*math.cos(b+q),y+s*math.sin(b+q)) for q in(0,1.7,2.8,4.4)],p.R.choice(('4c4c60','70708c','2c2c3c')))
    for k in range(26): p.note(p.R.randrange(8,W-10),p.R.randrange(12,158),p.R.choice(('ffffff','ff8ad0','a0ffc0','ffe07a','8ae8ff')))
    p.beast(0,136,36,1.4); p.ring(192,128,44,46,'ffffff',.8,.25)
@pic
def reunion(p): # 6: Homecoming Cave
    p.sky([(0,'1c1018'),(1,'3c2020')]); p.glow(192,96,190,'ff9a3c',.55,.75)
    for k in range(9): x=k*48+p.R.randrange(-8,8); h=p.R.randrange(12,34); p.poly([(x-12,0),(x+14,0),(x+2,h)],'140a12')
    for n in range(60): 
        x=18+(n%20)*5+(n//5%4)*4; y=40+(n//20)*16; p.rect(x,y,x,y+9,'8c5a44')
        if n%5==4: 
            for q in range(10): p.put(x-q*2,y+9-q,hx('8c5a44'))
    p.sky([(0,'6a4030'),(1,'2c1820')],140,H)
    for x,y in((26,146),(48,152),(318,146),(340,152),(362,146),(286,140)):
        p.glow(x,y-12,26,'ffd070',.7); p.rect(x-2,y-8,x+2,y+4,'fff0d8'); p.poly([(x-2,y-9),(x,y-17),(x+2,y-9)],'fff4a0')
    p.rect(296,92,350,95,'8c5a3c'); p.rect(300,95,302,126,'5a3424'); p.rect(344,95,346,126,'5a3424'); p.rect(306,82,318,91,'c8ccd8'); p.rect(308,80,316,81,'d89a50'); p.disc(334,86,5,'e8b04a'); p.rect(326,60,328,91,'d8483c')
    p.disc(192,150,86,'140a12',.4,9); p.folk(25,196,72,1); p.vign(.5)
    for x,y in((150,52),(192,38),(236,54)): p.note(x,y,'ffe08a')
@pic
def summit(p): # 7: the whole valley below
    p.sky([(0,'4a70c8'),(.4,'8cb0e8'),(.75,'ffd0a8'),(1,'fff0c0')],0,110); p.glow(96,84,70,'fff8d8',.9)
    for x,y,w in((60,28,26),(230,20,34),(320,46,24),(150,48,18)): 
        for q in(-.6,0,.6): p.disc(x+w*q,y-(q==0)*3,w*.5,'ffffff',.7,w*.2)
    p.ridge(92,8,'8ca8d8',top='f8fcff'); p.ridge(104,6,'6c9cb0'); p.ridge(116,4,'5cb07c'); p.ridge(128,3,'7ccc84')
    p.poly([(120,128),(150,128),(210,164),(130,216),(60,216),(140,160)],'6cc4f0'); p.poly([(130,130),(138,130),(178,162),(150,168)],'d0f4ff',.6)
    for k in range(34):
        x,y=p.R.randrange(4,250),p.R.randrange(126,158); 
        if k%2: p.poly([(x-4,y),(x,y-10),(x+4,y)],'2c7c5c')
        else: p.rect(x,y-4,x+7,y,'f4e8d0'); p.poly([(x-1,y-4),(x+3,y-8),(x+8,y-4)],p.R.choice(('d85a4a','4a78c8','e8a83c')))
    p.poly([(196,216),(214,150),(250,138),(320,132),(384,128),(384,216)],'7c6c70'); p.poly([(214,150),(250,138),(320,132),(384,128),(384,134),(320,138),(250,144),(218,155)],'98d880')
    p.beast(4,272,18,1.5); 
    for k in range(10): p.disc(p.R.randrange(W),p.R.randrange(20,130),1,'fff8c0')
@pic
def choir(p): # 8: all twenty sing
    p.sky([(0,'0a0c34'),(.5,'3a2470'),(.8,'a04890'),(1,'ff9a7a')],0,150); p.stars(140,100); p.disc(192,34,20,'fff4c8'); p.disc(192,34,17,'fffce8'); p.glow(192,34,70,'fff0b0',.4)
    p.ridge(112,12,'3c3070',top='c8a0e8'); 
    n=0
    for row,(cnt,y,k,t) in enumerate(((7,52,.75,.5),(7,78,.9,.25),(6,104,1.1,0))):
        for c in range(cnt):
            x=W*(c+.5)/cnt-40*k+(row%2)*0; p.glow(x+40*k,y+44*k,30*k,('5af0e0','ffd06a','ff8ad0')[n%3],.4); p.beast(224+n,x,y+3*((c+row)%2),k,f=lambda q,t=t:mix(q,(110,70,170),t)); n+=1
    for k in range(20): p.note(p.R.randrange(10,W-10),p.R.randrange(10,70),p.R.choice(('ffffff','ffe07a','a0fff0','ffa0dc')))
b=b''
for r in range(3):
    for y in range(H):
        b+=b'\0'+b''.join(bytes(max(0,min(255,int(v))) for v in P[r*3+c].p[y*W+x]) for c in range(3) for x in range(W))
ck=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
open('pocket/T_PocketPaint.png','wb').write(b'\x89PNG\r\n\x1a\n'+ck(b'IHDR',struct.pack('>IIBBBBB',W*3,H*3,8,2,0,0,0))+ck(b'IDAT',zlib.compress(b,9))+ck(b'IEND',b''))

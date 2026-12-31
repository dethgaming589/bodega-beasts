"""Bodega Beasts: painted layers and sounds for the flying and sailing scenes (all original)."""
import math,random,sys,wave,array
def hx(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
W=512; TAU=2*math.pi
def art():
    src=open('pocket_world.py').read(); ns={}; i=src.index('SEASON='); exec(src[:i],ns); I=ns['Im'](W,1280); R=random.Random(11)
    def put(x,y,c,a=255): I.set(x%W,y,hx(c) if isinstance(c,str) else c,a)
    def rc(x,y,w,h,c):
        for b in range(y,y+h):
            for a in range(x,x+w): put(a,b,c)
    # clouds: puffs with lit tops, soft violet undersides and a flat base
    def clouds(y0,h,n,rm,cols):
        base=y0+h-4; hit={}
        for _ in range(n):
            cx=R.randrange(W); wd=R.randint(rm*2,rm*4); b=base-R.randint(0,h//3)
            for q in range(R.randint(5,8)):
                u=q/6-.5; r=rm*(1-abs(u)*1.1)*R.uniform(.7,1.1); px=cx+u*wd; py=b-r*.65
                for y in range(int(py-r),int(b)+1):
                    for x in range(int(px-r),int(px+r)+1):
                        if y>=y0 and (x-px)**2+((y-py)*1.12)**2<r*r:
                            l=(-(x-px)*.5-(y-py))/r+.10*(((x*3+y*5)%4)/3-.5); k=(x%W,y); v=0 if l>.62 else 1 if l>.0 else 2 if y<b-3 else 3
                            if k not in hit or v<hit[k]: hit[k]=v
        for (x,y),v in hit.items(): put(x,y,cols[v])
    clouds(0,64,9,13,['f4faff','dcecfa','c0d8f0','aac6e6']); clouds(64,96,7,27,['ffffff','eef4ff','d0dcf4','b0bce4'])
    # land seen from the air: rolling hills, fields, a river and tiny towns
    hf=lambda x,p:sum(a*math.sin(TAU*x*k/W+p*k) for a,k in ((5,1),(4,3),(2,7)))
    for x in range(W):
        t1=int(174+hf(x,1.3)); t2=int(188+hf(x,4.1)*.8); t3=int(204+hf(x,2.2)*.6)
        for y in range(160,224):
            if y<t1: continue
            if y<t2: c='88c8c0' if y<t1+2 else '6cb4b0' if (x//2+y)%7 else '60a8a8'
            elif y<t3:
                f=((x+y)//22+(y//9)*3)%5; c=['8cd08c','a4dc8c','74c088','ecdc8c','90d49c'][f]; c='c8f0a8' if y==t2 else c
                if (x+y)%22==0 or y%9==0: c='5ca878'
            else: c='7cd890' if y==t3 else '4cb078' if (x*7+y*3)%11 else '3c9c6c'
            rv=W*.3+26*math.sin(y*.16); wd=2+(y-176)*.16
            if y>=t2 and abs(x-rv)<wd: c='5cc0e8' if abs(x-rv)<wd-1 else 'c8f0f8'
            put(x,y,c)
    for cx in (60,250,330,440):
        for q in range(7):
            x=cx+q*6+R.randint(0,2); y=193+R.randint(0,7); rf=R.choice(['e0604c','5878c8','f0a048','b05890']); rc(x,y,4,3,'fff0dc'); rc(x-1,y-2,6,2,rf); put(x+1,y+2,'6a4a3c')
    for _ in range(90):
        x,y=R.randrange(W),R.randint(200,222); rc(x,y-2,3,3,'2c8058'); put(x,y-2,'70cc84'); put(x+1,y+1,'245c48')
    # sea bands: curling crests over deepening blues
    for y0,h,amp,per,cs in ((224,32,2,8,('b4ecf4','5cbce0','48a8d4','3c98c8')),(256,32,3,5,('d4f6fa','48acd8','3898cc','2c84bc')),(288,48,5,3,('f0feff','3898cc','2880b8','206ca4'))):
        for x in range(W):
            c0=y0+amp+1+amp*(math.sin(TAU*x*per/W)*.7+.3*math.sin(TAU*x*per*3/W+1))
            for y in range(int(c0),y0+h):
                d=y-c0; c=cs[0] if d<1.4+amp*.2 else cs[1] if d<h*.3 else cs[2] if d<h*.65 else cs[3]
                if d>4 and math.sin(TAU*(x*per*2/W)+y*1.9)+math.sin(TAU*x*per*5/W-y*.7)>1.72: c=cs[0] if d<h*.5 else cs[1]
                put(x,y,c)
    # harbour town: rowhouses, awnings, a crane and trees on a stone quay
    x=0
    cols=[('c86450','a84c40'),('e8b878','c89458'),('7898c8','5c7cb0'),('d87898','b45c80'),('90b888','709c70'),('b088c8','9068ac'),('e0d0b0','c0ac8c')]
    k=0
    while x<W-8:
        w=min(R.choice([26,30,34]),W-x); ht=R.randint(40,64); top=422-ht; a,b=cols[k%7]; k+=1
        rc(x,top,w,ht,a); rc(x+w-3,top,3,ht,b); rc(x,top,w,2,'fff0dc'); rc(x-1,top-3,w+2,3,'4a3448')
        for yy in range(top+6,400,14):
            for xx in range(x+4,x+w-8,10): rc(xx-1,yy-1,8,10,'3c2c40'); rc(xx,yy,6,8,'a8e0f0'); rc(xx,yy+3,6,1,'fff0dc'); rc(xx,yy,2,2,'f0ffff')
        if k%3==0:
            for q in range(w): rc(x+q,402,1,5,'fff4e4' if q//4%2 else 'ff5ca8' if k%2 else '40c080')
            rc(x+3,408,w-8,13,'3c2c40'); rc(x+4,409,w-10,11,'ffe8a0')
        else: rc(x+w//2-4,407,8,14,'3c2c40'); rc(x+w//2-3,408,6,13,['5c3c34','38685c','8c3c58'][k%3]); rc(x+w//2-6,420,12,2,'e8e0d4')
        x+=w
    for y in range(421,432):
        for q in range(W): put(q,y,'f0e4cc' if y==421 else '5c5468' if y%5==0 or (q+(y//5)*9)%18==0 else '9c90a0')
    for cx in range(20,W,82):
        for y in range(394,421):
            for q in range(-9,10):
                r=(q/9)**2+((y-403)/10)**2
                if r<1: put(cx+q,y,'8ce890' if q+y<396 else '4cb870' if q+y<405 else '2c8c60')
        rc(cx-1,411,3,10,'6a4838')
    # props: pier, lighthouse, sun, moon, gulls
    for q in range(0,150): rc(q,440,1,3,'e0a868' if q%12 else '8a5a38'); rc(q,443,1,4,'a8703c')
    for q in range(6,150,28): rc(q,436,5,38,'6a4430'); rc(q+1,436,2,38,'9c6844'); rc(q-1,434,7,3,'f4e8d0')
    for y in range(432,496):
        w=6+(y-432)*.10; 
        if y<446: w=5
        for q in range(-9,10):
            if abs(q)<=w: put(180+q,y,('3c3048' if y<436 else 'fff0a0' if y<444 else '3c3048') if y<446 else ('f05858' if (y-446)//10%2==0 else 'fff4e4') if q<w-3 else ('b83c50' if (y-446)//10%2==0 else 'd8ccd0'))
    for y in range(-24,25):
        for q in range(-24,25):
            d=math.hypot(q,y)
            if d<22: put(230+q,464+y,'fff8c8' if d<17 else 'ffe48c')
            if d<18 and math.hypot(q-9,y+5)>16: put(286+q,464+y,'f4f4ff' if d<16.4 else 'c4c8f0')
    for f in range(2):
        for q in range(-9,10):
            y=(abs(q)*.55 if f==0 else -abs(q)*.5)+(1.5 if abs(q)<2 else 0); 
            for t in range(2): put(330+f*24+q,460+int(y)+t,'ffffff' if t==0 else '8c98b8')
            if abs(q)>7: put(330+f*24+q,460+int(y),'3c3c50')
        put(331+f*24,463,'ffb040')
    # islands on the horizon
    for cx,w,h in ((60,46,18),(190,30,12),(330,60,24),(450,34,14)):
        for x in range(-w,w+1):
            u=1-(x/w)**2; t=540-h*u*(.8+.25*math.sin(x*.4+cx)); 
            for y in range(int(t),540): put(cx+x,y,'f8e8b8' if y>536 else '88d8a0' if y<t+2 else '58b08c' if (x+y)%5 else '489c80')
        for q in range(-2,3):
            x=cx+q*w//4; rc(x,528-h//2,1,10,'7c5840')
            for z in range(-4,5): put(x+z,528-h//2+abs(z)//2,'3c9870')
    # sky ramps: day, dusk, night
    for n,st in enumerate((['3c8ce0','5cacf0','8cccf8','bce8fc','e8f8fc'],['4c4490','a05ca0','ec7c8c','fcac74','ffe0a0'],['0c1030','141c48','202c64','34447c','50609c'])):
        for y in range(216):
            u=min(.9999,(y//6*6)/170)*4; i=int(u); a,b=hx(st[i]),hx(st[min(4,i+1)]); c=tuple(int(p+(q-p)*(u-i)) for p,q in zip(a,b)); 
            for x in range(16): put(n*16+x,560+y,c)
    # the countryside and the quayside trees change with the seasons: rows 800+ hold spring, autumn, winter
    sw=[dict(zip(('88c8c0 6cb4b0 60a8a8 8cd08c a4dc8c 74c088 ecdc8c 90d49c c8f0a8 5ca878 7cd890 4cb078 3c9c6c 2c8058 70cc84 245c48 8ce890 4cb870 2c8c60').split(),q.split())) for q in (
      '98d0c0 80c4b0 74b8a4 a8e094 c0ec9c f0b8d0 f8e8a0 a4e4a0 e0f8b8 78bc80 a0e898 70c880 5cb474 d86ca4 ffc0dc 98487c ffd8ec f49cc4 c4689c',
      'c0a898 b09484 a48878 e0b868 ecc878 d89c58 f4dc90 d8c070 f8e8a8 a87c50 ecb85c d08c48 b87440 b4482c f49444 803828 ffc860 e88440 b05034',
      'd4e4f0 bcd0e4 b0c4dc e8f2fa f8fcff d8e6f4 e4ecf4 eef6fc ffffff b4c8dc ffffff dce8f4 c8d8ea 6c94a4 f8fcff 48687c ffffff dcecf8 8cb0c4')]
    for n,m in enumerate(sw):
        m={hx(k):hx(v) for k,v in m.items()}
        for src_,dst,h in ((160,800+n*160,64),(336,864+n*160,96)):
            for y in range(h):
                for x in range(W):
                    i=((src_+y)*W+x)*4; p=I.p[i:i+4]
                    if p[3]: 
                        c=m.get(tuple(p[:3]),tuple(p[:3]))
                        if n==2 and tuple(p[:3])==hx('4a3448') and h==96: c=hx('f4faff')
                        I.set(x,dst+y,c)
    I.save('T_PocketTrip')
def snd(kind):
    SR=32000; N=int(SR*9.6); R=random.Random(kind=='Boat'); L=array.array('h'); lp=lp2=0; ph=0
    for i in range(N):
        t=i/SR; n=R.uniform(-1,1); env=min(1,t/.5)*min(1,max(0,(9.6-t)/1.2)); lp+=(n-lp)*.05; lp2+=(n-lp2)*.012
        if kind=='Plane':
            f=70+34*min(1,t/2.4)-26*max(0,min(1,(t-6.6)/2)); ph+=f/SR; e=sum(math.sin(TAU*ph*k)/k for k in (1,2,3,5)); e=math.tanh(e*1.3)*(.72+.28*math.sin(TAU*ph*.5)); v=.20*e+.55*lp
            l=r=v*env
        elif kind=='Car':
            g=t%2.1 if t<6.3 else 0; f=(46+24*g/2.1) if t<6.3 else 62-15*min(1,(t-6.3)/2.4); ph+=f/SR; e=math.tanh(1.6*(math.sin(TAU*ph)+.55*math.sin(TAU*ph*2+.6)+.3*math.sin(TAU*ph*3)))*(.85+.15*math.sin(TAU*ph*.5))
            tick=sum(math.exp(-60*((t*6.4+o)%1)/6.4)*.05 for o in (0,.16))*n; v=.17*e+.60*lp+tick; l=r=v*env
        else:
            f=34+12*min(1,t/2)-14*max(0,min(1,(t-6.6)/2)); ph+=f/SR; e=math.exp(-7*(ph%1))*math.sin(TAU*ph*3); sw=.5+.5*math.sin(TAU*t/3.1); v=.26*e+1.5*lp2*(.4+.8*sw)+.22*lp*sw
            g=0
            for a in (1.2,1.65,4.9,5.3,5.65):
                d=t-a
                if 0<d<.32: g+=math.sin(TAU*(1500*d-900*d*d+18*math.sin(TAU*22*d)/22))*math.sin(math.pi*d/.32)*.10
            l=(v+g)*env; r=(v+g*.5)*env
        L.append(int(max(-1,min(1,l))*26000)); L.append(int(max(-1,min(1,r))*26000))
    w=wave.open('pocket/FX_%s.wav'%kind,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(L.tobytes()); w.close()
if sys.argv[1]=='art': art()
else: snd(sys.argv[1])

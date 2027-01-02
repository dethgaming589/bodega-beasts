"""Sets for the fusing and hatching scenes: pocket/T_PocketCut.png, 768x480.
Four 384x216 paintings (heart stones, swirl, meadow nest, sunburst) and, in the bottom row, the front rim of the nest (128x40)."""
import math,random
src=open('pocket_paint.py').read(); exec(src[:src.index('\n# ')] if '\n# ' in src and 'class Pic' in src[:src.index('\n# ')] else src[:src.index('    def folk')])
def swirl(seed,cols,arms,twist,cx=192,cy=84):
    p=Pic(seed); cs=[hx(c) for c in cols]
    for y in range(H):
        for x in range(W):
            d=math.hypot(x-cx,(y-cy)*1.15); a=math.atan2((y-cy)*1.15,x-cx)
            t=(math.sin(a*arms+twist*math.log(d+6))+1)/2; t=t*.75+max(0,1-d/230)*.45+(BAY[y%4][x%4]/16-.5)*.14
            p.p[y*W+x]=cs[max(0,min(len(cs)-1,int(t*len(cs))))]
    return p
# 1: two heart stones on a hilltop, under the moon and a ribbon of northern lights
A=Pic(3); A.sky([(0,'0c0a24'),(.45,'2a1c56'),(.8,'6a3a7c'),(1,'c8687c')],0,128)
for i in range(90): A.put(A.R.random()*W,A.R.random()**1.5*100,hx(A.R.choice(('fff4dc','a8b8ff','ffc8e8'))),A.R.choice((.5,.8,1)))
for x in range(W):
    for k,(c,y0,hh) in enumerate((('3ce0a0',34,26),('7a5cff',46,22),('ff6ab0',26,16))):
        y=y0+10*math.sin(x/38+k*1.9)+5*math.sin(x/13+k)
        for j in range(hh):
            if (BAY[j%4][x%4]/16)<(1-j/hh)*.62: A.put(x,y+j,hx(c),.42)
A.glow(192,40,46,'fff0c8',.55); A.disc(192,40,17,'fff4d8'); A.disc(187,36,4,'f0dcb0'); A.disc(199,45,3,'f0dcb0'); A.disc(196,34,2,'f0dcb0')
A.poly([(0,128),(0,98),(40,78),(74,100),(120,70),(160,104),(212,84),(250,106),(298,72),(342,102),(384,82),(384,128)],'2c1e50')
A.poly([(0,130),(0,112),(60,98),(120,116),(190,104),(262,118),(320,100),(384,114),(384,130)],'3a2862')
A.poly([(0,216),(0,128),(70,119),(192,114),(314,119),(384,128),(384,216)],'2f4a52'); A.poly([(0,216),(0,134),(70,125),(192,120),(314,125),(384,134),(384,216)],'3c5f5a')
for i in range(260): x=A.R.random()*W; y=124+A.R.random()*90; A.rect(x,y,x,y+1,A.R.choice(('4e7a68','2f4a52','5c8a70')))
for cx,k in ((110,'ff7ab8'),(274,'6ad8ff')):
    A.disc(cx,143,52,'1e2c3c',1,13); A.disc(cx,140,50,'7c7494',1,12); A.disc(cx,138,50,'a8a0bc',1,11); A.disc(cx,138,41,'8c84a4',1,8.5); A.ring(cx,138,36,39,k,.9,.2)
    for dx in (-5,5): A.disc(cx+dx,136,5.5,k,1,3)
    A.poly([(cx-10,137),(cx+10,137),(cx,145)],k)
for x,hh in ((20,46),(52,32),(364,46),(332,32)):
    A.poly([(x-9,132),(x-7,132-hh),(x+5,130-hh),(x+9,132)],'4a4066'); A.poly([(x-9,132),(x-7,132-hh),(x-3,132-hh),(x-3,132)],'6c6088')
# 2: the light they spin in
B=swirl(4,('1a1040','2c1a66','4a2a92','7a3cb8','c45cd0','ff9ad8','ffe0f0'),3,5)
# 3: a nest in a meadow at sunrise
C=Pic(5); C.sky([(0,'5a6ac8'),(.4,'e88aa8'),(.75,'ffc078'),(1,'ffe8a8')],0,112)
C.glow(192,104,120,'fff0b0',.7); C.disc(192,104,30,'fff6d0')
for x,y,r in ((60,34,15),(78,30,20),(98,36,14),(292,44,16),(312,38,22),(336,46,15)): C.disc(x,y,r,'ffe4dc',.85,r*.5)
C.poly([(0,120),(0,92),(70,74),(140,98),(200,90),(270,100),(330,76),(384,92),(384,120)],'7a8ab0'); C.poly([(0,126),(0,106),(90,98),(192,108),(290,98),(384,108),(384,126)],'6aa07c')
C.poly([(0,216),(0,116),(192,111),(384,116),(384,216)],'78c068')
for i in range(420):
    x=C.R.random()*W; y=116+C.R.random()*98; C.rect(x,y,x,y+2,C.R.choice(('94d878','5ca454','a8e088')))
for i in range(44):
    x=C.R.random()*W; y=120+C.R.random()*34
    if abs(x-192)>78: k=C.R.choice(('ff7ab0','ffe05a','fff4f0','a88aff')); C.rect(x-1,y,x+1,y,k); C.rect(x,y-1,x,y+1,k); C.put(x,y,hx('ffb030'))
for x in (22,362):
    C.rect(x-5,60,x+5,124,'7a4a34'); C.rect(x-5,60,x-2,124,'9a6444')
    for dx,dy,r in ((-18,44,20),(16,46,20),(0,28,24),(0,52,22)): C.disc(x+dx,dy,r,'e87aa0'); C.disc(x+dx-4,dy-5,r*.6,'ffa8c4')
def straw(p,cx,cy,rx,ry,front):
    for i in range(520):
        a=p.R.random()*math.pi+(0 if front else math.pi); q=p.R.random(); r=.80+.2*q; x=cx+math.cos(a)*rx*r; y=cy+math.sin(a)*ry*r+(q*6 if front else 0); L=p.R.randint(5,12); s=p.R.uniform(-.35,.35); k=hx(p.R.choice(('e8b860','c88c3c','a86c2c','f8d888','8a5424')))
        for j in range(L): p.put(x+j-L/2,y+s*j,k)
C.disc(192,136,66,'3e7a44',1,13); C.disc(192,132,62,'6a3e1e',1,16); straw(C,192,132,62,16,False); C.disc(192,133,46,'4a2a16',1,9); C.disc(192,134,38,'f0dcb4',1,6)
# 4: the big moment, sunbeams from the middle
E_=Pic(6); cs=[hx(c) for c in ('f08a5c','ffb060','ffd078','ffe8a0','fff8dc')]
for y in range(H):
    for x in range(W):
        d=math.hypot(x-192,y-88); a=math.atan2(y-88,x-192); t=(.30 if math.sin(a*12)>0 else .12)+max(0,1-d/190)*.72+(BAY[y%4][x%4]/16-.5)*.12
        E_.p[y*W+x]=cs[max(0,min(4,int(t*5)))]
# the rim that hides the bottom of the egg, on a see-through strip
K=(255,0,255); N=Pic(7); N.p=[K]*(W*H); N.disc(64,8,62,'6a3e1e',1,22)
for y in range(0,9):
    for x in range(W): N.p[y*W+x]=K
straw(N,64,8,62,18,True)
for y in range(0,5):
    for x in range(W): N.p[y*W+x]=K
out=bytearray(768*480*4)
def paste(p,ox,oy,w=W,h=H):
    for y in range(h):
        for x in range(w):
            c=p.p[y*W+x]
            if c!=K: i=((oy+y)*768+ox+x)*4; out[i:i+4]=bytes((*[max(0,min(255,round(v))) for v in c],255))
# the game draws the first and last rows on beyond the picture, so those rows are one plain color, dithered in over a few rows
from collections import Counter
BAY=(0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5)
for P_ in (A,C):
    for top in (1,0):
        row=lambda k: (k if top else H-1-k)*W
        cc=Counter(tuple(round(v) for v in P_.p[row(0)+x]) for x in range(W)).most_common(1)[0][0]
        for k in range((16 if P_ is A else 4) if top else 8):
            for x in range(W):
                if k==0 or BAY[(k%4)*4+x%4]/16>=k/((16 if P_ is A else 4) if top else 8): P_.p[row(k)+x]=cc
paste(A,0,0); paste(B,384,0); paste(C,0,216); paste(E_,384,216); paste(N,0,432,128,40)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','768x480','-i','-','pocket/T_PocketCut.png'],input=bytes(out),check=True)

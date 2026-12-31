"""Bodega Beasts: roadside scenery for the driving scene (all original)."""
import math,random
def hx(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
W=512
src=open('pocket_world.py').read(); ns={}; exec(src[:src.index('SEASON=')],ns); I=ns['Im'](W,448)
def put(x,y,c): I.set(x%W,y,hx(c))
def rc(x,y,w,h,c):
    for b in range(y,y+h):
        for a in range(x,x+w): put(a,b,c)
# grass dark/mid/light, leaves dark/mid/light, blossom
SE=[('5cb870 7cd88c b4f0a4','b0508c f08cc0 ffd4ec','ffe0f0'),('3c9c64 58c07c 98e49c','1f6e48 3ca464 8ce07c','ffe870'),('b87840 d89c50 f4cc7c','a03c28 e47c38 ffc860','fff0a0'),('b8cce0 dce8f4 ffffff','587c94 b8d0e4 ffffff','c8e0ff')]
for n,(g,l,fl) in enumerate(SE):
    g=g.split(); l=l.split(); R=random.Random(5); y0=n*64
    for x in range(W):                                   # bank
        t=y0+46+int(1.6*math.sin(x*math.tau*3/W)+1.2*math.sin(x*math.tau*8/W))
        for y in range(t,y0+64): put(x,y,g[2] if y==t else g[1] if (x*5+y*3)%13>1 else g[0])
        if x%3==0: put(x,t-1,g[1])
    for q in range(40): x,y=R.randrange(W),y0+R.randint(51,61); put(x,y,fl); put(x+1,y,fl); put(x,y+1,g[0])
    for x in range(0,W,16):                              # picket rail, with gaps
        if (x//128)%2==0: rc(x+4,y0+38,3,12,'f8f0e4'); put(x+5,y0+37,'f8f0e4'); rc(x+6,y0+40,1,10,'b8b0c8'); rc(x,y0+41,16,2,'f8f0e4'); rc(x,y0+45,16,1,'d0c8d8')
    for i,cx in enumerate((36,92,150,214,258,318,384,438,488)):
        if i%3==1:                                       # pine
            rc(cx-2,y0+42,4,8,'6c4838')
            for k in range(3):
                for y in range(16):
                    w=int((y+3)*(.55+.16*k))
                    for a in range(-w,w+1): put(cx+a,y0+3+k*11+y,l[2] if a<-w*.35 and y%4<2 else l[1] if a<w*.25 else l[0])
        else:                                            # round tree
            rc(cx-2,y0+34,5,16,'7c5440'); rc(cx+1,y0+34,2,16,'54382c')
            for y in range(-17,18):
                for a in range(-18,19):
                    r=(a/17)**2+(y/16)**2+.10*math.sin(a*1.1+y*.8)
                    if r<1: v=(-a*.6-y)/17+.12*math.sin(a*2.1)*math.cos(y*1.7); put(cx+a,y0+20+y,l[2] if v>.45 else l[1] if v>-.25 else l[0])
    for cx in (70,330): rc(cx,y0+30,2,20,'6c4838'); rc(cx-8,y0+22,18,11,'3c2c40'); rc(cx-7,y0+23,16,9,'2c7868'); rc(cx-4,y0+26,8,1,'fff4dc'); rc(cx-4,y0+29,11,1,'fff4dc'); rc(cx+3,y0+25,1,3,'fff4dc')
    y1=320+n*32                                          # bushes that whip past in front
    for cx,w in ((30,26),(150,18),(236,30),(400,22)):
        for y in range(32):
            for a in range(-w,w+1):
                r=(a/w)**2+((y-32)/ (22+w*.2))**2+.13*math.sin(a*.9+cx)*math.cos(y*.7)
                if r<1: v=(-a*.4-(y-22))/20+.2*math.sin(a*1.9+y*1.3); put(cx+a,y1+y,l[1] if v>.55 else l[0] if v>-.1 else '2c2440' if n<3 else '40586c')
# the road
for y in range(60):
    for x in range(W):
        c='f4e8d0' if y==0 else 'c8bcc4' if y<4 else '4a4258' if y<6 else '6c6480' if (x*7+y*13)%29 else '7c7490'
        if y>=6 and (x*3+y*31)%97==0: c='5c546c'
        if 30<=y<33 and x%64<36: c='ffd05c' if y<32 else 'c89440'
        if 9<=y<10: c='d8d0dc'
        if y>=54: c='c8bcc4' if y>55 else 'f4e8d0'
        put(x,256+y,c)
I.save('T_PocketRoad')

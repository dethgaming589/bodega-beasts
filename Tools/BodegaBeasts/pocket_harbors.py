"""Bodega Beasts: waterfronts for the travel scenes, one style per kind of town, in four seasons, and the free road-trip bus (all original)."""
import random,math,sys
src=open('pocket_world.py').read(); ns={}; exec(src[:src.index('SEASON=')],ns); Im=ns['Im']
W=512; hx=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
LEAF={0:('8ce890','4cb870','2c8c60'),1:('ffd8ec','f49cc4','c4689c'),2:('ffc860','e88440','b05034'),3:('ffffff','dcecf8','8cb0c4')}
def strip(I,y0,kind,se):
    R=random.Random(40+kind); O='3a3048'
    def put(x,y,c,a=255):
        if 0<=y<96: I.set(x%W,y0+y,hx(c),a)
    def rc(x,y,w,h,c):
        for b in range(y,y+h):
            for a in range(x,x+w): put(a,b,c)
    snow=se==3
    def tree(cx,base,r,trunk='6a4838'):
        rc(cx-1,base-r//2,3,r//2,trunk)
        for y in range(-r,r+1):
            for q in range(-r,r+1):
                d=(q/r)**2+(y/r)**2
                if d<1: put(cx+q,base-r-r//3+y,O if d>.84 else LEAF[se][0] if q+y<-r*.35 else LEAF[se][1] if q+y<r*.5 else LEAF[se][2])
    def pine(cx,base,h):
        rc(cx-1,base-4,3,4,'5a4038')
        for y in range(h-4):
            w=1+(y%9)*.55+y*.17; 
            for q in range(-int(w),int(w)+1): put(cx+q,base-h+y,O if abs(q)>w-1 else 'f4faff' if snow and y%9<4 else '3c9070' if q<0 else '2c6c5c')
    def roof(x,y,w,h,c,d,peak=True):
        for k in range(h):
            i=int(k*(w/2)/h) if peak else 0
            for q in range(w-2*((w//2)-1-i) if peak else w):
                a=(x+(w//2)-1-i+q) if peak else x+q; put(a,y+k,'f4faff' if snow and k<h*.6 else c if (k%4) else d)
    def win(x,y,w=6,h=8,g='a8e0f0'): rc(x-1,y-1,w+2,h+2,O); rc(x,y,w,h,g); rc(x,y,2,2,'ffffff')
    top='f0e4cc'; quay=('5c5468','9c90a0')
    x=0; k=0
    if kind==0: # coral coast: pastel huts on stilts, palms
        top,quay='ffe8b0',('e0b878','f4d498')
        while x<W-10:
            w=min(R.choice([34,40,46]),W-x); a,b=[('ff9c8c','d87468'),('8cdcd0','60b4ac'),('ffe08c','dcb45c'),('b8a4f0','8c78c8')][k%4]; h=R.randint(20,30); y=78-h
            for q in range(3,w-6,9): rc(x+q,78,3,8,'8a5a3c')
            rc(x+2,y,w-8,h,a); rc(x+w-10,y,4,h,b); roof(x-1,y-13,w-2,13,'e8c070','b88848')
            for q in range(6,w-16,12): win(x+q,y+6)
            rc(x+w//2-6,y+h-12,8,12,O); rc(x+w//2-5,y+h-11,6,11,'fff4e0'); x+=w; k+=1
        for cx in range(18,W,74):
            for q in range(34): rc(cx+int(4*math.sin(q*.06)),50+q,3,1,'9c6c44' if q%4 else '7c5034')
            for an in range(7):
                for t in range(15):
                    u=an/6*math.pi; c=LEAF[se][1] if t%3 else LEAF[se][2]; rc(cx+1+int(t*math.cos(u)*1.15),50-int(t*math.sin(u)*.8)+t*t//26,2,2,c)
    if kind==1: # moon town: pale towers, domes, round windows
        quay=('504c80','8078b0'); top='dcd4f8'
        while x<W-10:
            w=min(R.choice([28,34,40]),W-x); h=R.randint(30,54); y=86-h; a,b=[('d8d0f4','a89cd4'),('b4c4f0','8494cc'),('ecd8f0','bca0cc')][k%3]
            rc(x+1,y,w-3,h,O); rc(x+2,y+1,w-5,h-1,a); rc(x+w-7,y+1,4,h-1,b); r=(w-3)//2; cx=x+1+r
            for q in range(-r,r+1):
                for z in range(int(math.sqrt(r*r-q*q)*.8)+1): put(cx+q,y-z,'f4faff' if snow and z>r*.35 else '7068c0' if q<r*.3 else '504898')
            rc(cx,y-int(r*.8)-7,1,7,'ffe08c'); rc(cx-1,y-int(r*.8)-8,3,3,'ffe08c')
            for yy in range(y+7,72,14):
                for q in range(-3,4):
                    for z in range(-3,4):
                        if q*q+z*z<12: put(cx+q,yy+z,O if q*q+z*z>7 else 'ffe8a0')
            rc(cx-4,74,9,12,O); rc(cx-3,75,7,11,'6058a8'); x+=w; k+=1
        for cx in range(30,W,92): tree(cx,86,9)
    if kind==2: # thorn town: dark timber, steep roofs, brambles
        quay=('3c4848','687c74'); top='b8c8a8'
        while x<W-10:
            w=min(R.choice([32,38,44]),W-x); h=R.randint(20,32); y=86-h
            rc(x+2,y,w-5,h,'c4b088'); 
            for q in range(2,w-3,9): rc(x+q,y,2,h,'5c4034')
            rc(x+2,y+h//2,w-5,2,'5c4034'); roof(x-1,y-24,w+1,24,['587868','785068','50688c'][k%3],['405c50','583850','3c5070'][k%3])
            for q in range(6,w-14,18): win(x+q,y+4,5,6,'ffe0a0')
            rc(x+w//2-4,72,9,14,O); rc(x+w//2-3,73,7,13,'7c3c50'); x+=w; k+=1
        for q in range(W):
            z=80+int(3*math.sin(q*.13)+2*math.sin(q*.31)); rc(q,z,1,3,'2c5c48' if q%7 else '88c878')
            if q%23==0: rc(q,z-2,3,3,'e85c88')
        for cx in range(8,W,66): pine(cx,86,R.randint(34,46))
    if kind==3: # river landing: cottages, big trees, hedges
        quay=('7a5438','a87c50'); top='c8a070'
        for cx in range(0,W,46): tree(cx+R.randint(-5,5),84,R.randint(14,19))
        for cx in range(24,W,128):
            c,d=[('e06858','b84848'),('5c88d0','4468a8'),('e8a848','c08030'),('58a880','408464')][k%4]; k+=1
            rc(cx,58,44,28,O); rc(cx+1,58,42,27,'fff0d8'); rc(cx+37,58,6,27,'e0c8a8'); roof(cx-5,38,54,21,c,d); win(cx+6,66); win(cx+29,66); rc(cx+17,68,10,18,O); rc(cx+18,69,8,17,d)
            rc(cx+34,34,5,10,'8c6058')
        for q in range(W):
            z=2+int(1.5*math.sin(q*.5)); rc(q,86-z,1,z,LEAF[se][2 if q%5 else 1])
    if kind==4: # mountain town: stone halls, banners, pines
        quay=('585c70','8c94a8'); top='e8ecf4'
        for cx in range(14,W,58): pine(cx,86,R.randint(44,60))
        while x<W-10:
            w=min(R.choice([48,56,64]),W-x); h=R.randint(24,34); y=86-h
            if k%2==0:
                rc(x+4,y,w-10,h,O); 
                for yy in range(y+1,86):
                    for q in range(5,w-7): put(x+q,yy,'b8bccc' if (yy-y)%7 and (q+((yy-y)//7)*6)%13 else '8c90a8')
                roof(x,y-17,w-2,17,['c85050','4878b8','d09040'][k//2%3],['983c40','345c94','a86c30'][k//2%3]); rc(x+w//2-6,70,12,16,O); rc(x+w//2-5,71,10,15,'7c5438'); win(x+10,y+7,6,8,'ffe0a0'); win(x+w-20,y+7,6,8,'ffe0a0')
                for q in range(16): rc(x+w//2-3,y+q-2,6,1,'ffd85c' if q<14 or q%2 else 'd89c30')
            x+=w; k+=1
    for y in range(86,96):
        for q in range(W): put(q,y,('ffffff' if snow else top) if y==86 else quay[0] if (y%5==0 or (q+(y//5)*9)%18==0) else quay[1])
def bus(I,x0,y0):
    O='241c34'
    def rc(x,y,w,h,c,a=255):
        for b in range(y,y+h):
            for q in range(x,x+w): I.set(x0+q,y0+b,hx(c),a)
    # body with rounded corners, a cream roof, a pink stripe and clear windows
    for y in range(8,84):
        i=max(0,5-(y-8)) if y<13 else 0
        for x in range(4+i,188-(i*2 if y<40 else 0)):
            e=y in(8,83) or x in(4+i,187-(i*2 if y<40 else 0)); c=O if e else 'fff4e0' if y<18 else '38b088' if y<20 else '4cc89c' if y<50 else 'ff5ca8' if y<56 else '38a880' if y<78 else '2c7c68'
            I.set(x0+x,y0+y,hx(c),255)
    for k in range(5):
        x=12+k*30; rc(x-1,21,26,25,O); rc(x,22,24,23,'8cd4ec',70)
        for q in range(9): rc(x+3+q,24+(9-q),1,2,'ffffff',150)
    rc(161,21,24,38,O); rc(162,22,22,36,'a8e4f8',90); rc(164,24,3,20,'ffffff',150)
    rc(183,62,6,8,'fff0a0'); rc(3,62,4,7,'ff5a5a'); rc(182,72,9,6,'c8c4d8'); rc(2,72,8,6,'c8c4d8')
    rc(60,9,66,8,O); rc(61,10,64,6,'ffd85c')
    for cx in(42,146):
        for y in range(-14,15):
            for q in range(-14,15):
                d=math.hypot(q,y)
                if d<14: I.set(x0+cx+q,y0+82+y,hx(O if d>7 else 'd8d4e4' if d>3 else '6c6880'),255)
if __name__=='__main__':
    I=Im(W,2048)
    for se in range(4):
        for k in range(5): strip(I,(se*5+k)*96,k,se)
    bus(I,0,1930); I.save('T_PocketHarbor')

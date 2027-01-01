"""Ten magic keepsakes for Moonlit Remedies: 32x32 icons in a 160x64 sheet."""
import math
from pocket_rooms import Im,paint,png,hx,D
K='241c3c'; im=Im(160,64); box,frame,text=paint(im)
def disc(cx,cy,r,k,ry=None):
    ry=ry or r
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-r)-1,int(cx+r)+2):
            if 0<=x<160 and 0<=y<64 and ((x+.5-cx)/r)**2+((y+.5-cy)/ry)**2<=1: im.set(x,y,hx(k))
def star(cx,cy,r,k):
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            if abs(x*y)<=r*.6 and abs(x)+abs(y)<=r: im.set(cx+x,cy+y,hx(k))
def poly(v,k):
    for y in range(64):
        for x in range(160):
            a=False; j=len(v)-1
            for i in range(len(v)):
                (xi,yi),(xj,yj)=v[i],v[j]
                if (yi>y+.5)!=(yj>y+.5) and x+.5<(xj-xi)*(y+.5-yi)/(yj-yi)+xi: a=not a
                j=i
            if a: im.set(x,y,hx(k))
def cut(cx,cy,r,ry=None):
    ry=ry or r
    for y in range(64):
        for x in range(160):
            if ((x+.5-cx)/r)**2+((y+.5-cy)/ry)**2<=1: im.p[(y*160+x)*4:(y*160+x)*4+4]=bytes(4)
def o(n): return n%5*32,n//5*32
x,y=o(0); disc(x+16,y+20,10,K); disc(x+16,y+20,9,'d8a83a'); disc(x+16,y+20,7,K); cut(x+16,y+20,6); disc(x+16,y+9,7,K); disc(x+16,y+9,6,'c8e4ff'); disc(x+14,y+7,2.5,'ffffff'); disc(x+18,y+11,2,'8ab4f0')          # Moonstone Ring
x,y=o(1); [disc(x+16+11*math.cos(a*.26),y+6+8*math.sin(a*.26),1.4,'d8a83a') for a in range(13)]; star(x+16,y+19,12,K); star(x+16,y+19,10,'ffe08a'); star(x+16,y+19,5,'ffffff')                                       # Star Amulet
x,y=o(2); [disc(x+16+10*math.cos(a*.26),y+4+7*math.sin(a*.26),1.3,'c8ccd8') for a in range(13)]; disc(x+16,y+20,9,K,10); disc(x+16,y+20,8,'e8504a',9); poly([(x+16,y+13),(x+21,y+21),(x+16,y+27),(x+11,y+21)],'ffb84c'); poly([(x+16,y+18),(x+19,y+22),(x+16,y+26),(x+13,y+22)],'fff0a0')   # Ember Locket
x,y=o(3); box(x+15,y+18,x+17,y+30,'2c7a44'); [disc(x+16+a*5,y+12+b*5,6,K) for a in(-1,1) for b in(-1,1)]; [disc(x+16+a*5,y+12+b*5,5,'4cc86a') for a in(-1,1) for b in(-1,1)]; [disc(x+15+a*5,y+11+b*5,2,'a8f4b0') for a in(-1,1) for b in(-1,1)]; disc(x+16,y+12,2,'2c7a44')   # Lucky Clover
x,y=o(4); disc(x+16,y+13,9,K,10); disc(x+16,y+13,8,'f0b83c',9); box(x+6,y+19,x+27,y+24,K); box(x+7,y+20,x+26,y+23,'ffd870'); disc(x+16,y+27,3,K); disc(x+16,y+27,2,'c88a2c'); box(x+14,y+2,x+19,y+5,'c88a2c'); disc(x+13,y+11,2,'fff4c0',5)   # Gold Bell
x,y=o(5); box(x+6,y+5,x+26,y+27,K); box(x+7,y+6,x+25,y+26,'f4e4bc'); box(x+4,y+3,x+28,y+7,'c89468'); box(x+4,y+24,x+28,y+28,'c89468'); [box(x+10,y+10+q*4,x+22-q*2,y+11+q*4,'7a5ab8') for q in range(3)]; star(x+20,y+20,3,'e8504a')   # Sage Scroll
x,y=o(6); disc(x+16,y+14,8,K,9); disc(x+16,y+14,7,'7a8cd8',8); box(x+7,y+20,x+26,y+23,K); box(x+8,y+21,x+25,y+22,'b8c4ff'); box(x+15,y+2,x+18,y+6,'5a68b0'); poly([(x+4,y+4),(x+7,y+1),(x+29,y+27),(x+26,y+30)],K); poly([(x+5,y+4),(x+7,y+2),(x+28,y+27),(x+26,y+29)],'ff7ac0')   # Hush Bell
x,y=o(7); poly([(x+16,y+1),(x+25,y+12),(x+21,y+30),(x+11,y+30),(x+7,y+12)],K); poly([(x+16,y+3),(x+23,y+12),(x+20,y+28),(x+12,y+28),(x+9,y+12)],'6ae0c8'); poly([(x+16,y+3),(x+16,y+28),(x+12,y+28),(x+9,y+12)],'b8fff0'); disc(x+25,y+24,3,'8ad8ff',4)   # Dew Crystal
x,y=o(8); poly([(x+4,y+29),(x+8,y+14),(x+18,y+4),(x+29,y+1),(x+26,y+12),(x+17,y+22),(x+7,y+28)],K); poly([(x+8,y+25),(x+10,y+15),(x+19,y+6),(x+27,y+3),(x+24,y+11),(x+16,y+20)],'5ac8f0'); poly([(x+8,y+25),(x+19,y+13),(x+27,y+3),(x+24,y+11),(x+16,y+20)],'c8f4ff'); [im.set(x+6+q,y+28-q,hx('ffffff')) for q in range(18)]   # Swift Feather
x,y=o(9); disc(x+16,y+17,12,K,11); disc(x+16,y+17,11,'ffb8d0',10); disc(x+18,y+18,8,'ff8ab0',7); disc(x+19,y+19,5,'ffe0ea',4.5); disc(x+20,y+20,2.5,'d8608c'); [im.set(x+8+q*2,y+9-q%2,hx('ffffff')) for q in range(5)]; poly([(x+3,y+22),(x+10,y+20),(x+8,y+28)],'ffb8d0')   # Echo Shell
png(D+'T_PocketRelics.png',160,64,im.p)

"""Moonlit Remedies: turns one Lanternport rowhouse (room 8) into an original magic shop, plus its front and item icons."""
import json,math,subprocess
from pocket_rooms import Im,paint,png,hx,D
K='241c3c'
def disc(im,cx,cy,r,k,ry=None):
    ry=ry or r
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-r)-1,int(cx+r)+2):
            if 0<=x<im.w and ((x+.5-cx)/r)**2+((y+.5-cy)/ry)**2<=1: im.set(x,y,hx(k))
def star(im,cx,cy,r,k):
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            if abs(x*y)<=r*.6 and abs(x)+abs(y)<=r: im.set(cx+x,cy+y,hx(k))
# ---------------------------------------------------------------- the room
im=Im(256,192); box,frame,text=paint(im)
for y in range(192):
    for x in range(256):
        if y<48: k=K if y in(0,47) else 'd8a83a' if y in(41,42) else '5a3a80' if y>42 else ('3a2860' if (x//8+y//8)%2 else '402c68')
        else: k='3c2c54' if y%8==0 or (x+(y//8%2)*24)%48==0 else '5c4478' if (y//8)%2 else '644c82'
        if x<14 or x>241 or (y>178 and not 110<=x<146): k='1a1433' if x<12 or x>243 or y>180 else K
        im.set(x,y,hx(k))
for x,y,r in((26,10,3),(52,24,2),(70,12,2),(186,24,2),(168,12,3),(230,20,3),(214,8,2),(38,32,2)): star(im,x,y,r,'ffe08a')
lab='MOONLIT REMEDIES'; w=len(lab)*3; frame(128-w-6,5,128+w+6,19,'2a2248'); text(lab,128-w,9,'ffe08a')
disc(im,128,128,46,'2a1c48',20); disc(im,128,128,43,'7a4cb0',18); disc(im,128,128,39,'4a2c78',15); disc(im,124,127,12,'ffe08a',9); disc(im,130,125,11,'4a2c78',8)
for a in range(8): star(im,int(128+31*math.cos(a*.785)),int(128+11*math.sin(a*.785)),2,'ffe08a')
box(82,94,178,99,'2c2040'); frame(80,72,176,95,'5a3a80','8a64c4'); box(82,76,174,79,'d8a83a')
for n in range(5): star(im,92+n*18,87,3,'ffe08a')
disc(im,150,66,8,K); disc(im,150,66,7,'7ad8f0'); disc(im,148,63,3,'e8ffff'); box(143,73,157,76,'d8a83a')
for n,c in enumerate(('e0508c','5cd48c','ffb84c')): x=90+n*11; box(x,62,x+7,73,K); box(x+1,65,x+6,72,c); box(x+2,60,x+5,64,'e8ecf4'); box(x+2,66,x+3,69,'fff4ff')
def shelf(X):
    frame(X,22,X+31,62,'4a3058','7a5490')
    for n in range(3):
        box(X+2,25+n*12,X+29,35+n*12,'241830')
        for m in range(5): c=('e0508c','5cd48c','7ad8f0','ffb84c','b88cf4')[(m*2+n)%5]; box(X+4+m*5,28+n*12+m%2,X+7+m*5,35+n*12,c); box(X+5+m*5,26+n*12+m%2,X+6+m*5,28+n*12,'e8ecf4')
shelf(176); shelf(208)
disc(im,40,88,23,'2c2040',7); disc(im,40,76,20,K,17); disc(im,40,76,18,'3a3848',15); disc(im,34,74,7,'585468',9); disc(im,40,64,19,K,7); disc(im,40,64,16,'3cc870',5)
for x,y,r in((34,62,3),(45,65,2),(41,56,2),(48,50,2),(37,48,3)): disc(im,x,y,r,'a8f8b8')
box(202,125,232,131,'2c2040'); frame(200,106,231,122,'6a3a90','a070d0'); box(203,122,206,127,'3a2450'); box(225,122,228,127,'3a2450')
for n,c in enumerate(('fff4dc','ffd0e8','d0f4ff')): x=205+n*8; box(x,100-n,x+6,111-n,K); box(x+1,101-n,x+5,110-n,c); star(im,x+3,105-n,1,K)
for x,y in((24,152),(232,152)):
    box(x-1,y-4,x+1,y+12,'d8a83a'); box(x-5,y+11,x+5,y+13,'d8a83a'); box(x-3,y-14,x+3,y-4,'fff4dc'); disc(im,x,y-18,3,'ffb84c',5); disc(im,x,y-17,1.5,'fff8c8',3)
g=[list('#'*16) for _ in range(3)]+[list('#'+'.'*14+'#') for _ in range(8)]+[list('#######>>#######')]
def blk(x,y,w=1,h=1,c='#'):
    for n in range(h):
        for m in range(w): g[y+n][x+m]=c
blk(5,5,6,1,'@'); blk(5,4,6,1); blk(6,3,4,1); blk(11,3,4,1); blk(1,4,3,2); blk(12,7,2,1); blk(1,9); blk(14,9)
# ---------------------------------------------------------------- write sheet and data
if json.load(open(D+'rooms.json'))['reg'][8]!='Moonlit Remedies': # freshly generated rooms: keep a clean copy to paint over
    import shutil
    for f,e in(('T_PocketRooms0','.png'),('rooms','.json')): shutil.copy(D+f+e,D+f+'_before_magic'+e)
raw=bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',D+'T_PocketRooms0_before_magic.png','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout); assert len(raw)==1024*768*4
for y in range(192): i=((384+y)*1024)*4; raw[i:i+1024]=im.p[y*1024:y*1024+1024]
png(D+'T_PocketRooms0.png',1024,768,raw)
R=json.load(open(D+'rooms_before_magic.json')); s=[list(R['sol'][0][y*64:y*64+64]) for y in range(48)]
for y in range(12): s[24+y][:16]=g[y]
keep=[i for i,p in enumerate(R['people']) if p[0]==26 and p[1]<16 and 24<=p[2]<36]; assert keep==[18,19]
R['people'][18]=[26,8,28,57,'',0,0]; R['people'][19]=[26,4,32,50,'I asked for a love potion. She sold me a mirror and a comb.',1,0]; s[32][4]='@'
R['sol'][0]=''.join(''.join(l) for l in s); R['spots']+=[[26,x,29,39] for x in range(5,11)]; R['reg'][8]='Moonlit Remedies'
json.dump(R,open(D+'rooms.json','w'))
# ---------------------------------------------------------------- shop front (48x44) and six icons (32x32)
im=Im(256,64); box,frame,text=paint(im)
frame(1,0,46,12,'2a2248','4a3a78'); text('MAGIC',9,3,'ffe08a'); star(im,5,6,2,'7ad8f0'); star(im,42,6,2,'7ad8f0')
box(0,13,47,14,K)
for n in range(8): box(n*6,14,n*6+5,20+(n%2),'6a3ab0' if n%2 else 'e8d8ff')
box(0,22,47,22,K)
frame(3,23,26,42,'1c1438','d8a83a'); disc(im,15,33,7,'7ad8f0'); disc(im,13,31,3,'e8ffff'); box(9,39,21,41,'d8a83a'); star(im,7,28,2,'ffe08a'); star(im,23,36,2,'ffe08a')
def ic(n): return 48+32*n
x=ic(0); [disc(im,x+c,17,9,k) or disc(im,x+c,17,7,h) or disc(im,x+c,17,4.5,'2a1c48') for c,k,h in((11,K,'ff5ab4'),(21,K,'4cf07a'))]; star(im,x+16,16,6,'fff4c0')
x=ic(1); [disc(im,x+26-n*3,6+n*3,2+n*.7,('ffe08a','ffb84c','ff7a3c')[n//2]) for n in range(6)]; disc(im,x+11,21,8,K); disc(im,x+11,21,7,'a08468'); disc(im,x+9,19,3,'d0b490'); disc(im,x+13,24,2,'6c5444')
x=ic(2)
for y in range(24):
    h=int(y*.55)
    for m in range(-h,h+1): im.set(x+16+m,4+y,hx(K if abs(m)>=h or y==23 else ('ff8ab8','ffe08a','8af0a8','7ad8f0','b88cf4')[min(4,(m+h)*5//(2*h+1))]))
x=ic(3); [disc(im,x+16+8*math.cos(a*1.257-1.57),15+8*math.sin(a*1.257-1.57),5.5,K) for a in range(5)]; [disc(im,x+16+8*math.cos(a*1.257-1.57),15+8*math.sin(a*1.257-1.57),4.5,'ff7ac0') for a in range(5)]; disc(im,x+16,15,4,'ffe08a'); box(x+15,25,x+17,30,'3aa85c')
x=ic(4); star(im,x+16,16,14,K); star(im,x+16,16,12,'b88cf4'); star(im,x+16,16,8,'fff4c0'); star(im,x+6,7,3,'ffe08a'); star(im,x+27,25,3,'7ad8f0')
x=ic(5); box(x+12,3,x+20,9,'c89468'); box(x+12,8,x+20,14,K); box(x+13,9,x+19,14,'c8f4ff'); disc(im,x+16,20,10,K); disc(im,x+16,20,8.5,'c8f4ff'); disc(im,x+16,22,7.5,'5a8cf0'); disc(im,x+15,21,4,'fff4c0'); disc(im,x+17,20,3.5,'5a8cf0')
png(D+'T_PocketMagic.png',256,64,im.p)

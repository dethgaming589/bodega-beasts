"""Cozy Nest Daycare: turns one Lanternport rowhouse (room 5) into a nursery for Beastkins, plus its front, nests and eggs.
Runs after pocket_rooms.py, pocket_magic.py and pocket_corner.py; safe to run again."""
import json,math,subprocess,os,shutil
from pocket_rooms import Im,paint,png,hx,D
K='241c3c'; ROOM=5; NAME='Cozy Nest Daycare'; X0,Y0=ROOM%4*16,ROOM//4*12
def disc(im,cx,cy,r,k,ry=None):
    ry=ry or r
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-r)-1,int(cx+r)+2):
            if 0<=x<im.w and 0<=y<im.h and ((x+.5-cx)/r)**2+((y+.5-cy)/ry)**2<=1: im.set(x,y,hx(k))
def egg(im,cx,cy,r,a='fff4dc',b='5cc8b8',c='ff8ab8'):
    for y in range(-int(r*1.35)-1,int(r)+2):
        h=r*1.35 if y<0 else r
        for x in range(-int(r)-1,int(r)+2):
            d=((x+.5)/r)**2+((y+.5)/h)**2
            if d<=1: im.set(cx+x,cy+y,hx(K if d>.80 else 'e0cdb0' if x>r*.35 and y>-r*.3 else a))
    for x,y,q,k in((-.35,-.55,.24,b),(.3,-.1,.28,c),(-.3,.35,.26,b),(.15,-.85,.16,c)): disc(im,cx+x*r,cy+y*r,max(1,q*r),k)
def nest(im,cx,cy,w,front=True):
    disc(im,cx,cy,w,K,w*.42); disc(im,cx,cy,w-1,'a8703c',w*.42-1); disc(im,cx,cy-1,w*.74,'6a4020',w*.25); disc(im,cx,cy,w*.68,'f0d890',w*.2)
    for i in range(18): a=i*.349; x=int(cx+math.cos(a)*w*.86); y=int(cy+math.sin(a)*w*.34); [im.set(x+j,y+(j%2),hx(('d8a050','c08844')[i%2])) for j in range(-2,3)]
# ---------------------------------------------------------------- the room
im=Im(256,192); box,frame,text=paint(im)
for y in range(192):
    for x in range(256):
        if y<48: k=K if y in(0,47) else 'f4f0e0' if y in(41,42) else '7cc8b4' if y>42 else ('ffe4c0' if (x//12)%2 else 'ffdab0')
        else: k='c89a68' if y%8==0 or (x+(y//8%2)*24)%48==0 else 'e4bc88' if (y//8)%2 else 'e0b680'
        if x<14 or x>241 or (y>178 and not 110<=x<146): k='1a1433' if x<12 or x>243 or y>180 else K
        im.set(x,y,hx(k))
lab='COZY NEST DAYCARE'; w=len(lab)*3; frame(128-w-6,5,128+w+6,19,'2c7868','5cb8a0'); text(lab,128-w,9,'fff4dc')
for n,c in enumerate(('ff8ab8','ffd65a','7ad8f0','8ae0a0')): # paper eggs on a string along the wall
    for s in (0,1): x=(24 if s==0 else 190)+n*14; egg(im,x,30+(n%2)*2,4,c,'fff4dc','fff4dc')
# counter and the book of eggs
box(82,94,178,99,'8a6840'); frame(80,72,176,95,'5cb8a0','8ae0c8'); box(82,76,174,79,'fff4dc')
for n in range(5): egg(im,92+n*18,88,4,'fff4dc','ff8ab8','ffd65a')
frame(94,62,112,73,'ffffff','d8d8e8'); box(103,63,104,72,K); egg(im,152,67,5,'ffd65a','fff4dc','ff8ab8')
# two nests on a round rug each, a play mat with blocks, a toy shelf
for cx in (62,194): disc(im,cx,136,33,'c08850',17); disc(im,cx,135,32,'ff9ab0' if cx<128 else '8ac8f0',16); disc(im,cx,135,27,'ffc0cc' if cx<128 else 'b4e0fa',13); nest(im,cx,136,22)
frame(18,52,50,92,'a87848','d0a068')
for n in range(3):
    box(21,56+n*12,47,65+n*12,'6a4828')
    for m in range(4): c=('ff8ab8','ffd65a','7ad8f0','8ae0a0','c79bff')[(m+n*2)%5]; disc(im,25+m*6,62+n*12,2.6,c) if (m+n)%2 else box(23+m*6,59+n*12,27+m*6,64+n*12,c)
frame(206,54,238,90,'f4f0e0','ffffff'); box(209,58,235,86,'9ce0f8'); disc(im,229,64,4,'fff0a0'); disc(im,216,84,8,'7cc86a',5); disc(im,228,86,9,'68b45c',6); box(221,58,222,86,'f4f0e0')
for x,y,c in((122,138,'ff8ab8'),(132,138,'7ad8f0'),(127,129,'ffd65a')): frame(x,y,x+9,y+9,c)
g=[list('#'*16) for _ in range(3)]+[list('#'+'.'*14+'#') for _ in range(8)]+[list('#######>>#######')]
def blk(x,y,w=1,h=1,c='#'):
    for n in range(h):
        for m in range(w): g[y+n][x+m]=c
blk(1,3,3,3); blk(12,3,3,3); blk(5,5,6,1,'@'); blk(5,4,6,1); blk(6,3,4,1); blk(2,8,4,1,'@'); blk(10,8,4,1,'@'); blk(7,8,2,1)
raw=bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',D+'T_PocketRooms0.png','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout); assert len(raw)==1024*768*4
R=json.load(open(D+'rooms.json'))
if R['reg'][ROOM]!=NAME:
    for f,e in(('T_PocketRooms0','.png'),('rooms','.json')): shutil.copy(D+f+e,D+f+'_before_daycare'+e)
for y in range(192): i=((Y0*16+y)*1024+X0*16)*4; raw[i:i+1024]=im.p[y*1024:y*1024+1024]
png(D+'T_PocketRooms0.png',1024,768,raw)
s=[list(R['sol'][0][y*64:y*64+64]) for y in range(48)]
for y in range(12): s[Y0+y][X0:X0+16]=g[y]
here=[k for k,p in enumerate(R['people']) if p[0]==26 and X0<=p[1]<X0+16 and Y0<=p[2]<Y0+12]; assert len(here)==2,here
R['people'][here[0]]=[26,X0+8,Y0+4,57,'',0,0]; R['people'][here[1]]=[26,X0+2,Y0+10,56,'I only came to drop one off. That was three hours ago. They are all so round.',1,0]; s[Y0+10][X0+2]='@'
R['sol'][0]=''.join(''.join(l) for l in s)
R['spots']=[q for q in R['spots'] if not(q[0]==26 and X0<=q[1]<X0+16 and Y0<=q[2]<Y0+12)]+[[26,X0+x,Y0+5,648] for x in range(5,11)]+[[26,X0+x,Y0+8,648] for x in (2,3,4,5,10,11,12,13)]
R['reg'][ROOM]=NAME; json.dump(R,open(D+'rooms.json','w'))
# ---------------------------------------------------------------- front (48x44), egg, moving egg, cracked egg (32x40 each), nest (64x40)
im=Im(256,64); box,frame,text=paint(im)
frame(1,0,46,12,'2c7868','5cb8a0'); text('NEST',17,3,'fff4dc'); egg(im,8,7,3.4); egg(im,42,7,3.4,'ffd65a','fff4dc','ff8ab8'); box(0,13,47,14,K)
for n in range(8): box(n*6,14,n*6+5,20+(n%2),'5cb8a0' if n%2 else 'fff4dc')
box(0,22,47,22,K)
egg(im,64,24,12); egg(im,96,24,12); egg(im,128,24,12)
for c in (96,128): # a crack that grows
    for x in range(-9 if c>100 else -5,10 if c>100 else 3): im.set(c+x,22+(abs(x)%4 if abs(x)%4<3 else 1),hx(K)); im.set(c+x,23+(abs(x)%4 if abs(x)%4<3 else 1),hx(K))
nest(im,182,24,26)
png(D+'T_PocketDaycare.png',256,64,im.p); print('daycare',len(R['spots']),here)

"""Hokage San: the stairs on floors 1 and 2 stand in the middle of the back wall, behind the challenger.
Repaints rooms 10 and 11 of T_PocketInside, moves the stair spots in heights.json and writes T_PocketStairGate.png. Safe to run again."""
import json,os,shutil,subprocess
from pocket_rooms import png,hx
class Pic:
    def __init__(s,f): s.b=bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
    def set(s,x,y,c): i=(y*1024+x)*4; s.b[i:i+4]=bytes((*c[:3],255))
    def get(s,x,y): i=(y*1024+x)*4; return tuple(s.b[i:i+4])
for f in ('T_PocketInside.png','heights.json'):
    b=f'pocket/{f}'.replace('.','_before_stairs.')
    if not os.path.exists(b): shutil.copy(f'pocket/{f}',b)
im=Pic('pocket/T_PocketInside_before_stairs.png')
def bx(x0,y0,x1,y1,k):
    for y in range(y0,y1):
        for x in range(x0,x1): im.set(x,y,hx(k))
for r in (10,11):
    X,Y=r%4*256,r//4*192
    # the old corner goes back to wall, floor and a clear pillar
    for y in range(34,64):
        for x in range(192,240):
            im.set(X+x,Y+y,im.get(X+x-46,Y+y) if y<42 else im.get(x,576+y))
    # an opening in the back wall with wide steps going up into the dark
    bx(X+100,Y+4,X+156,Y+64,'241c3c'); bx(X+108,Y+8,X+148,Y+64,'15102a')
    for i in range(8):                                   # lowest step is widest and brightest
        y=Y+58-i*6; a=X+109+i; b=X+147-i; c=('e8b888','dcaa7a','cc986a','b8865c','a0744e','846044','684c3c','4c3a34')[i]; d=('a87848','9c6e42','8e643c','7e5834','6a4a2e','563e2a','443226','342820')[i]
        bx(a,y,b,y+2,c); bx(a,y+2,b,y+6,d)
    for x in (101,148):                                  # red posts with gold caps
        bx(X+x,Y+12,X+x+7,Y+63,'b83c48'); bx(X+x,Y+12,X+x+2,Y+63,'e0606a'); bx(X+x-1,Y+9,X+x+8,Y+13,'ffc040'); bx(X+x-1,Y+60,X+x+8,Y+64,'7a2434')
    bx(X+98,Y+4,X+158,Y+10,'241c3c'); bx(X+99,Y+5,X+157,Y+9,'b83c48'); bx(X+99,Y+5,X+157,Y+6,'ff8a7a')
    for x in range(108,148):                             # soft shadow on the floor
        for y in (64,65): p=im.get(X+x,Y+y); im.set(X+x,Y+y,tuple(int(v*.72) for v in p[:3]))
png('pocket/T_PocketInside.png',1024,768,bytes(im.b))
# the closed gate: gold bars and a big lock, 64x64
g=[[(0,0,0,0)]*64 for _ in range(64)]
def gb(x0,y0,x1,y1,k):
    for y in range(y0,y1):
        for x in range(x0,x1): g[y][x]=(*hx(k)[:3],255)
for x in range(12,52,6): gb(x,18,x+4,62,'241c3c'); gb(x+1,18,x+3,61,'d8a038'); gb(x+1,18,x+2,61,'ffe08a'); gb(x,15,x+4,18,'241c3c'); gb(x+1,16,x+3,18,'ffe08a')
for y in (24,52): gb(12,y,52,y+5,'241c3c'); gb(12,y+1,52,y+4,'d8a038'); gb(12,y+1,52,y+2,'ffe08a')
gb(24,33,40,49,'241c3c'); gb(25,34,39,48,'b83c48'); gb(25,34,39,36,'ff8a7a'); gb(30,38,34,42,'fff4d8'); gb(31,42,33,45,'fff4d8')
png('pocket/T_PocketStairGate.png',64,64,bytes(v for row in g for p in row for v in p))
# tiles and spots
H=json.load(open('pocket/heights_before_stairs.json')); s=[list(H['s3'][i:i+64]) for i in range(0,3072,64)]; mv={}
for r in (10,11):
    X,Y=r%4*16,r//4*12
    for x in (12,13): s[Y+3][X+x]='.'
    for x in (6,9): s[Y+3][X+x]='#'
    for x in (7,8): s[Y+3][X+x]='@'
    mv[X+12]=X+7; mv[X+13]=X+8
H['s3']=''.join(map(''.join,s)); D=H['D']
for i,(k,n) in enumerate(zip(D['SKey'],D['SId'])):
    if n in(20,21) and k//4096==3: D['SKey'][i]=k-k%64+mv[k%64]
for t in H['spots']:
    if t[0]==3 and t[2]==27 and t[1] in mv: t[1]=mv[t[1]]
json.dump(H,open('pocket/heights.json','w'))
for y in range(24,36): print(H['s3'][y*64+32:y*64+64])

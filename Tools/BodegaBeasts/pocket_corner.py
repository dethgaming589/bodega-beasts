"""Turns one Springhollow home and one Lotus Heights home into family-run item shops, copying the item shop room.
Runs after pocket_rooms.py and pocket_magic.py; safe to run again."""
import json,subprocess
from pocket_rooms import png,D
def load(f): return bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',D+f,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
R=json.load(open(D+'rooms.json')); W=1024*4
SRC=26 # Drumhollow's item shop
def at(i): return 26+i//16,i%4*16,i%16//4*12
a0,x0,y0=at(SRC); src=load('T_PocketRooms%d.png'%(a0-26)); g0=[R['sol'][a0-26][(y0+y)*64+x0:(y0+y)*64+x0+16] for y in range(12)]
for i,old,name,staff,row,line in ((1,'Carter Family Home',"Carter's Corner",52,59,'The Carters sold lemonade first. Then wraps. Then they needed a sign.'),
                                  (96,'Nolan Family Home',"Nolan's Nook",65,70,'I came in for tea in spring. I like the stool, so I stayed.')):
    assert R['reg'][i] in (old,name); a,X,Y=at(i)
    dst=load('T_PocketRooms%d.png'%(a-26))
    for y in range(192): p=(y0*16+y)*W+x0*64; q=(Y*16+y)*W+X*64; dst[q:q+1024]=src[p:p+1024]
    png(D+'T_PocketRooms%d.png'%(a-26),1024,768,dst)
    s=[list(R['sol'][a-26][y*64:y*64+64]) for y in range(48)]
    for y in range(12): s[Y+y][X:X+16]=list(g0[y])
    for x,y in ((6,6),(9,7)): s[Y+y][X+x]='.'
    R['sol'][a-26]=''.join(''.join(l) for l in s)
    here=[k for k,p in enumerate(R['people']) if p[0]==a and X<=p[1]<X+16 and Y<=p[2]<Y+12]; assert len(here)==2,here
    R['people'][here[0]]=[a,X+8,Y+4,staff,'',0,0]; R['people'][here[1]]=[a,X+2,Y+9,row,line,1,0]
    R['spots']=[q for q in R['spots'] if not(q[0]==a and X<=q[1]<X+16 and Y<=q[2]<Y+12)]+[[a,X+x,Y+5,620] for x in range(5,11)]
    R['reg'][i]=name
R['items']=R['items'][:10]+[[0,39,39],[2,55,20]]
json.dump(R,open(D+'rooms.json','w')); print('corner shops',len(R['people']),len(R['spots']),R['items'][10:])

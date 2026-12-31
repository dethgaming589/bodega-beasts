"""Dot's Bodega: room 7 of the interiors sheet, the shop cat, and the new shop sign."""
import json,random,subprocess
_h=open('pocket_heights.py').read(); exec(_h[:_h.index('# =============================================================== Lotus Heights')])
def loadpng(n):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i','pocket/%s_before_bodega.png'%n,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    return bytearray(raw)
def savepng(n,b):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1024x768','-i','-','pocket/%s.png'%n],input=bytes(b),check=True)
class Pic:
    def __init__(s,n): s.b=loadpng(n)
    def set(s,x,y,c):
        x,y=int(x),int(y)
        if 0<=x<1024 and 0<=y<768: i=(y*1024+x)*4; s.b[i:i+4]=bytes((*c[:3],255))
    def get(s,x,y): i=(int(y)*1024+int(x))*4; return tuple(s.b[i:i+4])
im=Pic('T_PocketInside'); box,frame,text=paint(im); X,Y=768,192; R=random.Random(9)
bx=lambda a,b,c,d,k:box(X+a,Y+b,X+c,Y+d,k); fr=lambda a,b,c,d,k,l=None:frame(X+a,Y+b,X+c,Y+d,k,l); tx=lambda s,a,b,k:text(s,X+a,Y+b,k)
def sh(a,b,c,d):
    for y in range(b,d):
        for x in range(a,c):
            p=im.get(X+x,Y+y); im.set(X+x,Y+y,tuple(int(v*.72) for v in p[:3]))
G=['#'*16]*3+['#'+'.'*14+'#']*8+['#'*7+'>>'+'#'*7]; G=[list(r) for r in G]; SP=[]
def put(x,y,i=None):
    G[y][x]='#'
    if i is not None: SP.append((48+x,12+y,i))
CAN=('e0503c','f0b040','5ab060','4a8ae0','c86ac0','f4ecdc','ff8a3c','40b0b8')
def goods(a,b,c,h):                                  # a packed row of boxes, bags and cans
    x=a
    while x<c-3:
        w=R.choice((4,5,6)); t=R.randint(0,3); k=R.choice(CAN); bx(x,b+t,min(x+w,c),b+h,k); bx(x,b+t,min(x+w,c),b+t+1,'fff6e0'); bx(x+1,b+t+3,min(x+w-1,c),b+t+5,R.choice(CAN)); x+=w+1
# shell: yellow walls, red trim, worn two-tone tiles
for y in range(192):
    for x in range(256):
        if y<48: k='241c3c' if y in(0,47) else 'c8402f' if y>=42 else 'f4c84e'
        else:
            k='e9e0ca' if (x//16+y//16)%2 else 'a9bfae'
            if x%16==0 or y%16==0: k='d3cbb6' if (x//16+y//16)%2 else '98ae9d'
            if y<54: k='8f9a8a'
        if x<14 or x>241 or y>178 and not 110<=x<146: k='1a1433' if x<12 or x>243 or y>180 else '241c3c'
        im.set(X+x,Y+y,hx(k))
fr(112,176,144,192,'2f8050','5ab060'); tx('HEY',119,180,'fff6e0')
# behind the counter: stocked shelves, menu board
for y in (3,22): fr(18,y,82,y+18,'5e3a28'); goods(20,y+2,80,14); bx(19,y+16,81,y+17,'c08a58')
fr(86,3,146,40,'2a2440','4a4070'); tx('BODEGA',98,7,'ff5ab4')
for i,(a,k) in enumerate((('HOT EATS','4cf07a'),('COLD POP','ffd65a'))): tx(a,92,18+i*10,k)
# drink fridges
fr(158,1,240,64,'3a4a6a','8ad8f0')
for i in range(5):
    a=161+i*16; fr(a,6,a+15,60,'c8f0fa','ffffff')
    for y in (10,22,34,46):
        for j in range(3): k=R.choice(CAN); bx(a+2+j*4,y+3,a+5+j*4,y+10,k); bx(a+3+j*4,y+1,a+4+j*4,y+3,k)
        bx(a+1,y+10,a+14,y+11,'7aa8c0')
    bx(a+12,26,a+13,38,'3a4a6a')
sh(158,64,240,68)
for x in range(10,15): put(x,3,35)
# deli counter, with a flap on the side
fr(96,46,112,96,'8a5a3c','c08a58'); fr(16,76,112,96,'c8402f','ffd65a'); bx(17,79,111,81,'f4ecdc')
for i in range(6): bx(18+i*16,82,26+i*16,95,'f4ecdc')
fr(20,66,66,90,'bfe8f4','ffffff')
for i in range(6): bx(23+i*7,80,29+i*7,85,'d8a050'); bx(23+i*7,82,29+i*7,83,('5ab060','ffd65a','e0503c')[i%3])
bx(21,87,65,89,'8a9ab0'); fr(80,60,98,78,'4a4460','8a80b0'); bx(83,63,95,67,'4cf07a'); [bx(83+i*4,70+j*3,85+i*4,72+j*3,'f4ecdc') for i in range(3) for j in range(2)]
sh(16,96,112,100)
for x in range(1,7): put(x,5,34)
for x,y in ((6,3),(6,4)): put(x,y)
# snack aisles
for y in (6,9):
    q=y*16; fr(144,q-14,224,q+15,'5a6a80','a8b8c8')
    for r in (0,1): goods(147,q-11+r*12,222,10); bx(145,q-1+r*12,223,q+r*12,'e8d890')
    sh(144,q+15,224,q+18)
    for x in range(9,14): put(x,y,36)
# fruit crates, the cat's milk crate, an arcade cabinet that has seen better days
fr(80,140,112,160,'b8733a','e0a860'); [bx(82+i*5,138+(i%2)*2,86+i*5,143+(i%2)*2,('ff9a3c','ffd65a')[i//3]) for i in range(6)]; bx(81,150,111,151,'7a4a28'); sh(80,160,112,163); put(5,9); put(6,9)
fr(30,130,50,146,'4a8ae0','8ab8ff'); [bx(33+i*5,136,36+i*5,142,'2a4a90') for i in range(3)]; sh(30,146,50,149); put(2,8,37)
fr(222,112,240,160,'6a3a9a','ff5ab4'); fr(224,120,238,134,'101828'); bx(227,124,230,127,'4cf07a'); bx(232,128,235,131,'ff5ab4'); bx(223,137,239,141,'2a2440'); bx(226,136,228,139,'ffd65a'); bx(232,137,234,139,'e0503c'); sh(222,160,240,163); put(14,9,38); put(14,8)
# shop cat: 24x24 frames; sitting, tail up, blinking
O,D,L,W_c,N='e8943c','b8642a','ffc070','fff2dc','241c3c'
def cat(f):
    a,b=f*24,384; B=lambda x0,y0,x1,y1,c:box(a+x0,b+y0,a+x1,b+y1,c); F_=lambda x0,y0,x1,y1,c,l=None:frame(a+x0,b+y0,a+x1,b+y1,c,l)
    if f==1: F_(17,7,21,18,O); B(18,8,20,10,W_c)
    else: F_(15,16,23,20,O); B(20,17,22,19,W_c)
    F_(6,10,18,23,O); B(7,14,9,16,D); B(15,14,17,16,D); B(10,15,14,22,W_c)
    F_(4,1,8,6,O); F_(14,1,18,6,O); F_(4,3,18,14,O,L); B(5,4,17,6,O); B(6,3,7,5,'ff9cb8'); B(15,3,16,5,'ff9cb8'); B(10,4,12,7,D)
    if f==2: B(6,9,9,10,N); B(13,9,16,10,N)
    else: B(7,8,9,11,N); B(13,8,15,11,N); B(7,8,8,9,'ffffff'); B(13,8,14,9,'ffffff')
    B(9,11,13,13,W_c); B(10,11,12,12,'ff7a9a'); B(8,21,11,23,W_c); B(13,21,16,23,W_c); B(9,14,13,15,'4cf07a')
for f in range(3): cat(f)
ci=Pic('T_PocketCity'); bg=ci.get(598,125); ink=max((ci.get(x,y) for x in range(600,680) for y in range(125,133)),key=lambda p:sum(p[:3]))
for y in range(125,134):
    for x in range(598,682): ci.set(x,y,bg)
paint(ci)[2]("DOT'S BODEGA",603,125,'%02x%02x%02x'%ink[:3]); savepng('T_PocketCity',ci.b)
savepng('T_PocketInside',im.b); json.dump(dict(grid=[''.join(r) for r in G],spots=SP),open('pocket/bodega.json','w')); print('\n'.join(''.join(r) for r in G))

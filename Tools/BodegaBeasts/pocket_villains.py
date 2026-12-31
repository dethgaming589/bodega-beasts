"""Headquarters for Goldspire Holdings and the Bureau of Quiet Streets: rooms 8, 9 and 15, two buildings in Lanternport, two battle backdrops."""
import json,random,subprocess
from concurrent.futures import ProcessPoolExecutor
_h=open('pocket_heights.py').read(); exec(_h[:_h.index('# =============================================================== Lotus Heights')])
class Pic:
    def __init__(s,n,w=1024,h=768,h2=None):
        s.w,s.h=w,h2 or h; s.b=bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i','pocket/%s_before_villains.png'%n,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout); s.n=n; assert len(s.b)==w*h*4
        s.b+=bytes(w*(s.h-h)*4)
    def set(s,x,y,c):
        x,y=int(x),int(y)
        if 0<=x<s.w and 0<=y<s.h: i=(y*s.w+x)*4; s.b[i:i+4]=bytes((*c[:3],255))
    def get(s,x,y): i=(int(y)*s.w+int(x))*4; return tuple(s.b[i:i+4])
    def save(s): subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','%dx%d'%(s.w,s.h),'-i','-','pocket/%s.png'%s.n],input=bytes(s.b),check=True)
def rooms():
    im=Pic('T_PocketInside'); box,frame,text=paint(im); G={}; SP=[]
    def room(r,wall,trim,fa,fb,line):
        X,Y=(r%4)*256,(r//4)*192; g=[list('#'*16)]*3; g=[list('#'*16) for _ in range(3)]+[list('#'+'.'*14+'#') for _ in range(8)]+[list('#######>>#######')]; G[r]=g
        for y in range(192):
            for x in range(256):
                if y<48: k='241c3c' if y in(0,47) else trim if y>=42 else wall
                else:
                    k=fa if (x//16+y//16)%2 else fb
                    if x%16==0 or y%16==0: k=line
                if x<14 or x>241 or (y>178 and not 110<=x<146): k='1a1433' if x<12 or x>243 or y>180 else '241c3c'
                im.set(X+x,Y+y,hx(k))
        bx=lambda a,b,c,d,k:box(X+a,Y+b,X+c,Y+d,k); fr=lambda a,b,c,d,k,l=None:frame(X+a,Y+b,X+c,Y+d,k,l); tx=lambda s,a,b,k:text(s,X+a,Y+b,k)
        def sh(a,b,c,d):
            for y in range(b,d):
                for x in range(a,c): im.set(X+x,Y+y,tuple(int(v*.7) for v in im.get(X+x,Y+y)[:3]))
        def put(x,y,i=None):
            g[y][x]='#'
            if i is not None: SP.append(((r%4)*16+x,(r//4)*12+y,i))
        return bx,fr,tx,sh,put
    def cage(bx,fr,sh,put,x,y,k,i):               # a caught beast behind bars
        a,b=x*16,y*16-10; fr(a,b,a+32,b+26,'2a2a40','8a92a8'); bx(a+9,b+11,a+23,b+22,k); bx(a+11,b+7,a+14,b+12,k); bx(a+18,b+7,a+21,b+12,k); bx(a+12,b+14,a+14,b+17,'fff6e0'); bx(a+18,b+14,a+20,b+17,'fff6e0'); bx(a+13,b+15,a+14,b+17,'1a1433'); bx(a+18,b+15,a+19,b+17,'1a1433')
        for q in range(4,31,5): bx(a+q,b+3,a+q+1,b+25,'aab4cc')
        sh(a,b+26,a+32,b+29); put(x,y,i); put(x+1,y,i)
    # 8: Goldspire Tower
    bx,fr,tx,sh,put=room(8,'2c3252','d8a83a','e8e2d2','cfc8b8','bdb5a4')
    for a in (22,58,166,202): fr(a,5,a+32,38,'8fd4ec','c8ecf8'); bx(a+4,20,a+10,37,'5a6a9a'); bx(a+13,14,a+20,37,'4a5a8a'); bx(a+23,24,a+29,37,'5a6a9a')
    fr(96,4,160,36,'1a1c34','d8a83a'); tx('GOLDSPIRE',101,9,'ffd65a'); bx(125,20,131,33,'ffd65a'); bx(127,18,129,20,'fff0b0'); bx(121,26,135,33,'d8a83a')
    bx(112,48,144,178,'8a2a3e'); bx(114,48,116,178,'d8a83a'); bx(140,48,142,178,'d8a83a')
    fr(88,52,168,76,'5e3a28','a8703c'); bx(90,64,166,66,'d8a83a'); fr(98,54,112,62,'c8f0fa'); fr(146,55,158,61,'f4ecdc'); sh(88,76,168,80)
    for x in range(5,11): put(x,4) if x not in(7,8) else None
    for x in (5,6,9,10): put(x,3)
    put(7,3); put(8,3); put(7,4); put(8,4)
    fr(208,46,240,82,'8a92a8','c8d0e0'); bx(223,49,225,80,'3a3f58'); fr(214,38,234,45,'1a1c34'); bx(217,40,220,43,'4cf07a'); bx(228,40,231,43,'e0503c'); put(13,3); put(14,3); put(13,4,433); put(14,4,433)
    cage(bx,fr,sh,put,2,8,'5ac08a',430); cage(bx,fr,sh,put,12,8,'e8943c',430)
    for a in (18,): fr(a,56,a+12,70,'c8402f','e8705c'); bx(a+2,46,a+10,58,'3f9a5a'); put(1,4)
    # 9: the Bureau annex
    bx,fr,tx,sh,put=room(9,'6a7d78','2f4a42','b8c0bc','a4aeaa','98a29e')
    fr(84,4,172,36,'24443a','e8c050'); tx('QUIET STREETS',89,9,'f4e4b0'); bx(122,20,134,33,'e8c050'); bx(125,22,131,30,'24443a'); bx(127,24,129,28,'e8c050')
    for a in (20,52,180,212): fr(a,6,a+26,40,'4a5a58','7a8c88'); [bx(a+3,9+q*8,a+23,14+q*8,'8a9c98') or bx(a+11,11+q*8,a+15,12+q*8,'24302c') for q in range(4)]
    fr(80,52,176,76,'4a5650','8a9a90'); [fr(84+q*18,48+q%2*3,97+q*18,60,'f4ecdc') for q in range(5)]; sh(80,76,176,80)
    for x in range(5,11): put(x,3); put(x,4)
    for y in (5,8):
        cage(bx,fr,sh,put,2,y,('c86ac0','4a8ae0')[y//8],431); cage(bx,fr,sh,put,12,y,('f0b040','5ab060')[y//8],431)
    for y in range(84,178,12): bx(110,y,112,y+7,'e8c050'); bx(144,y,146,y+7,'e8c050')
    # 15: the vault under the tower
    bx,fr,tx,sh,put=room(15,'221a3a','ff5ab4','3a3358','322b4e','282242')
    fr(92,3,164,40,'4a4a68','9a9ac0'); fr(112,5,144,37,'8a8ab0','c8c8e8'); bx(126,8,130,34,'4a4a68'); bx(115,19,141,23,'4a4a68'); bx(124,17,132,25,'ffd65a')
    for a,n,k in ((18,'GOLDSPIRE','ffd65a'),(176,'BUREAU','7af0b0')): fr(a,8,a+62,34,'14101f',k); tx(n,a+5,13,k); [bx(a+6+q*9,30-(q*5+a)%9,a+12+q*9,31,k) for q in range(6)]
    for x in (2,3,12,13):
        for y in (4,7): a,b=x*16,y*16; fr(a,b-6,a+16,b+14,'8a5a2a','d8a83a'); bx(a+3,b-2,a+13,b+2,'ffd65a'); bx(a+3,b+5,a+13,b+9,'ffd65a'); sh(a,b+14,a+16,b+17); put(x,y,432)
    bx(96,100,160,102,'ff5ab4'); bx(96,154,160,156,'ff5ab4'); bx(96,100,98,156,'ff5ab4'); bx(158,100,160,156,'ff5ab4')
    im.save(); json.dump(dict(grid={r:[''.join(q) for q in g] for r,g in G.items()},spots=SP),open('pocket/villains.json','w')); return 'rooms'
def city(sfx):
    im=Pic('T_PocketCity'+sfx); ov=Pic('T_PocketCityOver'+sfx); box,frame,text=paint(im); snow=sfx=='_Wi'
    def clear(x0,y0,x1,y1):
        for y in range(y0,y1):
            for x in range(x0,x1): i=(y*1024+x)*4; ov.b[i:i+4]=b'\0\0\0\0'
    # Goldspire Tower: tiles 22-26, black glass and gold
    a,b=353,64; clear(a,b,428,177); frame(a,b+10,a+76,177,'232a4a','3a4470'); frame(a+18,b,a+58,b+14,'d8a83a','ffe08a'); box(a+34,b-14,a+38,b+2,'241c3c'); box(a+35,b-13,a+37,b,'d8a83a'); 
    for q in range(4):
        for x in range(6): p=a+6+x*11; frame(p,b+18+q*14,p+9,b+29+q*14,('8fd4ec','4f8cb4','ffe49a')[(q*5+x*3)%7//3],None)
    frame(a+4,b+75,a+72,b+87,'14162a','d8a83a'); text('GOLDSPIRE',a+11,b+78,'ffd65a')
    frame(a+24,b+90,a+52,177,'14162a','d8a83a'); box(a+27,b+94,a+37,176,'4f8cb4'); box(a+39,b+94,a+49,176,'4f8cb4'); box(a+28,b+95,a+31,176,'8fd4ec'); box(a+40,b+95,a+43,176,'8fd4ec')
    for p in (a+6,a+56): frame(p,b+92,p+14,b+110,'ffe49a','fff0b0')
    for y in range(177,180):
        for x in range(a+2,a+78): im.set(x,y,tuple(int(v*.8) for v in im.get(x,y)[:3]))
    # Bureau of Quiet Streets: tiles 54-60, columns and green doors
    a,b=865,464; clear(a,b-8,a+110,561); frame(a,b+14,a+110,560,'b9b6a6','d8d5c6'); frame(a-0,b+8,a+110,b+18,'8d8a7c','c8c5b6')
    for q in range(9): box(a+31+q*3 if q<9 else 0,b+8-q,a+80-q*3,b+9-q,'a5a294')
    frame(a+6,b+21,a+104,b+34,'24443a','3a6658'); text('QUIET STREETS',a+17,b+24,'f4e4b0')
    for q in range(6): p=a+7+q*17+(q>2)*4; frame(p,b+37,p+7,558,'e4e1d2','ffffff'); box(p-1,554,p+8,558,'c8c5b6')
    for q in (0,1,4,5): p=a+16+(q if q<2 else q-1)*17+(q>2)*7; 
    for p in (a+16,a+33,a+71,a+88): frame(p,b+44,p+7,b+62,'4f8cb4','8fd4ec')
    frame(a+43,b+44,a+69,560,'24443a','3a6658'); box(a+55,b+46,a+57,559,'16302a'); box(a+51,b+68,a+53,b+72,'e8c050'); box(a+59,b+68,a+61,b+72,'e8c050'); frame(a+50,b+38,a+62,b+44,'e8c050','fff0b0')
    if snow: box(354,75,372,78,'f4f8ff'); box(411,75,428,78,'f4f8ff'); box(372,65,410,68,'f4f8ff'); box(866,473,974,476,'f4f8ff')
    im.save(); ov.save(); return 'city'+sfx
def arena(sfx):
    im=Pic('T_PocketArenas10'+sfx,768,1080,1296)
    src=lambda x,y:im.get(x,6*0+648+y)              # pads come from the stadium backdrop: same place, new colors
    for j,(wall,fa,fb,pa,pb,rim) in enumerate((('2c3252','e0d9c8','cdc5b2','f4eedd','e6dcc2','d8a83a'),('6a7d78','a9b3ae','99a49f','c9d2cd','b8c3bd','2f6a56'))):
        X,Y=j*384,1080; box=lambda a,b,c,d,k:[im.set(X+x,Y+y,hx(k)) for y in range(int(b),int(d)) for x in range(int(a),int(c))]
        for y in range(216):
            for x in range(384):
                if y<92: k=wall
                else:
                    d=(y-88)/128; u=(x-192)/(.35+d*1.1); v=60/(d+.18); k=fa if (int(u//34)+int(v//26))%2 else fb
                im.set(X+x,Y+y,hx(k))
        box(0,86,384,92,rim); box(0,92,384,94,'241c3c')
        for q in range(8):
            a=6+q*48
            if j==0:
                box(a,12,a+36,78,'241c3c'); box(a+1,13,a+35,77,'f0906a'); box(a+1,40,a+35,77,'c86a7a')
                for m in range(4): t=44+(q*7+m*11)%22; box(a+3+m*8,t,a+9+m*8,77,'4a3a6a'); box(a+5+m*8,t+4,a+7+m*8,t+6,'ffe49a')
            else:
                box(a,14,a+36,82,'2f4a42'); box(a+1,15,a+35,81,'22302c')
                if q%2: box(a+11,54,a+26,74,('c86ac0','f0b040','4a8ae0','5ab060')[q//2]); box(a+14,60,a+17,64,'fff6e0'); box(a+20,60,a+23,64,'fff6e0')
                for m in range(5): box(a+4+m*7,15,a+6+m*7,81,'aab4cc')
        box(0,0,384,6,'1a1433'); box(0,6,384,8,rim)
        for cx,cy,rx,ry in ((262,118,86,16),(100,154,92,18)):
            for y in range(cy-ry-2,cy+ry+3):
                for x in range(cx-rx-3,cx+rx+4):
                    e=((x-cx)/rx)**2+((y-cy)/ry)**2
                    if e<=1.04 and 0<=x<384: im.set(X+x,Y+y,hx('241c3c' if e>1 else rim if e>.9 else pa if e<.55 else pb))
    im.save(); return 'arena'+sfx
def go(a): return a[0](*a[1:])
if __name__=='__main__':
    with ProcessPoolExecutor(9) as e: print(list(e.map(go,[(rooms,)]+[(f,q) for f in(city,arena) for q in('','_Sp','_Au','_Wi')])))
    import pocket_seasons; print(pocket_seasons.glow(('City','CityOver','1')))

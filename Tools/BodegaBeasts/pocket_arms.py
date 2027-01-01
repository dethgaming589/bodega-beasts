"""Original side-on weapon sprites for Wildspark Pocket: 8x3 cells of 48x32, all pointing right.
Guns: main grip at (17,20), fore grip at (31,19). Blades: grip at (15,25)."""
import subprocess,math,zlib,struct
W,H=384,256; P={}
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def mix(c,d,t): return tuple(int(a+(b-a)*t) for a,b in zip(c,d))
INK=(20,15,32)
class Cell:
    def __init__(s): s.p={}
    def put(s,x,y,c):
        if 0<=x<48 and 0<y<31: s.p[x,y]=c
    def shape(s,pts,col):            # shaded like hand-placed pixels: light on the top edge, shade on the bottom edge
        c=hx(col); L=mix(c,(255,246,214),.45); D=mix(c,(34,20,60),.42); S=set(pts)
        for x,y in S:
            up=(x,y-1) in S; dn=(x,y+1) in S; s.put(x,y,L if not up and dn else D if not dn and up else c)
        for x,y in S:                # dark seam where a part meets the one behind it
            for dx,dy in((0,1),(-1,0),(1,0)):
                q=(x+dx,y+dy)
                if q not in S and q in s.p: s.p[q]=mix(s.p[q],INK,.45)
    def r(s,x0,y0,x1,y1,col): s.shape([(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)],col)
    def poly(s,v,col):
        q=[]
        for y in range(32):
            for x in range(48):
                a=False;j=len(v)-1
                for i in range(len(v)):
                    (xi,yi),(xj,yj)=v[i],v[j]
                    if (yi>y+.5)!=(yj>y+.5) and x+.5<(xj-xi)*(y+.5-yi)/(yj-yi)+xi: a=not a
                    j=i
                if a: q.append((x,y))
        s.shape(q,col)
    def c(s,cx,cy,rad,col): s.shape([(x,y) for x in range(48) for y in range(32) if (x-cx)**2+(y-cy)**2<=rad*rad+.3],col)
    def dot(s,col,*pts):
        for x,y in pts: s.put(x,y,hx(col))
    def out(s,i):
        q=dict(s.p)
        for (x,y) in s.p:
            for dx,dy in((0,1),(0,-1),(1,0),(-1,0)):
                k=(x+dx,y+dy)
                if k not in s.p and 0<=k[0]<48 and 0<=k[1]<32: q[k]=INK
        for (x,y),c in q.items(): P[i%8*48+x,i//8*32+y]=c
M,DM,LM,WD,DW,BR,BK='7c8498','4c5266','b4bccc','a8683a','74422c','e0a848','383648'
def grip(g,col=DW): g.poly([(15,18),(20,18),(19,26),(14,26)],col)
def guard(g): g.dot('4c5266',(20,20),(21,22),(22,22),(23,21),(23,20)); g.dot('b4bccc',(21,20))
def stock(g,col=WD,y=16): g.poly([(1,y+1),(13,y-1),(17,y),(17,y+4),(12,y+4),(4,y+9),(1,y+9)],col); g.r(1,y+1,2,y+8,DM)
def sight(g,x=36,y=12): g.r(x,y,x+1,y+1,DM)
G={}
def gun(i):
    def d(f): c=Cell(); f(c); G[i]=c; return f
    return d
@gun(6)
def _(g): # Pocket Popper: snub party pistol
    grip(g,'d85a4a'); guard(g); g.r(14,14,33,18,M); g.r(24,14,33,16,LM); g.c(21,17,3,'e0a848'); g.dot(BK,(20,17),(22,17),(21,15),(21,19)); g.r(33,14,34,17,DM); g.r(14,12,15,13,DM)
@gun(7)
def _(g): # Boombox Blaster
    grip(g); guard(g); g.r(10,9,36,19,'5a54a8'); g.r(12,7,34,8,DM); g.c(16,14,4,BK); g.c(16,14,2,'5ae0ea'); g.c(29,14,4,BK); g.c(29,14,2,'ff7ac8'); g.r(21,11,24,13,'ffe07a'); g.r(36,12,44,16,M); g.r(44,11,46,17,'ff7ac8'); g.r(28,18,34,20,DM)
@gun(8)
def _(g): # Shardshot Rifle: crystal lever gun
    stock(g); grip(g,WD); guard(g); g.r(14,13,26,18,BR); g.r(26,14,45,15,M); g.r(26,17,40,18,WD); g.poly([(17,12),(21,5),(24,12)],'7af0e0'); g.poly([(22,12),(25,8),(27,12)],'4cc4d4'); sight(g,42)
@gun(9)
def _(g): # Quake Cannon: shoulder launcher
    grip(g); guard(g); g.r(3,9,38,17,'5c7a4c'); g.r(38,7,46,19,'4a6340'); g.r(45,9,46,17,BK); g.r(1,8,4,18,DM); g.r(10,9,11,17,'e8d25a'); g.r(33,9,34,17,'e8d25a'); g.r(18,5,24,8,DM); g.r(23,5,24,7,'ff6a5a'); g.r(29,18,33,22,DW)
@gun(10)
def _(g): # Piston Edge: half sword, half gun
    g.poly([(24,12),(41,12),(47,17),(24,19)],LM); g.r(26,17,41,18,'e8f0fa'); grip(g,'7a3a4a'); guard(g); g.r(12,12,26,18,DM); g.c(20,15,3,BR); g.dot(BK,(20,13),(18,15),(22,15),(20,17)); g.r(27,14,38,14,'ff9a4a')
@gun(12)
def _(g): # Corner Popper: long revolver
    grip(g,WD); guard(g); g.r(15,13,24,18,M); g.r(24,13,41,16,LM); g.r(24,17,36,17,DM); g.c(21,16,4,DM); g.dot(LM,(19,14),(23,14),(21,16),(19,18),(23,18)); g.r(39,11,40,12,DM); g.poly([(12,14),(15,12),(15,16)],DM)
@gun(13)
def _(g): # Twin Tempo: two-barrel spinner
    grip(g,BK); guard(g); g.r(12,10,30,18,'46465c'); g.r(30,11,39,12,M); g.r(30,15,39,16,M); g.r(24,19,27,28,DM); g.r(4,13,12,14,M); g.r(3,12,4,20,DM); g.r(14,12,22,13,'ff5ab4'); g.r(29,17,33,21,BK)
@gun(14)
def _(g): # Stoop Scatter: wide pump gun
    stock(g,DW); grip(g,DW); guard(g); g.r(14,13,26,18,DM); g.r(26,12,46,14,M); g.r(26,16,43,17,DM); g.r(27,15,37,19,WD)
    for x in(29,31,33,35): g.r(x,16,x,18,DW)
    g.r(18,14,22,15,'d85a4a')
@gun(15)
def _(g): # Rowhouse Rifle: long wooden rifle
    stock(g,'b4703e'); grip(g,'b4703e'); guard(g); g.r(14,16,40,18,'b4703e'); g.r(14,14,27,15,DM); g.r(27,14,47,14,M); g.r(31,14,32,18,BR); g.r(39,14,40,18,BR); g.r(22,12,23,14,LM); sight(g,45)
@gun(16)
def _(g): # Cassette Carbine
    g.r(2,14,14,16,DM); g.poly([(1,13),(6,13),(6,22),(1,20)],BK); grip(g,BK); guard(g); g.r(13,12,28,18,'565c74'); g.r(28,13,38,18,BK); g.r(38,14,46,15,M); g.r(23,19,30,26,'e8b84a'); g.r(25,21,26,22,BK); g.r(28,21,29,22,BK); g.r(15,9,26,10,DM); g.r(18,11,19,11,DM); g.r(24,11,25,11,DM); g.r(41,11,42,13,DM)
@gun(17)
def _(g): # Longshore Repeater: lever action with brass
    stock(g,'8c4a30'); grip(g,'8c4a30'); g.dot(BR,(20,21),(21,23),(22,24),(24,24),(25,23),(25,21),(25,19)); g.r(14,13,27,18,BR); g.r(27,13,46,14,DM); g.r(27,16,44,17,M); g.r(28,16,38,19,'8c4a30'); g.r(17,14,23,16,'f8d88a'); sight(g,44,11)
@gun(18)
def _(g): # Skyline Scope: long range
    g.poly([(1,15),(14,14),(17,18),(10,19),(4,24),(1,24)],'4a5a78'); grip(g,BK); guard(g); g.r(13,14,29,18,'4a5a78'); g.r(29,15,45,16,DM); g.r(44,14,47,17,BK); g.r(13,7,29,10,BK); g.r(11,6,13,11,DM); g.r(29,6,31,11,DM); g.dot('7af0ff',(31,8),(31,9)); g.r(17,11,18,13,DM); g.r(25,11,26,13,DM); g.r(37,17,37,25,M); g.r(34,25,35,26,M)
@gun(19)
def _(g): # Subwoofer Mortar
    grip(g); guard(g); g.r(6,10,28,18,'70449a'); g.poly([(28,10),(38,5),(46,3),(46,23),(38,21),(28,18)],'8c5abc'); g.r(43,5,46,21,BK); g.r(45,9,46,17,'ffb84a'); g.r(3,11,6,17,DM); g.c(14,14,3,'ffb84a'); g.c(14,14,1,BK); g.r(28,19,33,22,DW)
@gun(20)
def _(g): # Drumline Rotary
    grip(g,BK); guard(g); g.r(5,10,24,18,'8a5a3a'); g.c(10,20,6,'d84a4a'); g.c(10,20,3,'f8ead0'); g.r(24,9,28,20,DM)
    for y in(10,13,16,19): g.r(28,y,44,y+1,M if y%2 else LM)
    g.r(35,9,36,20,BR); g.r(43,9,45,20,DM); g.r(12,6,22,7,DM); g.r(12,8,13,9,DM); g.r(21,8,22,9,DM)
@gun(21)
def _(g): # Dockyard Cannon: carried ship gun
    grip(g); guard(g); g.poly([(4,8),(30,10),(42,10),(42,19),(30,19),(4,21)],'565064'); g.r(41,8,45,21,'6a647a'); g.r(44,11,45,18,BK); g.r(12,8,14,21,BR); g.r(27,9,29,20,BR); g.c(3,14,2,BR); g.r(7,5,8,8,'d8c8a0'); g.dot('ffb84a',(7,4),(8,3)); g.r(29,20,33,23,DW)
@gun(22)
def _(g): # Neon Ray
    g.poly([(8,12),(17,10),(17,18),(8,16)],'e8e4f4'); grip(g,'3a3a5a'); guard(g); g.poly([(14,9),(32,11),(32,18),(14,18)],'e8e4f4'); g.r(18,13,29,15,'4af0b0'); g.r(32,13,42,15,'5a5aa0')
    for x in(34,37,40): g.r(x,11,x,17,'4af0b0')
    g.c(44,14,2,'ff5ae0'); g.poly([(17,9),(22,4),(25,10)],'ff5ae0')
@gun(23)
def _(g): # Thunder Organ: seven pipes
    grip(g,DW); guard(g); stock(g,DW); g.r(12,11,24,19,DW)
    for k,y in enumerate((6,9,12,15,18)): g.r(22+k%2,y,(46,44,46,43,40)[k],y+1,BR)
    g.r(22,5,25,20,WD); g.r(35,5,36,20,WD); g.dot('7ad8ff',(14,13),(16,13),(18,13),(14,15),(16,15),(18,15)); g.poly([(14,10),(18,4),(19,10)],'7ad8ff')
# Melee weapons: drawn along a diagonal. u runs from the grip (15,25) to the tip, v is across it (positive = upper left)
A=.70710678
def P2(u,v): return (15.5+(u-v)*A, 25.5-(u+v)*A)
def B(g,pts,col): g.poly([P2(*p) for p in pts],col)
def disc(g,u,v,r,col): x,y=P2(u,v); g.c(int(x),int(y),r,col)
def pix(g,col,*uv):
    for p in uv: x,y=P2(*p); g.put(int(x),int(y),hx(col))
def haft(g,a,b,w=1.3,col=WD): B(g,[(a,-w),(b,-w),(b,w),(a,w)],col)
def wrapg(g,a=-7,b=3,col=DW,band=BR):
    haft(g,a,b,1.7,col)
    for u in range(a+2,b,3): pix(g,band,(u,-1),(u,0),(u,1))
    disc(g,a,0,1.5,band)
@gun(0)
def _(g): # Tin Sword: patched together from tin cans
    B(g,[(3,-3),(26,-3),(31,0),(26,3),(3,3)],'aab4c8'); B(g,[(5,-.6),(26,-.6),(27,.6),(5,.6)],'6a7490'); pix(g,'5a6480',(11,2),(18,-2),(22,2)); wrapg(g); B(g,[(2,-7),(5,-7),(5,7),(2,7)],'d8a03c')
@gun(1)
def _(g): # Harbor Cutlass: broad curved blade with a shell guard
    B(g,[(3,-2),(14,-4),(24,-3),(33,4),(24,4),(14,2.5),(3,3)],'8cc4dc'); B(g,[(6,1),(15,.5),(25,2),(30,3.4),(24,3.6),(14,2)],'d8f4fc'); wrapg(g,col='27406e'); B(g,[(-4,-6),(3,-6),(5,-2),(5,5),(2,5),(2,-3),(-4,-4)],'e0a848')
@gun(2)
def _(g): # Comet Blade: huge slab with a burning edge
    B(g,[(5,-6),(27,-6),(33,3),(28,6),(5,6)],'6a58c8'); B(g,[(5,2),(29,2),(31,4),(28,6),(5,6)],'b8a8ff'); B(g,[(8,-3),(22,-3),(22,-1),(8,-1)],'3c3080')
    for u in(11,17,23): disc(g,u,-1,1,'ffe07a')
    wrapg(g); B(g,[(2,-6),(5,-7),(5,7),(2,6)],'ffb84a')
@gun(3)
def _(g): # Lantern Spear: a street lantern caged behind the point
    haft(g,-10,21,1.2,WD); B(g,[(19,-3),(24,-3),(24,3),(19,3)],'4a5266'); B(g,[(20,-1.6),(23,-1.6),(23,1.6),(20,1.6)],'ffd85a'); B(g,[(24,-4),(34,0),(24,4)],'d8dce8'); B(g,[(25,0),(33,0),(25,3)],'fff4d0'); pix(g,BR,(-2,0),(0,0),(8,0),(10,0)); disc(g,-10,0,1,BR)
@gun(4)
def _(g): # Petal Fan: steel ribs with pointed leaf blades
    for k,(a0,c) in enumerate(((-46,'3c9a5c'),(-28,'62c47c'),(-10,'3c9a5c'),(8,'62c47c'),(26,'3c9a5c'),(44,'62c47c'))):
        t0,t1,tm=[math.radians(a0+q) for q in(-9,9,0)]
        B(g,[(2*math.cos(tm),2*math.sin(tm)),(18*math.cos(t0),18*math.sin(t0)),(24*math.cos(tm),24*math.sin(tm)),(18*math.cos(t1),18*math.sin(t1))],c)
        for q in range(5,21,1): pix(g,'e8ffd8',(q*math.cos(tm),q*math.sin(tm)))
    disc(g,0,0,2,'f0b83c'); haft(g,-6,-1,1.5,'f0b83c')
@gun(5)
def _(g): # Drum Gauntlet: a drum strapped over an iron fist
    B(g,[(-6,-4),(5,-5),(5,5),(-6,4)],'54488c'); B(g,[(-4,-4),(-2,-4),(-2,4),(-4,4)],BR); B(g,[(5,-8),(15,-8),(15,8),(5,8)],'d8483c'); B(g,[(5,-8),(7,-8),(7,8),(5,8)],BR); B(g,[(14,-9),(17,-8),(18,0),(17,8),(14,9)],'f8ead0')
    for v in(-5,0,5): B(g,[(17,v-1.6),(22,v),(17,v+1.6)],LM)
    for v in(-6,-2,2,6): pix(g,'ffe8b0',(9,v),(11,v+1.5))
@gun(11)
def _(g): # Moonpetal Katana
    B(g,[(4,-1.6),(20,-2.4),(34,2.4),(20,1.6),(4,2)],'f088b8'); B(g,[(6,.6),(20,0),(31,2),(20,1.4),(6,1.8)],'fff0f8'); wrapg(g,-9,3,'3a2458','ff8ac0'); B(g,[(2,-4),(4,-5),(5,0),(4,5),(2,4),(1,0)],'ffd0e4'); pix(g,'ff5a9c',(3,-3),(3,3))
@gun(24)
def _(g): # Curbside Axe
    haft(g,-9,26,1.4,WD); B(g,[(16,1),(25,1),(29,10),(21,12),(13,9)],'8490a8'); B(g,[(29,10),(21,12),(13,9),(14,7.5),(21,10),(27.6,8.4)],'eef4fc'); B(g,[(17,-4),(24,-4),(24,1),(17,1)],DM); B(g,[(-9,-1.7),(-1,-1.7),(-1,1.7),(-9,1.7)],'d8483c'); pix(g,BR,(20,0),(22,0))
@gun(25)
def _(g): # Block Party Hammer: a speaker cabinet on a pole
    haft(g,-9,19,1.6,DM); B(g,[(17,-10),(29,-10),(29,10),(17,10)],'7a3ca8'); B(g,[(17,-10),(29,-10),(29,-8),(17,-8)],BR); B(g,[(17,8),(29,8),(29,10),(17,10)],BR); disc(g,23,-4,3,BK); disc(g,23,-4,1,'5ae0ea'); disc(g,23,4,3,BK); disc(g,23,4,1,'ff7ac8'); wrapg(g,-9,0,BK,'ff7ac8')
@gun(26)
def _(g): # Twin Switchbacks: a pair of folding daggers
    B(g,[(3,-6),(17,-7),(22,-4),(16,-3),(3,-3)],'b8c4d8'); B(g,[(-6,-6),(3,-6),(3,-3),(-6,-3)],'2c8c84'); B(g,[(3,3),(18,2.5),(23,6),(17,6.5),(3,6)],'d8e0ec'); B(g,[(-6,3),(3,3),(3,6),(-6,6)],'d8483c'); pix(g,BR,(2,-5),(2,4),(-4,-5),(-4,4))
@gun(27)
def _(g): # Nightshift Scythe
    haft(g,-10,27,1.3,'4a3a6a'); B(g,[(23,1),(27,1),(28,8),(24,16),(16,21),(20,14),(22,8)],'7c70c0'); B(g,[(23,2),(22,8),(20,14),(16,21),(18,13),(20,7),(21,2)],'e8e0ff'); B(g,[(22,-3),(28,-3),(28,1.6),(22,1.6)],BR); pix(g,'5af0e0',(25,-1),(25,0)); pix(g,BR,(4,0),(5,0),(-4,0))
@gun(28)
def _(g): # Hydrant Mace
    haft(g,-8,16,1.5,DM); B(g,[(14,-5),(25,-5),(28,-3),(30,0),(28,3),(25,5),(14,5)],'e04a3c'); B(g,[(13,-6),(16,-6),(16,6),(13,6)],'f4c04a'); B(g,[(18,-9),(23,-9),(23,-5),(18,-5)],'f4c04a'); B(g,[(18,5),(23,5),(23,9),(18,9)],'f4c04a'); disc(g,21,0,2,'f8ead0'); wrapg(g,-8,1,BK,LM)
@gun(29)
def _(g): # Pigeon Glaive: feathered blade
    haft(g,-10,18,1.3,'5a6a8c'); B(g,[(17,-2),(26,-4),(35,2),(27,4),(17,3)],'9cb0d0'); B(g,[(18,1),(27,2),(34,2),(27,4),(17,3)],'f0f8ff')
    for k in range(3): B(g,[(15-3*k,1),(17-3*k,1),(12-3*k,8-k),(10-3*k,7-k)],('c8d4ec','8c9cc8','c08cd8')[k])
    disc(g,17,0,2,'f0905a')
# Bows: string hand at (17,20), bow hand at (31,19)
def seg(g,a,b,w,col): 
    n=math.hypot(b[0]-a[0],b[1]-a[1]); nx,ny=-(b[1]-a[1])/n*w,(b[0]-a[0])/n*w
    g.poly([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)],col)
def line(g,a,b,col):
    n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))
    for k in range(n+1): g.put(round(a[0]+(b[0]-a[0])*k/n),round(a[1]+(b[1]-a[1])*k/n),hx(col))
def bow(g,col,tip,string='f4ecd8',head='d8e0ec',fl='ff7ac8',w=1.5,t=(25,4)):
    up=[(32,17),(34,12),(31,7),t]
    for s in(1,-1):
        q=[(x+.5,y+.5 if s>0 else 38.5-y) for x,y in up]
        q=[(x,min(y,30.5)) for x,y in q]
        for a,b in zip(q,q[1:]): seg(g,a,b,w,col)
        e=q[-1]; g.c(int(e[0]),int(e[1]),1,tip); line(g,(int(e[0]),int(e[1])),(17,19),string)
    g.r(17,19,43,19,'c89058'); g.poly([(42,16.5),(47,19.5),(42,22.5)],head); g.r(17,18,20,18,fl); g.r(16,20,19,20,fl)
@gun(30)
def _(g): bow(g,'b4703e','74422c'); g.r(31,16,33,22,'d8483c')             # Stoop Bow
@gun(31)
def _(g): # Clothesline Bow: pegs along the limbs
    bow(g,'7cc070','f4ecd8',string='ffffff',fl='5ae0ea')
    for y in(9,13,25,29): g.r(33,y,36,y+1,'f0c878')
    g.r(31,16,33,22,'4a7c50')
@gun(32)
def _(g): # Harbor Crossbow
    stock(g,'4a6a94'); grip(g,'4a6a94'); guard(g); g.r(14,15,40,18,'8c5a3a'); g.r(16,14,43,14,LM); g.poly([(42,11.5),(47,14.5),(42,17.5)],'d8e0ec')
    for s in(1,-1):
        y0=16.5; seg(g,(38,y0),(35,y0-s*7),1.5,DM); seg(g,(35,y0-s*7),(29,y0-s*11),1.4,DM); line(g,(29,int(y0-s*11)),(20,14),'f4ecd8')
    g.r(36,14,39,19,BR); g.r(30,19,33,21,'8c5a3a')
@gun(33)
def _(g): # Turntable Bow: a record for a grip
    bow(g,'46465c','ff5ab4',string='5ae0ea',fl='ffe07a'); g.c(33,19,5,BK); g.c(33,19,2,'ff5ab4'); g.dot('f8ead0',(33,19)); g.dot('70708c',(30,17),(31,16),(35,22),(36,21))
@gun(34)
def _(g): # Amber Longbow
    bow(g,'e8942c','fff0a0',string='ffe8a8',head='ffc04a',fl='e8942c',w=1.9,t=(24,2)); g.r(31,15,33,23,'74422c'); g.dot('fff6c8',(34,11),(33,8),(34,27))
@gun(35)
def _(g): # Moonrise Bow
    bow(g,'8c7ae8','fff4c0',string='c8f0ff',head='fff4c0',fl='c08cff',w=2.1,t=(24,2)); g.c(33,19,4,'fff4c0'); g.c(35,18,3,'5a48b0'); g.dot('ffffff',(33,9),(30,6),(33,29))
@gun(36)
def _(g): # Stoop Sweeper: a broom with a hidden edge
    haft(g,-10,20,1.4,WD); B(g,[(18,-4),(22,-5),(22,5),(18,4)],'d8483c'); B(g,[(22,-5),(33,-8),(35,0),(33,8),(22,5)],'f0c858')
    for v in(-5,-2,1,4): pix(g,'b88430',(27,v),(30,v*1.3),(32,v*1.4))
@gun(37)
def _(g): # Deli Cleaver
    haft(g,-7,3,1.8,'74422c'); B(g,[(3,-3),(23,-4),(25,-2),(25,9),(5,8),(3,3)],'c0ccdc'); B(g,[(4,6),(25,7),(25,9),(5,8)],'f4f8ff'); pix(g,'383648',(21,-1),(22,-1),(21,0),(22,0)); pix(g,BR,(-5,0),(-1,0))
@gun(38)
def _(g): # Double Dutch: a jump rope whip with weighted ends
    haft(g,-7,4,2,'ff5ab4'); q=[(4+k,4*math.sin(k*.42)) for k in range(26)]
    for k,(u,v) in enumerate(q): B(g,[(u,v-1.3),(u+1.6,v-1.3),(u+1.6,v+1.3),(u,v+1.3)],('5ae0ea','fff4e0')[k//3%2])
    disc(g,31,q[-1][1],3,'e0a848')
@gun(39)
def _(g): # Express Halberd: a subway sign on a pole
    haft(g,-10,30,1.3,LM); disc(g,20,5,7,'2c78d8'); disc(g,20,5,4.4,'f8f8ff'); B(g,[(18,4),(22,4),(22,6),(18,6)],'2c78d8'); B(g,[(26,-2),(36,0),(26,2)],'eef4fc'); B(g,[(15,-6),(24,-5),(24,-1),(15,-1)],'8490a8')
@gun(40)
def _(g): # Umbrella Bow
    bow(g,'7a4ad8','ffd65a',string='fff4e0',head='ffd65a',fl='5ae0ea',w=2.0,t=(23,3))
    for y in(8,12,26,30): g.r(33,y,35,y+1,'c8a8ff')
    g.r(31,16,33,22,'ff5ab4')
@gun(41)
def _(g): # Rooftop Antenna Bow
    bow(g,'b4bccc','ff5a5a',string='7af0e0',head='7af0e0',fl='ff5a5a',w=1.6,t=(23,2)); [g.r(29,y,38,y,'eef4fc') for y in(8,12,27,31)]; g.r(31,15,33,23,'383648'); g.dot('ff5a5a',(32,17),(32,21))
@gun(42)
def _(g): # Soda Popper: shaken, never stirred
    grip(g,'2c9c7c'); guard(g); g.r(13,11,33,18,'38c89c'); g.r(16,9,29,10,'f8f4ec'); g.r(33,12,43,16,'f8f4ec'); g.r(43,11,45,17,'ff6a5a'); g.c(22,14,3,'f8f4ec'); g.c(22,14,1,'ff6a5a'); g.dot('d8fff0',(15,13),(28,13),(30,15)); g.r(9,12,12,16,DM)
@gun(43)
def _(g): # Mixtape Marksman: long scope, spinning reels
    stock(g,'d8486c'); grip(g,BK); guard(g); g.r(13,13,28,18,'46465c'); g.r(28,14,46,15,LM); g.c(18,15,2,'f8ead0'); g.c(24,15,2,'f8ead0'); g.r(17,8,31,11,BK); g.r(31,8,32,11,'5ae0ea'); g.r(28,17,37,19,'d8486c')
@gun(44)
def _(g): # Arcade Zapper
    grip(g,'e8b83c'); guard(g); g.r(11,10,30,18,'4a3cc8'); g.r(14,11,22,16,'1c1838'); g.dot('6cff8c',(16,13),(17,13),(19,14),(20,12)); g.c(26,13,2,'ff4a6c'); g.poly([(30,11),(40,8),(44,14),(40,20),(30,17)],'8a7af0'); g.c(42,14,3,'6cff8c'); g.c(42,14,1,'ffffff')
@gun(45)
def _(g): # Fourth Street Firework: triple rocket rack
    grip(g,WD); guard(g); [g.r(5,y,36,y+3,c) for y,c in((6,'e84848'),(10,'f8f4ec'),(14,'3c6cd8'))]; g.r(8,5,10,18,BR); g.r(29,5,31,18,BR); [g.poly([(36,y-1),(44,y+2),(36,y+5)],c) for y,c in((6,'ffd65a'),(10,'ff7ac8'),(14,'5ae0ea'))]; g.r(29,18,33,21,WD)
@gun(46)
def _(g): # Snowball Stand: shaved ice cannon
    grip(g,'4a80c8'); guard(g); g.r(8,11,34,18,'b8e0f8'); g.r(34,9,45,19,'e8f8ff'); g.r(44,11,46,17,'4a80c8'); g.poly([(14,11),(17,3),(29,3),(32,11)],'e8f8ff'); g.dot('ff5a7a',(19,6),(20,7),(21,5)); g.dot('4cc8ff',(24,6),(26,7),(25,5)); g.dot('ffd65a',(28,8),(22,9)); g.r(29,18,33,21,'4a80c8')
@gun(47)
def _(g): # Golden Turnstile: three arms that never stop turning
    stock(g,'8a5a1c',14); grip(g,'8a5a1c'); guard(g); g.r(13,12,29,18,'f0b83c'); g.r(16,14,26,15,'fff0a0'); g.c(33,15,5,'c88a2c'); g.c(33,15,2,'fff0a0'); [g.r(36,y,46,y+2,'f8d870') for y in(9,14,19)]; g.r(45,9,46,21,'c88a2c')
# ---- 1.9.0: five blades and a bow, then five guns
@gun(48)
def _(g): # Skyline Saber: a slim blade with a row of lit windows
    B(g,[(3,-2),(22,-3),(34,2),(26,3.4),(3,3)],'5a6ab0'); B(g,[(4,1),(24,1.4),(33,2.2),(26,3.2),(4,2.8)],'c8d8ff'); [pix(g,'ffe07a',(u,-.6),(u+1,-.6)) for u in (6,10,14,18,22)]; wrapg(g,-9,3,'2c3060','5ae0ea'); B(g,[(1,-6),(4,-6),(4,6),(1,6)],'ffb84a')
@gun(49)
def _(g): # Ice Pop Mallet
    haft(g,-9,14,1.5,'e8c08a'); B(g,[(13,-8),(28,-8),(31,-5),(31,5),(28,8),(13,8)],'58c8f0'); B(g,[(13,-8),(18,-8),(18,8),(13,8)],'ff6aa0'); B(g,[(18,-8),(23,-8),(23,8),(18,8)],'f8f4ec'); B(g,[(20,4),(28,4),(29,6),(20,6)],'e0faff'); pix(g,'ffffff',(26,-4),(27,-3),(25,-5)); disc(g,-9,0,1,'c89058')
@gun(50)
def _(g): # Ember Nunchucks: two sticks, one hot chain
    B(g,[(-7,-2),(9,-2),(9,2),(-7,2)],'8c2c34'); B(g,[(7,-2.4),(10,-2.4),(10,2.4),(7,2.4)],BR)
    for k in range(7): pix(g,('ffd65a','ff9a3c')[k%2],(11+k,1.5*math.sin(k)),(11+k,1.5*math.sin(k)+1))
    B(g,[(18,-7),(33,-3),(32,1),(17,-3)],'8c2c34'); B(g,[(30,-4),(34,-3),(33,2),(29,1)],'ff9a3c'); disc(g,34,-1,2,'ffe07a'); disc(g,-7,0,2,'ff9a3c')
@gun(51)
def _(g): # Rose Thorn Rapier
    B(g,[(3,-1.2),(34,-.3),(36,0),(34,.3),(3,1.2)],'dfe8f4')
    for u,v in((9,1.6),(14,-1.8),(19,1.5),(24,-1.5)): B(g,[(u,0),(u+3,0),(u+1,v*1.7)],'4caa5c')
    wrapg(g,-8,2,'2c6a3c','8ade7a'); disc(g,3,0,4,'d83c5c'); disc(g,3,0,2,'ff8aa8'); pix(g,'fff0f4',(3,0),(4,1)); B(g,[(0,4),(3,8),(5,4)],'4caa5c'); B(g,[(0,-4),(3,-8),(5,-4)],'4caa5c')
@gun(52)
def _(g): # Kite String Bow: diamond kites at both tips
    bow(g,'e8504a','ffd65a',string='ffffff',head='5ae0ea',fl='ffd65a',w=1.7,t=(26,5))
    for y in(5,32): 
        yy=min(y,28); g.poly([(26,yy-4),(31,yy),(26,yy+4),(21,yy)],'5a8cf0'); g.dot('ffd65a',(26,yy),(25,yy),(27,yy))
    g.r(31,16,33,22,'2c4a8c')
@gun(53)
def _(g): # Bubble Blaster
    grip(g,'ff8ac0'); guard(g); g.r(12,11,32,18,'ff8ac0'); g.r(15,13,28,15,'ffd0e8'); g.c(16,8,4,'8ae0ff'); g.dot('ffffff',(15,6),(14,7)); g.r(32,13,40,16,'f8f4ec'); g.c(43,14,3,'5ac8f0'); g.c(43,14,1,'e8ffff'); g.c(38,7,2,'b8f0ff'); g.c(45,6,1,'b8f0ff')
@gun(54)
def _(g): # Sparkler Pistol
    grip(g,'3a3a5a'); guard(g); g.r(13,13,28,18,'4a4a78'); g.r(28,14,37,16,'d8dce8'); g.r(16,14,24,15,'ffb84a')
    for x,y in((40,15),(43,12),(43,18),(45,15),(40,10),(40,20),(46,10),(46,20)): g.dot('ffe07a',(x,y)); g.dot('ff7a3c',(x-1,y))
    g.c(40,15,1,'fff8d0')
@gun(55)
def _(g): # Vinyl Launcher: spins records off the top
    stock(g,'70449a'); grip(g,'70449a'); guard(g); g.r(13,14,42,18,'46465c'); g.r(42,12,45,19,'ff5ab4'); g.poly([(17,12),(22,8),(36,8),(41,12),(36,14),(22,14)],BK); g.r(26,10,32,11,'ff5ab4'); g.dot('f8ead0',(29,10)); g.dot('70708c',(21,11),(24,9),(35,9),(37,12)); g.r(28,19,33,21,'70449a')
@gun(56)
def _(g): # Comet Cannon
    grip(g,'2c2c5c'); guard(g); g.r(4,10,30,19,'3c3c84'); g.poly([(30,10),(40,7),(46,7),(46,22),(40,22),(30,19)],'5a5ac0'); g.r(44,9,46,20,'ffe08a'); g.c(14,14,4,'ffb84a'); g.c(14,14,2,'fff4c0'); g.poly([(5,11),(2,9),(3,14),(2,19),(5,18)],'ff7a3c'); g.r(20,12,28,13,'8ae0ff'); g.dot('ffffff',(22,16),(26,15),(36,11),(39,17)); g.r(29,19,33,23,'2c2c5c')
@gun(57)
def _(g): # Prism Railgun: two rails with every color between them
    stock(g,'d8dce8',14); grip(g,BK); guard(g); g.r(13,12,24,19,'d8dce8'); g.r(24,10,45,11,LM); g.r(24,18,45,19,LM)
    for k,c in enumerate(('ff5a6a','ffb84a','ffe86a','5ae08a','5ac8ff','a07aff')): g.r(25+k*3+(k>2),13,27+k*3+(k>2),16,c)
    g.poly([(15,12),(19,5),(23,12)],'b8f4ff'); g.r(33,8,35,21,DM); g.r(42,8,44,21,DM)
for i,c in G.items(): c.out(i)
def save(fn,w,h,get):
    b=b''.join(b'\0'+b''.join(bytes((*get(x,y),255)) if get(x,y) else b'\0\0\0\0' for x in range(w)) for y in range(h)); ck=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+ck(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ck(b'IDAT',zlib.compress(b,9))+ck(b'IEND',b''))
save('pocket/T_PocketArms.png',W,H,lambda x,y:P.get((x,y)))

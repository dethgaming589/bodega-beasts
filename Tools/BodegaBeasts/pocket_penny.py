"""Penny, the bodega's shop cat, on a sheet of her own: 3 frames of 24x24 (sitting, tail up, blinking)."""
import subprocess,math
hx=lambda k:tuple(int(k[i:i+2],16) for i in (0,2,4))
N,O,D,L,W,P,G=map(hx,('241c3c','ee9a42','b8642a','ffc478','fff2dc','ff8aa4','4cf07a'))
def cat(f):
    c={}
    def ell(cx,cy,rx,ry,k):
        for y in range(24):
            for x in range(24):
                if ((x+.5-cx)/rx)**2+((y+.5-cy)/ry)**2<=1: c[x,y]=k
    def dot(k,*ps):
        for p in ps: c[p]=k
    tail=[(16,20),(17,20),(18,20),(19,19),(20,18),(20,17),(20,16),(19,15)] if f!=1 else [(16,20),(17,20),(18,19),(19,18),(19,17),(19,16),(20,15),(20,14),(21,13)]
    for i,(x,y) in enumerate(tail):
        k=W if i>=len(tail)-2 else D if i%3==2 else O; dot(k,(x,y),(x,y+1))
    ell(11,18.2,5.2,4.6,O); ell(11,18.5,2.6,4,W)                       # body and bib
    dot(D,(6,17),(7,17),(15,17),(14,17),(6,19),(15,19))
    for x0,s in ((4,1),(17,-1)):                                        # pointed ears
        for r in range(5):
            for i in range(r+1): dot(O,(x0+s*i,1+r))
        dot(P,(x0+s,4),(x0+s,5),(x0+2*s,5))
    ell(11,8.6,7.6,5.4,O)                                               # round head
    dot(L,(8,4),(9,4),(13,4),(12,4)); dot(D,(10,3),(11,3),(10,4),(11,4),(10,5),(11,5),(8,3),(13,3),(4,9),(17,9),(4,11),(17,11))
    ell(11,11.4,3.1,2.1,W); dot(P,(10,10),(11,10)); dot(N,(10,12),(11,12),(9,11),(12,11))
    dot(W,(7,22),(8,22),(9,22),(12,22),(13,22),(14,22))
    if f==2: dot(N,(6,9),(7,9),(8,9),(13,9),(14,9),(15,9))
    else:
        for x in (6,13): dot(G,(x,7),(x+1,7),(x+2,7),(x,8),(x+2,8),(x,9),(x+1,9),(x+2,9)); dot(N,(x+1,7),(x+1,8),(x+1,9),(x,6),(x+1,6),(x+2,6)); dot(W,(x,7))
    dot(hx('e0407a'),*[(x,14) for x in range(8,14)]); dot(hx('ffd65a'),(10,15),(11,15))   # collar and tag
    o={(x+a,y+b) for x,y in c for a,b in((1,0),(-1,0),(0,1),(0,-1))}-set(c)
    for p in o: c[p]=N
    for x,y in ((1,9),(2,10),(1,12),(2,12),(20,9),(19,10),(20,12),(19,12)): c[x,y]=W if (x,y) not in c or c[x,y]==N else c[x,y]
    return c
b=bytearray(72*24*4)
for f in range(3):
    for (x,y),k in cat(f).items():
        if 0<=x<24 and 0<=y<24: i=(y*72+f*24+x)*4; b[i:i+4]=bytes((*k,255))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','72x24','-i','-','pocket/T_PocketPenny.png'],input=bytes(b),check=True)

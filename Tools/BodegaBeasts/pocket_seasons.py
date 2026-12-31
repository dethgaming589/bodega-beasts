"""Installs the season maps and paints the night glow (lit windows and lamps) from the summer maps."""
import os,shutil,subprocess,struct,zlib
from concurrent.futures import ProcessPoolExecutor
S='pocket/'; N=['Map','Over','City','CityOver','Heights','HeightsOver']+['Town%d'%i for i in range(10)]+['TownOver%d'%i for i in range(10)]+['Tiles','Arenas10']
def rgba(fn): return subprocess.run(['ffmpeg','-loglevel','error','-i',fn,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout
def png(fn,w,h,px):
    raw=b''.join(b'\0'+bytes(px[y*w*4:(y+1)*w*4]) for y in range(h)); c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(raw,9))+c(b'IEND',b''))
PANE={bytes.fromhex(h) for h in '8a98e8 c4d0ff b8c8ff a4b4f8 d4dcff 8fd4ec 7ab8d8 86cce8 4f8cb4'.split()}; LAMP={bytes.fromhex(h) for h in 'ffe08a ffe49a fff0b0 ffd65a fff4b0 ffe6a0 fff6d8'.split()}
def blur(a,w,h,r):
    for ax in (0,1):
        o=[0.0]*(w*h); n,m,st,nx=(h,w,1,w) if ax==0 else (w,h,w,1)
        for i in range(n):
            b=i*nx; s=sum(a[b+k*st] for k in range(min(r,m)))
            for k in range(m):
                if k+r<m: s+=a[b+(k+r)*st]
                if k-r-1>=0: s-=a[b+(k-r-1)*st]
                o[b+k*st]=s/(2*r+1)
        a=o
    return a
def glow(q):
    base,over,out=q; w,h=1024,768; p=rgba(S+'T_Pocket%s.png'%base); o=rgba(S+'T_Pocket%s.png'%over); lit=[0.0]*(w*h)
    lampy=base in('City','Heights')
    lam=[1 if lampy and p[i*4:i*4+3] in LAMP else 0 for i in range(w*h)]; pan=[1 if p[i*4:i*4+3] in PANE else 0 for i in range(w*h)]
    for src,need in((pan,8),(lam,9)):
        for y in range(3,h-3):
            for x in range(3,w-3):
                i=y*w+x
                if src is pan and base=='City' and (x//20*7+y//26*13)%5<2: continue
                if src[i] and sum(sum(src[i+d*w-2:i+d*w+3]) for d in(-2,-1,0,1,2))>=need: lit[i]=1.0
    halo=blur(blur(lit,w,h,9),w,h,9); px=bytearray(w*h*4)
    for i in range(w*h):
        if lit[i] and (lam[i] or not o[i*4+3]): px[i*4:i*4+4]=bytes((255,224,140,225))
        elif halo[i]>.006: px[i*4:i*4+4]=bytes((255,178,84,int(min(.42,halo[i]*1.9)*255)))
    png(S+'T_PocketGlow%s.png'%out,w,h,px); return out,int(sum(lit))
if __name__=='__main__':
    for n,sfx in((0,'_Sp'),(2,'_Au'),(3,'_Wi')):
        for t in N: shutil.copyfile('/tmp/wsp/s%d/pocket/T_Pocket%s.png'%(n,t),S+'T_Pocket%s%s.png'%(t,sfx))
    J=[('Map','Over','0'),('City','CityOver','1'),('Heights','HeightsOver','2')]+[('Town%d'%i,'TownOver%d'%i,str(5+i)) for i in range(10)]
    with ProcessPoolExecutor(8) as e: print(list(e.map(glow,J)))

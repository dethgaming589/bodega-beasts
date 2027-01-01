"""Installs the season maps and paints the night glow (lit windows and lamps) from the summer maps."""
import os,shutil,subprocess,struct,zlib
from concurrent.futures import ProcessPoolExecutor
S='pocket/'; N=['Map','Over','City','CityOver','Heights','HeightsOver']+['Town%d'%i for i in range(10)]+['TownOver%d'%i for i in range(10)]+['Tiles','Arenas10']
def rgba(fn): return subprocess.run(['ffmpeg','-loglevel','error','-i',fn,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout
def png(fn,w,h,px):
    raw=b''.join(b'\0'+bytes(px[y*w*4:(y+1)*w*4]) for y in range(h)); c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(raw,9))+c(b'IEND',b''))
PANE={bytes.fromhex(h) for h in '8a98e8 c4d0ff b8c8ff a4b4f8 d4dcff 8fd4ec 7ab8d8 86cce8 4f8cb4'.split()}; LAMP={bytes.fromhex(h) for h in 'ffe08a ffe49a fff0b0 ffd65a fff4b0 ffe6a0 fff6d8'.split()}
SKY={bytes.fromhex('9ce0f4')}; HOMEW={(8,15),(15,14),(16,14),(7,8),(7,9)}; NOLIGHT=[(146,513,238,548)]   # picture windows; home window sizes; the sunset mural
def shady(s): return s|{bytes(int(v*.93) for v in c) for c in s}|{bytes(round(v*.93) for v in c) for c in s}   # the same glass or lamp where the wall shading falls on it
PANE,LAMP,SKY=shady(PANE),shady(LAMP),shady(SKY)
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
def parts(on,w,h,gap):
    """Touching pixels as whole shapes, so a window or lamp is always lit or dark as one piece."""
    seen=bytearray(w*h); G=[]; near=[(a,b) for a in range(-gap,gap+1) for b in range(-gap,gap+1)]
    for i in range(w*h):
        if on[i] and not seen[i]:
            seen[i]=1; st=[i]; c=[]
            while st:
                k=st.pop(); c.append(k); x,y=k%w,k//w
                for a,b in near:
                    u,v=x+a,y+b
                    if 0<=u<w and 0<=v<h and on[v*w+u] and not seen[v*w+u]: seen[v*w+u]=1; st.append(v*w+u)
            G.append(c)
    return G
def glow(q):
    base,over,out=q; w,h=1024,768; p=bytearray(rgba(S+'T_Pocket%s.png'%base)); o=rgba(S+'T_Pocket%s.png'%over); lit=[0.0]*(w*h); city=base=='City'
    for i in range(w*h):                                          # what you really see: things in front cover the windows behind them
        if o[i*4+3]>127: p[i*4:i*4+3]=o[i*4:i*4+3]
    hx=[bytes(p[i*4:i*4+3]) for i in range(w*h)]; pane=PANE|SKY if city else PANE
    for c in parts([x in pane for x in hx],w,h,2):
        xs=[i%w for i in c]; ys=[i//w for i in c]; x,y=min(xs),min(ys); W,H=max(xs)-x+1,max(ys)-y+1
        if len(c)<12 or min(W,H)<2: continue
        if city and (W,H) in HOMEW and zlib.crc32(b'%d,%d'%(x,y))%100<30: continue   # somebody is out: that whole window stays dark
        for i in c: lit[i]=1.0
    if base in('City','Heights'):
        lam=[x in LAMP for x in hx]
        for c in parts(lam,w,h,1):
            s=set(c)
            xs=[i%w for i in c]; ys=[i//w for i in c]; W,H=max(xs)-min(xs)+1,max(ys)-min(ys)+1; bar=min(W,H)==2 and len(c)==W*H>=12
            if not bar and not any(all(i+a*w+b in s for a in(0,1,2) for b in(0,1,2)) for i in c): continue      # thin strokes are letters, not lights
            if city and any(a<=c[0]%w<=b and d<=c[0]//w<=e for a,d,b,e in NOLIGHT): continue
            for i in c: lit[i]=1.0
    halo=blur(blur(lit,w,h,9),w,h,9); px=bytearray(w*h*4)
    for i in range(w*h):
        if lit[i]: px[i*4:i*4+4]=bytes((255,224,140,225))
        elif halo[i]>.006: px[i*4:i*4+4]=bytes((255,178,84,int(min(.42,halo[i]*1.9)*255)))
    png(S+'T_PocketGlow%s.png'%out,w,h,px)
    for i in range(w*h):
        if o[i*4+3]<=127: px[i*4:i*4+4]=bytes(4)
    png(S+'T_PocketLamp%s.png'%out,w,h,px); return out,int(sum(lit))       # the same light where it falls on lamp heads and treetops, drawn in front of people
if __name__=='__main__':
    for n,sfx in((0,'_Sp'),(2,'_Au'),(3,'_Wi')):
        for t in N: shutil.copyfile('/tmp/wsp/s%d/pocket/T_Pocket%s.png'%(n,t),S+'T_Pocket%s%s.png'%(t,sfx))
    J=[('Map','Over','0'),('City','CityOver','1'),('Heights','HeightsOver','2')]+[('Town%d'%i,'TownOver%d'%i,str(5+i)) for i in range(10)]
    with ProcessPoolExecutor(8) as e: print(list(e.map(glow,J)))

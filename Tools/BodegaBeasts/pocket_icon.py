# App icon for Bodega Beasts: Drumlo under a shop awning, painted at 64x64 from the game's own art
import subprocess,math
src=open('pocket_thumb.py').read(); ns={}
exec(src[:src.index('# street at sunset')],ns); hx,mix,load,crop=ns['hx'],ns['mix'],ns['load'],ns['crop']
N=64; P=[[(0,0,0,0)]*N for _ in range(N)]; INK=hx('140a22')
def inside(x,y,m,r):
    a=max(m+r-x-.5,x+.5-(N-m-r),0); b=max(m+r-y-.5,y+.5-(N-m-r),0); return a*a+b*b<=r*r and m<=x<N-m and m<=y<N-m
for y in range(N):
    for x in range(N):
        if inside(x,y,1,12): P[y][x]=INK+(255,)
        if inside(x,y,3,10):
            c=mix(hx('ff6cb8'),hx('6a2a9c'),y/N)
            if int((math.atan2(y-40,x-32)+math.pi)*10/math.pi)%2: c=mix(c,hx('ffd23c'),.18)
            if y<17:
                s=(x-3)//8; c=hx('4dff8f') if s%2==0 else hx('fff4e4')
                if y<6: c=mix(c,(255,255,255),.35)
                if y>=13 and ((x-3)%8-3.5)**2+(y-13)**2>16: c=mix(hx('ff6cb8'),hx('6a2a9c'),y/N)
                elif y>=11: c=mix(c,INK,.18)
            P[y][x]=tuple(map(int,c))+(255,)
q=crop(load('pocket/T_PocketBattlers.png'),0,0,80,80); m=[(i,j) for j in range(80) for i in range(80) if q[j][i][3]>200]
x0,x1,y0,y1=min(i for i,_ in m),max(i for i,_ in m),min(j for _,j in m),max(j for _,j in m); print(x0,x1,y0,y1)
ox=32-(x0+x1+1)//2; oy=61-y1
on={(i+ox,j+oy) for i,j in m}
for x,y in {(a+u,b+v) for a,b in on for u in (-1,0,1) for v in (-1,0,1)}-on:
    if 0<=x<N and 0<=y<N: P[y][x]=(255,255,255,255)
for i,j in m:
    x,y=i+ox,j+oy
    if 0<=x<N and 0<=y<N: P[y][x]=q[j][i][:3]+(255,)
raw=bytes(v for r in P for c in r for v in c)
for s,o in ((4,'../../Docs/icon.png'),(8,'pocket/icon_512.png')):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','64x64','-i','-','-vf',f'scale=iw*{s}:-1:flags=neighbor','-frames:v','1',o],input=raw,check=True)

"""The chart for trips you steer yourself: the game's own world map painted at four times the size (1536x864), plus a
96x54 table of sea, shallows and land, and a place to dock or land for every town."""
import json,math,subprocess,ast,os
from concurrent.futures import ProcessPoolExecutor
from pocket_estates import tools,png,D
W,H=1536,864; T=json.load(open('pocket/tables_before_holo.json')); N=T['MapN']; MX,MY=T['MapX'],T['MapY']
ns=tools(1); vn,n2,hx=ns['vn'],ns['n2'],ns['hx']; src=open('pocket_towns.py').read(); i=src.index('def world():'); w=src[i:src.index('def murals')]
g=dict(math=math,vn=vn,n2=n2); exec('\n'.join(l.strip() for l in w.split('\n') if l.strip().startswith(('col_=','ht=')) ).replace('im=Im(384,216); ',''),{**g}) if 0 else None
LAND=eval(w[w.index('LAND=')+5:w.index('\n',w.index('LAND='))]); g['LAND']=LAND
for l in w.split('\n'):
    if l.strip().startswith(('col_=','ht=')): exec(l.strip(),g)
ht,col_=g['ht'],g['col_']
def rows(r):
    out=bytearray()
    for y in range(*r):
        for x in range(W):
            u,v=x/4,y/4; h=ht(u,v)+.05*(vn(x/9,y/9,81)-.5)
            if h>.25:
                c=col_(u,v); k=hx(c[vn(u/6,v/6,73)>.5]); q=n2(x//2,y//2,82)
                if h<.31: k=hx('efd9a0' if q<.93 else 'dcc080')
                elif q>.95: k=tuple(int(m*.86) for m in k)
                elif q<.03: k=tuple(min(255,int(m*1.12)) for m in k)
            elif h>.21: k=hx('b8ecf4' if math.sin(x*.22+6*vn(x/20,y/20,83))>.1 else '8cd4e8')
            elif h>.17: k=hx('78c4e0')
            else: k=hx('a8e0f0') if math.sin(y*.55+5*vn(x/22,y/16,75))>.992 else hx('4a9cc8' if vn(u/24,v/14,74)>.5 else '4292be')
            out+=bytes((*k,255))
    return out
def main():
    with ProcessPoolExecutor(8) as e: px=bytearray(b''.join(e.map(rows,[(a,a+27) for a in range(0,H,27)])))
    def dot(x,y,c,a=1.0):
        if 0<=x<W and 0<=y<H:
            o=(y*W+x)*4; k=hx(c); px[o:o+3]=bytes(int(px[o+m]*(1-a)+k[m]*a) for m in range(3))
    def box(a,b,c,d,k): [dot(x,y,k) for y in range(b,d) for x in range(a,c)]
    sea=[[ht((x*16+8)/4,(y*16+8)/4)<=.2 for x in range(96)] for y in range(54)]
    # open sea that joins up: start from the corner
    seen={(0,53)}; todo=[(0,53)]
    while todo:
        x,y=todo.pop()
        for u,v in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=u<96 and 0<=v<54 and sea[v][u] and (u,v) not in seen: seen.add((u,v)); todo.append((u,v))
    # trees and peaks, painted back to front
    for y in range(3,214,3):
        for x in range(3,380,3):
            u=x+2*n2(x,y,84); v=y+2*n2(x,y,85); h=ht(u,v); r=n2(x,y,86)
            if h<.42 or any(math.hypot(u-a,v-b)<11 for a,b in zip(MX,MY)): continue
            X,Y=int(u*4),int(v*4)
            if r>.965 and h>.6:
                for b in range(22):
                    for a in range(-b,b+1): dot(X+a,Y-20+b,'2a2440' if abs(a)==b else 'f4f4fc' if b<7+(a%4) else '9a94a4' if a<0 else '6e687c')
            elif r<.2:
                c=col_(u,v)[0]; d=tuple(int(m*.62) for m in hx(c))
                for b in range(-5,4):
                    for a in range(-5,6):
                        if a*a+b*b<24: o=((Y+b)*W+X+a)*4; px[o:o+3]=bytes(d if a*a+b*b>14 or a+b>3 else tuple(int(m*.84) for m in hx(c)))
    ports=[]
    for n,(a,b) in enumerate(zip(MX,MY)):
        X,Y=a*4,b*4
        for q in range(7):                                       # a little cluster of roofs marks each town
            hx_,hy=X-26+(q%4)*15+(q//4)*7,Y-10+(q//4)*15; c=('e8647c','4ca8d8','e8a438','8a64c4','5cb46c')[(n+q)%5]
            box(hx_,hy,hx_+12,hy+10,'2a2440'); box(hx_+1,hy+4,hx_+11,hy+9,'fff4e0'); box(hx_+1,hy+1,hx_+11,hy+4,c); box(hx_+5,hy+6,hx_+7,hy+9,'5a3a34')
        # towns within reach of open water get a wooden pier
        best=min(((math.hypot(x*16+8-X,y*16+8-Y),x,y) for x,y in seen if 0<x<95 and 0<y<53 and all((x+u,y+v) in seen for u in(-1,0,1) for v in(-1,0,1))),default=None)
        if best and best[0]<=150:
            dx,dy=best[1]*16+8,best[2]*16+8; L=best[0]
            for s in range(0,int(L)):
                x,y=int(X+(dx-X)*s/L),int(Y+(dy-Y)*s/L)
                if ht(x/4,y/4)<.3: [dot(x+u,y+v,'8a5a3c' if (s//3)%2 else 'b07c50') for u in range(-3,4) for v in range(-3,4)]
            ports.append([dx,dy])
        else: ports.append([-1,-1])
    png(D+'T_PocketChart.png',W,H,px)
    json.dump(dict(land=[int((x,y) not in seen) for y in range(54) for x in range(96)],port=ports,mx=[v*4 for v in MX],my=[v*4 for v in MY]),open(D+'chart.json','w'))
    print([(a,p) for a,p in zip(N,ports)])
if __name__=='__main__': main()

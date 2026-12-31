"""Bodega Beasts: ten wild routes (areas 21-25, two 64x24 strips each). SEASON env picks the season."""
import random,json,math,collections,zlib,struct,sys,os
src=open('pocket_world.py').read(); cut=lambda a,b:src[src.index(a):src.index(b)]
D='pocket/'; W,H=64,48
exec(cut('def png(','# -----'))
Z='ggsppavsas'; BI=['f','m','s','f','a','v','s','a','f','i']; ZL=['g','p','s','p','a','v','s','a','c','s']
def layout(i,seed):
    q=random.Random(i*991+seed); g=[['.']*64 for _ in range(24)]; P=[]
    a,b,c=sorted(q.sample(range(8,56,3),3))
    if b-a<9 or c-b<9: return None
    y1,y2=q.choice(((5,17),(17,5),(5,16),(16,6)))
    pts=[(0,11),(a,11),(a,y1),(b,y1),(b,y2),(c,y2),(c,11),(63,11)]
    def rc(x0,y0,x1,y1_,ch,on=None):
        for y in range(max(0,y0),min(23,y1_)+1):
            for x in range(max(0,x0),min(63,x1)+1):
                if on is None or g[y][x] in on: g[y][x]=ch
    for (x0,y0),(x1,y1_) in zip(pts,pts[1:]):
        h=2 if y0==y1_==11 else 1
        rc(min(x0,x1),min(y0,y1_),max(x0,x1)+1,max(y0,y1_)+h,'P')
    trees=[]
    def tree(x,y):
        if all(0<=x+m<64 and 0<=y+n<24 and g[y+n][x+m]=='.' for m in(0,1) for n in(0,1)): rc(x,y,x+1,y+1,'T'); trees.append((x,y)); return True
    for x in range(0,64,2): tree(x,0); tree(x,22)
    for y in range(2,22,2): tree(0,y); tree(62,y)
    # grass meadows beside the road
    for _ in range(5):
        cx,cy,rx,ry=q.randint(6,57),q.randint(4,19),q.uniform(3.5,7),q.uniform(2.2,3.6)
        for y in range(2,22):
            for x in range(2,62):
                if math.hypot((x-cx)/rx,(y-cy)/ry)<1+.18*math.sin(5*math.atan2(y-cy,x-cx)+seed) and g[y][x]=='.': g[y][x]=ZL[i]
    if i in (0,2,3,5,8):
        cx,cy=q.choice(((a//2+1,17),((c+64)//2,17),((c+64)//2,5)))
        for y in range(2,22):
            for x in range(3,61):
                if math.hypot((x-cx)/4.2,(y-cy)/2.4)<1 and g[y][x]!='P': g[y][x]='w'
    stair=[]
    def flood():
        s={(1,12)}; Q=collections.deque(s)
        while Q:
            x,y=Q.popleft()
            for m,n in((1,0),(-1,0),(0,1),(0,-1)):
                t=(x+m,y+n)
                if t not in s and 0<=t[0]<64 and 0<=t[1]<24 and g[t[1]][t[0]] in '.PgpavscE': s.add(t); Q.append(t)
        return s
    for px,(ya,yb) in ((a,sorted((y1,11))),(b,sorted((y1,y2))),(c,sorted((y2,11)))):
        if yb-ya<5: continue
        y=(ya+yb)//2+1; stair.append((px,y))
        for d in (-1,1):
            x=px-1 if d<0 else px+2; n=0; lim=q.randint(5,9)
            while 2<=x<=61 and n<lim and g[y][x]!='P' and g[y][x] not in 'wT' and g[y+1][x]!='P': g[y][x]='C'; x+=d; n+=1
    for _ in range(140):
        x,y=q.randrange(2,60),q.randrange(2,21)
        if all(0<=y+n<24 and 0<=x+m<64 and g[y+n][x+m] in '.T' for m in(-1,0,1,2) for n in(0,1,2)): tree(x,y)
    rocks=[(x,y) for y in range(2,22) for x in range(2,62) if g[y][x]=='.' and q.random()<.05 and not any(g[y+n][x+m] in 'P' for m in(-1,0,1) for n in(-1,0,1))]
    for x,y in rocks: g[y][x]='r'
    s=flood()
    if (62,12) not in s: return None
    open_=[(x,y) for x,y in s if g[y][x]=='.']; near=lambda x,y,ch,r=1:any(g[max(0,min(23,y+n))][max(0,min(63,x+m))] in ch for m in range(-r,r+1) for n in range(-r,r+1))
    sp={}
    for k,(sx,rg) in enumerate(((3,1),(60,1))): sp['s%d'%k]=(sx,10)
    if any(g[y][x] not in '.r' for x,y in sp.values()): return None
    # trainers stand just off the road, facing walkers
    T=[(x,y) for x,y in open_ if near(x,y,'P') and all(g[y+n][x+m] in '.P'+ZL[i] for m in(-1,0,1) for n in(-1,0,1)) and 6<x<58]
    L=[t for t in T if t[0]<30]; R_=[t for t in T if t[0]>34]
    if not L or not R_: return None
    sp['t0']=q.choice(L); sp['t1']=q.choice(R_)
    F=[t for t in open_ if not near(*t,'P',4) and 3<t[0]<60 and t not in sp.values()]
    if not F: return None
    sp['c']=max(F,key=lambda t:(sum(g[max(0,min(23,t[1]+n))][max(0,min(63,t[0]+m))] in 'TCrw' for m in(-1,0,1) for n in(-1,0,1)),t))
    for x,y in sp.values():
        if (x,y) in rocks: rocks.remove((x,y))
        g[y][x]='@'
    s=flood()
    if (62,12) not in s or not all(any((x+m,y+n) in s for m,n in((1,0),(-1,0),(0,1),(0,-1))) for x,y in sp.values()): return None
    gr=sum(g[y][x]==ZL[i] for x,y in s)
    if gr<90: return None
    return dict(g=g,trees=trees,rocks=rocks,stair=stair,sp=sp)
RT=[]
for i in range(10):
    for seed in range(4000):
        r=layout(i,seed)
        if r: RT.append(r); break
    else: raise SystemExit('no route %d'%i)
SOL=[]
for f in range(5):
    s=''
    for k in (0,1):
        for y,row in enumerate(RT[2*f+k]['g']):
            for x,c in enumerate(row): s+='>' if x in(0,63) and c=='P' else '.' if c=='P' else c if c in '.gpavscw@' else '#'
    assert len(s)==3072; SOL.append(s)
json.dump(dict(sol=SOL,sp=[{k:list(v) for k,v in r['sp'].items()} for r in RT]),open(D+'routes.json','w'))
def paint(f):
    global g,bio,trees,rocks,STAIR,MOUTH,SEASON,im,ov
    g=[row[:] for k in(0,1) for row in RT[2*f+k]['g']]; bio=[[BI[2*f+(y>=24)]]*64 for y in range(48)]
    trees=[(x,y+24*k) for k in(0,1) for x,y in RT[2*f+k]['trees']]; rocks=[(x,y+24*k) for k in(0,1) for x,y in RT[2*f+k]['rocks']]; STAIR=[(x,y+24*k) for k in(0,1) for x,y in RT[2*f+k]['stair']]; MOUTH=[]
    signs=[(RT[2*f+k]['sp'][n][0],RT[2*f+k]['sp'][n][1]+24*k) for k in(0,1) for n in('s0','s1')]; chests=[(RT[2*f+k]['sp']['c'][0],RT[2*f+k]['sp']['c'][1]+24*k) for k in(0,1)]
    for row in g:
        for x,c in enumerate(row):
            if c=='@': row[x]='.'
    code=cut("G={'m'",'for x,y in sorted(trees'); G_="G['f']="
    code=code.replace(G_,"G['i']=('dceaf6','eaf4fc','c4d8ea','ffffff'); TF['i']=('4a7090','84acc8','c4e0f0','ffffff'); "+G_,1).replace("'s':('dcd8c8','e8e6d8','bcb8a8')}[bb]","'s':('dcd8c8','e8e6d8','bcb8a8'),'i':('c8d4e8','d8e2f2','a8b4d0')}[bb]").replace("'s':'f4f4e0'}[bio","'s':'f4f4e0','i':'a8d8ff'}[bio")
    code=code.replace("im=Im(W*16,H*16)",'global im,ov\nim=Im(W*16,H*16)') if 0 else code
    exec(code,globals())
    for x,y in sorted(trees,key=lambda t:t[1]): (bush if bio[y][x]=='m' else pine)(x*16+16,y*16,TF[bio[y][x]],x*7+y)
    for x,y in rocks: shadow(x*16+8,y*16+13,7,3); blobshade(lambda a,b,c:im.set(a,b,c),x*16+8,y*16+8,7,('6a7090','9aa4bc','c4ccdc','f4f8fc') if bio[y][x] not in 'af' else ('6a4438','a06c4a','cc9464','f0cc98') if bio[y][x]=='f' else ('9a4a20','d87a28','ffb040','fff0b0'),x+y*3,6)
    for (x,y) in signs:
        for a in range(1,15):
            for b in range(2,15):
                c='241c3c' if a in(1,14) and b<10 or b in(2,10) else 'c89058' if b<10 else '5e3a34' if 6<=a<=9 else None
                if b in(5,7) and 4<=a<=11: c='5e3a34'
                if c: im.set(x*16+a,y*16+b,hx(c))
    for (x,y) in chests:
        shadow(x*16+8,y*16+13,8,3)
        for a in range(1,15):
            for b in range(3,15):
                c='241c3c' if a in(1,14) or b in(3,14) else 'ffd65a' if a in(4,11) or b==8 else 'fff4c0' if 7<=a<=8 and 8<=b<=10 else 'c87848' if b<8 else 'a05a38'
                im.set(x*16+a,y*16+b,hx(c))
    im.save('T_PocketRoute%d'%f); ov.save('T_PocketRouteOver%d'%f)
if __name__=='__main__':
    if len(sys.argv)>1: paint(int(sys.argv[1]))
    else:
        for r in RT[:2]: print('\n'.join(''.join(x) for x in r['g'])); print(r['sp'])

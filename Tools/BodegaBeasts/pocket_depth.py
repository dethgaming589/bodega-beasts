"""Gives every building a receding side wall, a visible roof edge, eave shade and a cast shadow; turns the court hoops toward each
other; redraws the city street lamps in front of the towers.  Used by pocket_estates.py on each season's finished map."""
import ast,random,collections,math
D,RISE=13,.55; INK=(0x24,0x1c,0x3c)
_T=None
def towns():
    """The ten town layouts, rebuilt from pocket_towns.py without painting them."""
    global _T
    if _T is None:
        ns=dict(TF={},TG={},PINK=0,W=64,H=48,random=random,collections=collections,math=math,WARP={},SPOT={}); src=open('pocket_towns.py').read()
        for n in ast.parse(src).body:
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='TRN': break
            if isinstance(n,ast.Assign) and 'gardens' in ast.unparse(n) or isinstance(n,ast.For): continue
            exec(compile(ast.Module([n],[]),'towns','exec'),ns)
        _T=ns['TOWNS']
    return _T
def places(area,est,ns):
    """(base y, painter) for every building in an area."""
    if 'shrine' not in ns:
        for n in ast.parse(open('pocket_towns.py').read()).body:
            if isinstance(n,ast.FunctionDef) and n.name=='shrine': exec(compile(ast.Module([n],[]),'towns','exec'),ns)
    b=ns['building']; out=[]
    for a,x,yb,kind,tag in est:
        if a==area: out.append(((yb+1)*16,lambda x=x,yb=yb,k=kind,a=a:b(x,yb-3,6,'keys' if k=='keys' else 'home',0 if k=='keys' else (a*3+(2 if k=='own' else 5)))))
    if area==0: out+=[((y+4)*16,lambda x=x,y=y,k=k:ns['cottage'](x*16,y*16,80,(('b83c5c','e8647c','ffa8b0'),('2c78a8','4ca8d8','a0e0f8'),('a86c1c','e8a438','ffe08c'))[k],'fff4dc',34,48)) for x,y,k in ((25,36,0),(37,36,1),(18,37,2))]
    if area==2:
        DJ=[(3,17),(13,17),(43,17),(53,17),(3,10),(13,10),(43,10),(53,10),(13,3),(43,3)]
        for x,y,w,k,i in [(*DJ[i],6,'home',i) for i in (1,2,3,4,6,9)]+[(3,18,6,'rides',0),(53,3,7,'villa',0),(5,29,6,'heal',0),(15,29,6,'keys',0),(37,29,6,'gun',0)]: out.append((y*16+(80 if k=='villa' else 64),lambda x=x,y=y,w=w,k=k,i=i:b(x,y,w,k,i)))
        out.append((16+224,lambda:ns['pagoda'](23*16,16)))
    if area>=5:
        i=area-5
        for n,x,yb,w,p in towns()[i]['items']:
            if n=='ruin': out.append(((yb+1)*16,lambda x=x,yb=yb,p=p:ns['shrine'](x,yb,p)))
            elif n=='dojo': out.append(((yb+1)*16,lambda x=x,yb=yb,p=p:b(x,yb-4,8,'dojo',p)))
            elif n=='home': out.append(((yb+1)*16,lambda x=x,yb=yb,p=p:b(x,yb-3,6,'home',i+p*4)))
            elif n in('heal','gun','blade','rides'): out.append(((yb+1)*16,lambda x=x,yb=yb,n=n:b(x,yb-3,6,n,0)))
    return out
def masks(area,est,ns):
    """[(base y, set of pixels, flat roof?)]"""
    W=1024; out=[]
    if area==1:
        R=[(x,6) for x in range(3,21,3)]+[(x,6) for x in range(46,61,3)]+[(x,20) for x in range(3,18,3)]+[(x,20) for x in range(49,61,3)]+[(x,31) for x in range(3,18,3)]
        q=lambda *r:{y*W+x for x0,y0,x1,y1 in r for y in range(y0,y1) for x in range(x0,x1)}
        for x,y in R: out.append((y*16+80,q((x*16,y*16,x*16+48,y*16+80)),1))
        for x,y in ((37,7),(21,32),(38,32)): out.append((y*16+64,q((x*16,y*16,x*16+96,y*16+64)),1))
        out.append((177,q((353,74,429,177),(371,64,411,78)),1)); out.append((560,q((865,472,975,560),*[(896+i*3,472-i,945-i*3,473-i) for i in range(9)]),1)); return out
    keep={k:ns.get(k) for k in('im','ov','shadow','box','frame','text')}
    for yb,f in places(area,est,ns):
        m=ns['Im'](1024,768); ns['im'],ns['ov']=m,ns['Im'](1024,768); ns['shadow']=lambda *a:None; ns['box'],ns['frame'],ns['text']=ns['paint'](m); f(); out.append((yb,{i for i in range(1024*768) if m.p[i*4+3]},0))
    ns.update(keep); return out
def depth(im,ov,M,trees=()):
    W=1024; p,o=im.p,ov.p; every=set().union(*[m for _,m,_ in M]) if M else set()
    for _,m,f in M:                                               # leaves that hung over a wall edge: put the bricks back first
        if not f: continue
        r=max(i%W for i in m); w=r-min(i%W for i in m)+1
        if w not in(48,96): continue
        for y in {i//W for i in m}:
            i=y*W+r
            if i+1 in every: continue
            j=i-3-(16*W if o[(i-3)*4+3] else 0)                   # a lamp in front: take the bricks from two courses up
            for t in (i-1,i-2): p[t*4:t*4+4]=p[j*4:j*4+4]; o[t*4:t*4+4]=b'\0\0\0\0'
            p[i*4:i*4+4]=bytes(INK)+b'\xff'; o[i*4:i*4+4]=b'\0\0\0\0'
    src=bytes(p); so=bytes(o)
    g=lambda i:src[i*4:i*4+3]; lum=lambda c:c[0]+c[1]+c[2]
    for yb in sorted({b for b,_,_ in M}):
        grp=[(m,f) for b,m,f in M if b==yb]; union=set().union(*[m for m,_ in grp]); rim={}
        crown={i for x,y,base in trees if base>yb for dy in range(-20,30) for dx in range(-18,19) if 0<=(i:=(y+dy)*W+x+dx)<W*768 and (dx*dx+(dy-5)**2<300 or abs(dx)<6 and dy>0)}
        for m,f in grp:
            # the front: shade under the eaves, light from the left, darker toward the right edge and the ground
            xs=[i%W for i in m]; ys=[i//W for i in m]; x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1; h=y1-y0; w=x1-x0
            eave=y0+(17 if h>=78 and f else 11 if f else int(h*(.625 if w in(80,96) and h>=68 else .5)))
            for i in m:
                x,y=i%W-x0,i//W; k=1.0
                if f and w<120:
                    if eave<=y<eave+3: k*=.74
                    if x>=w-5: k*=.84
                if y>=y1-4: k*=.88
                if x>=w*.86 and not f: k*=.93
                if k<1 and lum(g(i))>140: p[i*4:i*4+3]=bytes(int(v*k) for v in p[i*4:i*4+3])
            # the side: each edge pixel slides back and up, so walls, eaves and roof lines all recede together
            for i in m:
                if i+1 in m and i-W in m: continue
                top=i-W not in m and i+1 in m; c=g(i); j=i
                for _ in range(7):
                    if lum(c)>215: break
                    j=j+W if top else j-1
                    if j not in m: break
                    c=g(j)
                side=i+1 not in m; k=.60 if side else 1.14 if not f else 1.28
                for d in range(1,D+1):
                    x,y=i%W+d,i//W-int(d*RISE)
                    if not(0<=x<W and 0<=y<768): break
                    t=y*W+x
                    if t in union: continue
                    z=(0 if side else 1,d)
                    if t not in rim or z<rim[t][0]: 
                        e=k*(1-.012*d); rim[t]=(z,tuple(min(255,int(v*e+(10 if side else 0)*(n==2))) for n,v in enumerate(c)))
        for _ in range(3):                                        # close the pinholes slanted edges leave
            for t in {t+d for t in rim for d in(1,-1,W,-W)}-set(rim)-union:
                h=lambda u:u in rim or u in union; n=[rim[u] for u in(t-1,t+1,t-W,t+W) if u in rim]
                if n and sum(map(h,(t-1,t+1,t-W,t+W)))>=3: rim[t]=n[0]
        rim={t:v for t,v in rim.items() if t not in crown}
        foot=yb-int(D*RISE)
        for y in range(foot-16,min(767,yb+1)):                    # the shadow the house throws on the ground
            r=[t%W for t in rim if t//W==min(y,yb-2)]
            if not r: continue
        edge={}
        for t in rim: edge[t//W]=max(edge.get(t//W,0),t%W)
        for y,x in edge.items():
            if y<foot-20: continue
            for a in range(1,9-max(0,(foot-12-y))):
                t=y*W+x+a
                if x+a<W and t not in rim and t not in every and t not in crown: p[t*4:t*4+3]=bytes(int(v*q) for v,q in zip(p[t*4:t*4+3],(.70,.78,.82)))
        for t,(z,c) in rim.items():
            if any(u not in rim and u not in union for u in (t+1,t-W,t+W)): c=INK
            p[t*4:t*4+4]=bytes(c)+b'\xff'
            if t//W<yb-30: o[t*4:t*4+4]=bytes(c)+b'\xff'
            elif so[t*4+3]: o[t*4:t*4+4]=b'\0\0\0\0'
        for m,_ in grp:
            for i in m:
                if i in every and p[i*4:i*4+3]!=src[i*4:i*4+3] and any(i in r for r in (rim,)): p[i*4:i*4+4]=src[i*4:i*4+4]
def city(im,ov,ns,lamps):
    hx=ns['hx']; W=1024; shadow=ns['shadow']
    teal=lambda x,y:im.p[(y*W+x)*4:(y*W+x)*4+4]
    for cx,tx in ((624,633),(752,742)):                           # wipe the two hoops that faced the camera
        for y in range(273,324):
            for x in range(cx-12,cx+13):
                if y<302 and abs(x-cx)<12: q=teal(x,623-y)
                elif abs(x-cx)<9 and y>=302: q=teal(tx,y)
                else: continue
                im.p[(y*W+x)*4:(y*W+x)*4+4]=q
    for bx,s in ((618,1),(757,-1)):                               # side-on, one at each end, rims toward half court
        shadow(bx+s*3,316,9,3)
        def put(a,y,c,over=True):
            x=bx+s*a; im.set(x,y,hx(c)); (ov.set(x,y,hx(c)) if over and y<300 else None)
        def bar(a0,y0,a1,y1,c):
            for y in range(y0,y1):
                for a in range(a0,a1): put(a,y,c)
        bar(-3,312,4,317,'241c3c'); bar(-2,313,3,316,'5a5470'); bar(-2,276,2,313,'241c3c'); bar(-1,277,1,312,'8a86a8')
        for a in range(0,10): bar(a,277-a//4,a+1,281-a//4,'241c3c'); put(a,278-a//4,'8a86a8')
        for a in range(5): bar(9+a,262+a,10+a,287+a,'241c3c' if a in(0,4) else 'f4f0f8' if a<3 else 'c8c4d8')   # the board, turned
        for a in (10,11,12): put(a,262+a-9,'241c3c'); put(a,286+a-9,'241c3c'); put(a,272+a-9,'e0503c'); put(a,281+a-9,'e0503c')
        for a in range(14,26):
            t=(a-19.5)/5.6; u=math.sqrt(max(0,1-t*t))*2.2
            put(a,int(284-u),'c85a20'); put(a,int(284+u),'f08030')
            for b in range(1,9):
                if abs(t)<1-b*.06 and (a+b)%3==0 or abs(t)<1-b*.06 and (a-b)%3==0: put(a,286+b,'ffffff')
    for x,y in lamps:                                             # lamps stand on the sidewalk, so they go in front of every building
        X,Y=x*16+8,y*16+14
        for b in range(-40,1):
            for a in range(-5,6):
                c=None
                if b>-30 and abs(a)<=1+(b>-4): c='241c3c' if abs(a)==1+(b>-4) else '4a7a70'
                if -39<=b<=-30 and abs(a)<=4-(b<-37): c='241c3c' if abs(a)==4-(b<-37) or b in(-39,-30) else 'fff4b0' if abs(a)<2 else 'ffd65a'
                if c: im.set(X+a,Y+b,hx(c)); (ov.set(X+a,Y+b,hx(c)) if b<-14 else None)
LAMPS=[(x,y) for y in (11,25) for x in (8,17,26,38,48,57)]+[(8,39),(20,39),(44,39),(56,39)]

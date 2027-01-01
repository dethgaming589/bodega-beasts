src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index

async def openr(k):
    await ns['ready'](b,g,p); g('Ruins')[k]=0; p.call_method('Ruin',(k,)); await S(.4)
    for _ in range(10):
        if g('Mode')==10: break
        await b.press('E'); await S(.25)
await openr(0); n=g('PN'); await b.shot('rn_0'); gap=lambda:(g('PB')%n,g('PB')//n)
import random; random.seed(3); bad=[]; moved=0
for i in range(24):
    k=random.choice('WASD'); o=gap(); d=dict(W=(0,-1),S=(0,1),A=(-1,0),D=(1,0))[k]; await b.press(k,.03); await S(.06); w=(o[0]+d[0],o[1]+d[1]); w=w if 0<=w[0]<n and 0<=w[1]<n else o; moved+=w!=o
    if gap()!=w: bad.append((i,k,o,gap()))
    if g('PDone'): break
out.append(('keys',moved,bad,list(g('PZ')).index(n*n-1)==g('PB'))); await b.press('E'); await S(.2); await b.shot('rn_1')
q=p
async def tapst(c,r):
    z=192/n; p.call_method('TapPuzzle',(14+z*(c+.5),12+z*(r+.5))); o=gap(); nx=(g('NavX'),g('NavY')); return o,nx
g0=gap(); c=(g0[0]+1,g0[1]) if g0[0]+1<n else (g0[0]-1,g0[1]); r=await tapst(*c); out.append(('tap',g0,c,r)); await S(.2); out.append(gap())
# solve it: one move from done
m=n*n-1; z=g('PZ'); 
for i in range(n*n): z[i]=i
z[m],z[m-1]=m-1,m
out.append(('near',g('PB')))
await b.press('X'); await S(.2); await ns['ready'](b,g,p); str(out)

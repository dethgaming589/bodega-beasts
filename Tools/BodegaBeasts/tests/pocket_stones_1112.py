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
await openr(0); n=g('PN')
import random; random.seed(5); rc=lambda k:(k%n,k//n); bad=[]; mv=0
out.append(('start',rc(g('PB')),rc(g('PSel')))); await b.shot('ps_0')
async def go(t):
    for _ in range(12):
        c,r=rc(g('PSel')); tc,tr=rc(t)
        if (c,r)==(tc,tr): return True
        ks=([('D' if tc>c else 'A')] if tc!=c else [])+([('S' if tr>r else 'W')] if tr!=r else [])
        o=g('PSel'); await b.press(random.choice(ks),.02); await S(.04)
        if g('PSel')==o or g('PSel')==g('PB'): await b.press(random.choice('WASD'),.02); await S(.04)
    return False
# the outline only picks; X moves just that stone, and only next to the gap
for i in range(14):
    k=random.choice('WASD'); z=list(g('PZ')); pb=g('PB'); await b.press(k,.02); await S(.04)
    if list(g('PZ'))!=z or g('PB')!=pb or g('PSel')==pb: bad.append(('pick moved something',i,k))
    s=g('PSel'); near=abs(s%n-pb%n)+abs(s//n-pb//n)==1; await b.press('X',.02); await S(.05); z2=list(g('PZ'))
    want=list(z); 
    if near: want[pb],want[s]=want[s],want[pb]; mv+=1
    if z2!=want or g('Mode')!=10 or (near and (g('PSel')!=pb or g('PB')!=s)) or (not near and g('PSel')!=s): bad.append((i,k,near,pb,s,g('PB'),g('PSel')))
out.append(('pick/move',mv,bad))
far=[k for k in range(n*n) if abs(k%n-g('PB')%n)+abs(k//n-g('PB')//n)>1][0]; out.append(('far',await go(far))); await b.shot('ps_1')
# taps: first picks, second moves
pb=g('PB'); t=[k for k in range(n*n) if abs(k%n-pb%n)+abs(k//n-pb//n)==1 and k!=g('PSel')][0]; z=192/n; xy=(14+z*(t%n+.5),12+z*(t//n+.5)); p.call_method('TapPuzzle',xy); a=(g('PSel')==t,g('PB')==pb); p.call_method('TapPuzzle',xy); out.append(('tap',a,g('Back')))
# TAB leaves, and the ruin is still unsolved
await b.press('Tab',.03); await S(.3); out.append(('tab',g('Mode'),g('Ruins')[0])); await ns['ready'](b,g,p)
# solve it for real with picks and X only
import heapq
await openr(0); await S(.2); n=g('PN'); goal=tuple(range(n*n)); start=tuple(g('PZ')); hole=n*n-1
h=lambda s:sum(abs(i%n-v%n)+abs(i//n-v//n) for i,v in enumerate(s) if v!=hole); Q=[(h(start),0,start)]; par={start:None}; G={start:0}
while Q:
    _,d,s=heapq.heappop(Q)
    if s==goal: break
    e=s.index(hole)
    for m in range(n*n):
        if abs(m%n-e%n)+abs(m//n-e//n)==1:
            q=list(s); q[e],q[m]=q[m],q[e]; q=tuple(q)
            if d+1<G.get(q,999): G[q]=d+1; par[q]=(s,m); heapq.heappush(Q,(d+1+h(q),d+1,q))
path=[]; s=goal
while par[s]: s,m=par[s]; path.append(m)
fails=0
for m in path[::-1]:
    fails+=not await go(m); await b.press('X',.02); await S(.04)
await S(.3); out.append(('solve',len(path),fails,g('PDone'),g('Moves'))); await b.shot('ps_2'); await S(3.2); out.append(('after',g('Mode'),g('Ruins')[0])); await ns['ready'](b,g,p) if g('Mode')==3 and 0 else None
str(out)

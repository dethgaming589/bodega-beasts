"""Plays every floor of the dojos: boulders, jigsaws, gates and stairs, up to the leader."""
import asyncio,time,json
async def run(unreal,call_tool,src,ds,shots=()):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    dil=lambda v:b.G.set_global_time_dilation(b.w,v)
    for _ in range(150):
        if g('Mode')==1: break
        await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and _%3==0 else 'E',.02); await S(.04)
    out['start']=(g('Mode'),g('Area'))
    F=json.load(open(src+'pocket/floors.json')); P=json.load(open(src+'pocket/floor_plans.json')); T=json.load(open(src+'pocket/tables.json'))
    W=dict(zip(T['WKey'],zip(T['WA'],T['WX'],T['WY']))); D=dict(W=(0,-1),S=(0,1),A=(-1,0),D=(1,0)); cell=lambda i:(33+i//4,i%2*32,i%4//2*24)
    async def talk():
        for _ in range(40):
            if g('Mode')!=3: return
            await b.press('E',.02); await S(.03)
    async def step(k):
        x,y,a=g('PX'),g('PY'),g('Area'); await b.press(k,.02); e=time.time()+.7
        while time.time()<e and (g('Moving') or (g('PX'),g('PY'))==(x,y)) and g('Mode')==1: await S(.005)
        return (g('PX'),g('PY'),g('Area'))!=(x,y,a)
    async def walk(cx,cy,goal,stop=lambda:False):
        for _ in range(160):
            if stop() or (g('PX'),g('PY'))==goal: return True
            if g('Mode')==3: await talk()
            b.sol=g('Sol'); ok=b.path(lambda x,y:(x,y)==goal)
            if not ok: return 'nopath'
            await step(next(k for k,v in D.items() if v==(ok[0][0]-g('PX'),ok[0][1]-g('PY'))))
        return 'slow'
    for d in ds:
        g('Trophies')[d]=0; g('Trial')[d]=0
        for i in F['order'][d]: g('FlDone')[i]=0
        o=F['order'][d]; a,cx,cy=cell(o[0]); b.p.call_method('Go',(a,cx+15,cy+22,3)); await S(1); await talk()
        for j,i in enumerate(o):
            r=out['%d.%d'%(d,j+1)]={}; a,cx,cy=cell(i); r['in']=(g('Area')==a,g('PX')-cx,g('PY')-cy,str(g('Region')) )
            if i in shots: await b.shot('fl_%d_a'%i)
            dil(2.0)
            if str(i) in P:
                while (g('PX'),g('PY'))!=(cx+15,cy+22) and await walk(cx,cy,(cx+15,cy+22)) is not True: break
                miss=0
                for n,k in enumerate(P[str(i)]):
                    if g('Mode')==3: await talk()
                    if not await step(k):
                        miss+=1
                        if g('Mode')==3: await talk()
                        if not await step(k): r['stuck']=(n,k,g('PX')-cx,g('PY')-cy,g('Mode')); break
                r['miss']=miss
            else:
                at=lambda t:(cx+12+t%4*2,cy+15+t//4*2); moves=0
                async def tap(t):
                    w=await walk(cx,cy,at(t)); 
                    if w is not True: r['walk']=(t,w)
                    await b.press('E',.02); await S(.03)
                r['first']=list(g('Jig'))
                for t in range(12):
                    if i not in shots and False: pass
                    f=next(q for q,z in enumerate(g('Jig')) if z//4==t)
                    if f!=t: await tap(f); await tap(t); moves+=1
                    for _ in range(4):
                        if g('Mode')!=1 or g('Jig')[t]%4==0: break
                        await tap(t); await tap(t); moves+=1
                    if t==5 and i in shots: await b.shot('fl_%d_m'%i)
                r['moves']=moves; r['jig']=sum(z==4*q for q,z in enumerate(g('Jig')))
            await S(.3); dil(1); r['said']=(g('Mode'),str(list(g('QText')))[:90]); r['done']=(g('Trial')[d] if i<10 else g('FlDone')[i]); await talk()
            if i in shots: await b.shot('fl_%d_z'%i)
            if j+1<len(o):
                ups=[(x,y) for (x,y) in [(k%64,k%4096//64) for k,v in W.items() if k//4096==a and (v[0],v[1]//32*32,v[2]//24*24)==cell(o[j+1])] if cx<=x<cx+32 and cy<=y<cy+24]
                r['up']=ups; dil(2); r['walkup']=await walk(cx,cy,(ups[0][0],ups[0][1]+1)); await step('W'); dil(1); await S(1.1); await talk()
            else:
                dil(2); r['lead']=await walk(cx,cy,(cx+15,cy+6)); dil(1); await b.press('W'); await b.press('E'); await S(.3); r['master']=(g('Mode'),g('TalkTo')); await b.press('X')
                for _ in range(12):
                    if g('Mode')==1: break
                    await b.press('X'); await S(.1)
    return out

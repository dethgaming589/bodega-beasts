import asyncio,json,time
async def run(unreal,call_tool,src,duels,tag):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,duels,tag,out),56)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,duels,tag,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; S=asyncio.sleep
    D=json.load(open(src+'pocket/dex.json')); T=json.load(open(src+'pocket/tables.json'))
    async def until(f,t=4):
        e=time.time()+t
        while time.time()<e and not f(): await S(.02)
        return f()
    if g('Mode') in (0,11):
        await b.press('X'); await S(.5); await b.press('E'); await S(1)
    for _ in range(150):
        if g('Mode')==1: break
        await b.press('X' if g('Mode') in (12,4,8) else 'E',.02); await S(.03)
    big=D['Names'].index('Stormbellow')
    for a,v in (('PSpecies',[big]*6),('PLevel',[50]*6),('PXP',[0]*6),('PHP',[40]*6)):
        q=g(a); q.resize(6)
        for i,x in enumerate(v): q[i]=x
    for i in range(len(g('Spells'))): g('Spells')[i]=1
    p.heal_team()
    for d in duels:
        p.start_duel(d); out[d]=[await until(lambda:g('Mode')==2),T['RName'][d-1]]
        await S(.8); await b.shot(f'ft{tag}_{d}_line'); o=0
        for _ in range(200):
            if g('Phase')==1: break
            await b.press('E',.02); await S(.03)
        await S(.7); await b.shot(f'ft{tag}_{d}_menu')
        await b.choose(1); await S(.2); out[d]+=[g('Phase'),g('Msg')]; await b.shot(f'ft{tag}_{d}_weapon')
        if g('Phase')!=1: await b.press('X'); await S(.1)
        await b.choose(0); await S(.2); await b.press('D'); await S(.1); await b.shot(f'ft{tag}_{d}_moves')
        await b.press('E'); await S(.8); await b.shot(f'ft{tag}_{d}_hit')
        out[d]+=[g('Line'),g('Mode')]
        p.go(1,30,20,1); await S(.8); out[d].append(g('Mode'))

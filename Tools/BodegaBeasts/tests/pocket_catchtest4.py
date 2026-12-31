import asyncio,json,time
async def run(unreal,call_tool,src,duels,tag):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,duels,tag,out),75)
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
    async def menu():
        for _ in range(200):
            if g('Phase')==1 or g('Mode')!=2: break
            await b.press('E',.02); await S(.03)
        await S(.4)
    W=T['WName']; q=g('OwnW'); seen=[]; w0=W.index
    for i in range(36): q[i]=1
    async def equip(n):
        await b.press('Tab'); await S(.2); await b.press('S'); await S(.05); await b.press('E'); await S(.2); e=time.time()+4
        while g('Cursor')!=n and time.time()<e: await b.press('D' if (n-g('Cursor'))%36>=6 else 'S',.02); await S(.02)
        await b.press('E'); await S(.1); await b.shot('ct_gear')
        for _ in range(6):
            if g('Mode')==1: break
            await b.press('X'); await S(.1)
        return W[g('Weapon')]
    foe=D['Names'].index('Alleykit')
    p.go(0,24,31,3); await S(.8)
    p.start_duel(1); await until(lambda:g('Mode')==2); await S(.6); await menu(); r0=g('RHP'); lines=[]
    await b.choose(1); await S(.1); out['phase after weapon']=g('Phase'); e=time.time()+15
    while time.time()<e:
        if g('Phase')==2: await b.press('E',.02)
        elif g('Phase')==0:
            if not lines or lines[-1]!=g('Line'): lines.append(g('Line'))
            await b.press('E',.02)
        if g('Mode')!=2 or (g('Phase')==1 and lines): break
        await S(.03)
    out['dojo']=(r0,g('RHP'),lines)

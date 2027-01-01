import asyncio,json,time
async def run(unreal,call_tool,src,duels,tag):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,duels,tag,out),75)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
PICKS=[]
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
    slow=lambda v: unreal.GameplayStatics.set_global_time_dilation(b.w,v)
    def near(): return abs(g('AimX'))<12 and abs(g('AimY'))<12
    def far(): return abs(g('AimX'))>50
    try:
        for n,name in PICKS:
            for _ in range(60):
                if g('Mode')==1: break
                if g('Mode')==2 and g('Phase')==1: await b.choose(5)
                else: await b.press('E',.02)
                await S(.05)
            r=out[name]=[await equip(w0(name))==name]
            p.start_battle(foe,6,0); await until(lambda:g('Mode')==2); await S(.3); await menu()
            hp=g('FoeHP'); done=0
            for t in range(4):
                if g('Phase')!=1: break
                await b.choose(1); await S(.25); slow(.4); await until(near,6); await b.press('E',.02); slow(1.0)
                await until(lambda:g('BtlFx')==3 and g('Phase')==0,4) if False else None
                e=time.time()+4
                while g('BtlFx')!=3 and time.time()<e and g('Mode')==2:
                    if g('QT')>1.1: await b.press('E',.02)
                    await S(.01)
                if g('BtlFx')!=3: break
                _f=unreal.SystemLibrary.get_frame_count(); _q=time.time(); slow(.15); await until(lambda:g('FxT')>.5,5); r.append(('fps in effect',round((unreal.SystemLibrary.get_frame_count()-_f)/(time.time()-_q))))
                if t==0: await b.shot(f'cx_{n}_a')
                slow(1.0); e=time.time()+4
                while g('BtlFx')==3 and time.time()<e: await b.press('E',.02) if g('QT')>1.5 else None; await S(.005)
                k=g('BtlFx'); slow(.12); await until(lambda:g('FxT')>.2,4); await b.shot(f'cx_{n}_{"c" if k==4 else "b"}'); slow(1.0); r.append((g('Line'),k,g('FoeHP')==hp))
                if k==4: break
                break
    finally: slow(1.0)
    await S(.2); f0=[]
    p.start_battle(foe,6,0) if g('Mode')==1 else None
    f=unreal.SystemLibrary.get_frame_count(); q=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-q))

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
    for n,name in enumerate(('Block Party Hammer','Longshore Repeater','Moonrise Bow')):
        out[name]=r=[await equip(w0(name))]; dex=g('Dex')[foe]
        p.start_battle(foe,6,0); await until(lambda:g('Mode')==2); await S(.6); await menu(); await b.shot(f'ct_{n}_menu')
        hp=g('FoeHP'); low=hp; tries=0; e=time.time()+14
        while g('Mode')==2 and time.time()<e:
            if g('Phase')==1:
                await b.choose(1); await S(.05); tries+=1
                if tries==1: await S(.1); await b.shot(f'ct_{n}_aim'); await b.press('X'); await S(.08); r.append(('back',g('Phase'),g('Cursor'))); continue
            elif g('Phase')==3:
                if abs(g('AimX'))<14 and abs(g('AimY'))<13 and g('Aimed')>.3: await b.press('E',.02); await S(.03)
                else: await S(.005)
            elif g('Phase')==0:
                l=g('Line')
                if not r or r[-1]!=l: r.append(l)
                if tries==2 and g('BtlFx') in (11,12) and g('FxT')>.25: await b.shot(f'ct_{n}_shot')
                elif tries==2 and g('BtlFx')==3 and g('FxT')>.3: await b.shot(f'ct_{n}_ring')
                elif g('QT')>1.12: await b.press('E',.02)
                await S(.01)
            else: await b.press('E',.02)
            low=min(low,g('FoeHP'))
        r.append(dict(hp=hp,lowest=low,tries=tries,caught=g('Dex')[foe]-dex,mode=g('Mode')))
        for _ in range(100):
            if g('Mode')==1: break
            await b.press('X' if g('Phase')!=0 else 'E',.02)
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            await S(.05)
    p.start_duel(46); await until(lambda:g('Mode')==2); await S(.6); await menu(); await b.choose(1); await S(.1); out['gang']=(g('Phase'),g('Msg')); await b.shot('ct_gang')

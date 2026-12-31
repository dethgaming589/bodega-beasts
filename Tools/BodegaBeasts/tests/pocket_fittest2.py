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
    async def menu():
        for _ in range(200):
            if g('Phase')==1 or g('Mode')!=2: break
            await b.press('E',.02); await S(.03)
        await S(.4)
    W=T['WName'].index('Block Party Hammer'); q=g('OwnW')
    for i in range(len(q)): q[i]=1
    await b.press('Tab'); await S(.3); await b.press('S'); await b.press('E'); await S(.3)
    for _ in range(60):
        if g('Cursor')==W: break
        await b.press('S' if W-g('Cursor')<12 else 'D',.02)
    await b.press('E'); await S(.2); out['weapon']=(T['WName'][g('Weapon')],g('Cursor'),W)
    for _ in range(6):
        if g('Mode')==1: break
        await b.press('X'); await S(.1)
    for i,h in enumerate((38,100,0,240,7,155)): g('PHP')[i]=h
    p.start_duel(13); out['ife']=await until(lambda:g('Mode')==2); await S(.8); await menu(); await b.shot('ftb_low')
    await b.choose(2); await S(.2); out['magic']=g('Phase'); await b.shot('ftb_magic'); await b.press('X'); await S(.1)
    await b.choose(4); await S(.2); out['team']=g('Phase'); await b.shot('ftb_team'); await b.press('X'); await S(.1)
    await b.choose(0); await S(.2); await b.shot('ftb_moves'); await b.press('E'); await S(.2); await b.shot('ftb_act')
    if g('Phase')==5: await b.press('E')
    for k in range(5): await S(.5); await b.shot(f'ftb_t{k}')
    out['line']=g('Line')
    p.go(0,24,31,3); await S(.8)
    for i in range(6): g('PHP')[i]=200
    p.start_battle(big,50,0); out['wild']=await until(lambda:g('Mode')==2); await S(.8); out['duel']=g('Duel'); await menu(); await b.shot('ftb_wild')
    await b.choose(3); await S(.3); out['spark']=(g('Phase'),g('Msg')); await b.shot('ftb_spark')
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

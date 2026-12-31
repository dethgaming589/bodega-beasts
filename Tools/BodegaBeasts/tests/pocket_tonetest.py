import asyncio,json,time
async def run(unreal,call_tool,src):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,out),50)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-500:]
    return out
async def go(unreal,call_tool,src,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    async def clear():
        for _ in range(12):
            if g('Mode')==12: await b.press('X')
            await asyncio.sleep(.1)
    await clear(); p.go(1,32,20,3); await asyncio.sleep(3); await clear(); await b.shot('tn_street')
    p.go(3,7,32,3); await asyncio.sleep(1); await clear(); await b.shot('tn_tower')
    for q,(a,x) in enumerate((('PSpecies',16),('PLevel',50))): g(a)[0]=x
    p.heal_team(); p.start_duel(63); await until(lambda:g('Mode')==2,5); await until(lambda:g('Phase')==1,1)
    for _ in range(12):
        if g('Phase')==1: break
        await b.press('E')
    await asyncio.sleep(.3); await b.shot('tn_battle'); out['battle']=(g('Mode'),g('Duel'))
    T=json.load(open(src+'pocket/tables.json')); out['scene line']=T['STxt'][T['BFirst'][18]+2][:40]

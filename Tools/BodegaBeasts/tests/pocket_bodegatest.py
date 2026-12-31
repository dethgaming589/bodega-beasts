import asyncio,time
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; out={}
    async def until(f,t=5):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    async def hush():
        for _ in range(30):
            if g('Mode')!=3: return
            await b.press('E',.02)
    async def walk(keys):
        for k in keys:
            await until(lambda:not g('Moving'),1); await b.press(k,.02); await until(lambda:not g('Moving'),1)
    async def pick(i):
        for _ in range(6):
            if g('Cursor')==i: break
            await b.press('S',.02)
        await b.press('E'); await asyncio.sleep(.08)
    try:
        if g('Mode')==11: await b.press('X'); await asyncio.sleep(.2)
        await b.press('E'); await asyncio.sleep(.3)
        if g('Mode')==7: await b.press('W'); await b.press('E'); await asyncio.sleep(.2)
        await hush(); out['start']=(g('Mode'),g('Treats'),g('Calm'))
        p.go(1,37,12,3); await asyncio.sleep(.6); await b.shot('y_b0')
        await walk('WW'); await until(lambda:g('Area')==3); await asyncio.sleep(.6); out['inside']=(g('Area'),g('PX'),g('PY'),g('Region')); await b.shot('y_b1')
        def reach(x,y):
            r=b.path(lambda i,j:(i,j)==(x,y)); return r
        async def goto(x,y):
            b.sol=g('Sol')
            for t in reach(x,y): await b.step(t)
            await until(lambda:not g('Moving'),1); return (g('PX'),g('PY'))==(x,y)
        for nm,x,y,k in (('cat',50,21,'W'),('fridge',59,16,'W'),('shelf',58,19,'W'),('arcade',62,22,'W')):
            ok=await goto(x,y); await b.press(k,.02); await asyncio.sleep(.1); await b.press('E'); await asyncio.sleep(.1); out[nm]=(ok,g('Mode'),g('Line')[:60]); await hush()
        out['counter']=await goto(52,18); await b.press('W',.02); await b.press('E'); await asyncio.sleep(.2); out['shop']=(g('Mode'),g('Shop')); await b.shot('y_b2')
        g('PHP')[0]=1; p.set_editor_property if 0 else None
        c=g('Coins'); await pick(0); out['plate']=(c,g('Coins'),list(g('PHP')),g('Msg')[:40])
        for i in (1,2,3,4):
            a=(g('Coins'),g('PLevel')[0],g('Treats'),g('Calm')); await pick(i); out['buy%d'%i]=(a,(g('Coins'),g('PLevel')[0],g('Treats'),g('Calm')),g('Msg')[:60])
            if i in (1,2): await b.shot('y_b%d'%(i+2))
        n=0
        while g('Coins')>=60 and n<12: await pick(3); n+=1
        a=g('Coins'); await pick(1); out['broke']=(a,g('Coins'),g('Msg')[:40]); await b.press('X'); await asyncio.sleep(.2); out['closed']=g('Mode')
        k=g('Calm'); await goto(55,22); out['calm_steps']=(k,g('Calm')); await walk('S'); await until(lambda:g('Area')==1); await asyncio.sleep(.3); out['outside']=(g('Area'),g('PX'),g('PY'),g('Region'))
        # treats: one is used per spark
        p.heal_team(); p.start_battle(203,3,0); await until(lambda:g('Mode')==2); await until(lambda:g('Phase')==1,12); t=g('Treats'); await b.choose(3); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(.1); out['spark']=(t,g('Treats'),[x[:40] for x in g('QText')][:2])
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-500:]
    return out

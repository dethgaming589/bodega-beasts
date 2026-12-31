import asyncio,time
async def run(unreal,call_tool,src):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,out),80)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    R=g('Rides')
    for i in range(5): R[i]=1
    out['owned']=list(g('Rides'))
    async def at(a,x,y,d): p.go(a,x,y,d); await asyncio.sleep(3 if a==1 and 'c0' not in out else 1)
    for n,name in ((1,'bicycle'),(2,'moped'),(3,'car')):
        await at(1,32,13,2); await b.press('R'); await asyncio.sleep(.2); out[name]=g('Ride')
        for d,k in enumerate('SADW'):
            await b.press(k,.12); await asyncio.sleep(.35)
            if d in(0,1,2,3): await b.shot('ride_%s%d'%(name,d))
    await b.press('R'); out['on foot']=g('Ride')
    await at(1,12,11,0); await b.shot('ride_behind'); await at(1,12,13,0); await b.shot('ride_front'); await at(1,20,38,0); await b.shot('ride_harbor')
    p.go(0,18,31,1); await asyncio.sleep(1); await b.press('A',.5); await asyncio.sleep(.6); out['afloat']=g('Afloat'); await b.shot('ride_boat')
    t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

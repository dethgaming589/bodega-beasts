import asyncio,time,json
async def run(unreal,call_tool,src):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,out),75)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2)
    for _ in range(14):
        if g('Mode')!=7: break
        await b.press('W' if _==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    await asyncio.sleep(.8)
    out['start']=(g('Mode'),g('Area'),g('PX'),g('PY'),g('Sol')[g('PY')*64+g('PX')])
    async def at(a,x,y,d=0): p.go(a,x,y,d); await asyncio.sleep(1.3); b.sol=g('Sol')
    await b.shot('look_save')
    for n,a,x,y in(('valley',0,32,40),('city',1,32,10),('heights',2,32,24),('town0',5,34,24),('town1',6,34,24),('town9',14,24,24)):
        await at(a,x,y); await b.shot('look_'+n)
    # fence blocks, flower bed below it does not
    await at(0,27,44,1); await b.press('W',.3); await asyncio.sleep(.4); out['fence']=(g('PX'),g('PY'),'fence row is 43')
    await at(0,24,29); e=time.time()+4
    while time.time()<e and g('Mode')==1: await b.press('A',.1); await b.press('D',.1)
    out['grass']=(g('Mode'),); 
    if g('Mode') in(2,5):
        e=time.time()+8
        while g('Phase')==0 and time.time()<e: await asyncio.sleep(.05)
    else: await b.shot('look_grass'); p.start_battle(6,3,0); await asyncio.sleep(4)
    await b.shot('look_battle'); out['battle']=(g('Mode'),g('Phase'))
    t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(2); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

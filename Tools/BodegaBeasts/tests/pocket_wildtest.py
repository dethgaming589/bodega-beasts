import asyncio,time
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
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    pos=lambda:(g('Mode'),g('Area'),g('PX'),g('PY'))
    async def at(x,y,d): p.go(0,x,y,d); await asyncio.sleep(.7); b.sol=g('Sol')
    async def walk(k,secs): await b.press(k,secs); await asyncio.sleep(.5)
    await at(32,37,3); await walk('W',1.3); out['stairs from (32,37)']=pos(); await b.shot('wild_stairs')
    await at(29,36,3); await walk('W',.6); out['terrace blocks (29,35)']=pos()
    await at(41,35,3); await walk('W',1.6); out['tunnel, key held -> (20,18)']=pos(); await b.shot('wild_tunnel')
    await walk('W',.2); await asyncio.sleep(.8); out['press again -> (41,35)']=pos()
    await at(21,18,3); await walk('W',.2); await asyncio.sleep(.8); out['other side -> (42,35)']=pos(); await walk('S',.3); out['walks on south']=pos()
    p.go(1,37,11,3); await asyncio.sleep(.8); await walk('W',.5); await asyncio.sleep(.6); out['bodega door']=pos(); await walk('S',1.0); out['bodega out']=pos()
    for n,x,y in(('pond',18,27),('summit',44,19),('ridge',50,30),('grove',15,16)): await at(x,y,0); await b.shot('wild_'+n)
    b.sol=g('Sol')
    await at(26,28,0); await b.shot('wild_shrub')
    p.start_battle(6,3,0); e=time.time()+8
    while (g('Mode')!=2 or g('Phase')==0) and time.time()<e: await asyncio.sleep(.1)
    await b.shot('wild_battle'); out['battle']=(g('Mode'),g('Phase'))
    t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(2); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

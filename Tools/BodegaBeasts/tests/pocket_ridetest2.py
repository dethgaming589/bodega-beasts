import asyncio,time,shutil,json
async def run(unreal,call_tool,src):
    out={}; d=unreal.get_default_object(unreal.load_asset('/Game/WildsparkPocket/Blueprints/BP_PocketSave').generated_class())
    try: await asyncio.wait_for(go(unreal,call_tool,src,out,d),80)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    d.set_editor_property('DayN',0); d.set_editor_property('TimeMin',0.0)
    return out
async def go(unreal,call_tool,src,out,d):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; sav=src+'../SaveGames/WildsparkPocket.sav'
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    def own():
        R=g('Rides')
        for i in range(5): R[i]=1
    own(); T=json.load(open(src+'pocket/tables.json'))['SolT'][8]
    x=next(x for x in range(4,60) if any(T[y*64+x]=='w' and T[(y+1)*64+x]=='w' and T[(y-1)*64+x] in '.p' for y in range(4,44)))
    y=next(y for y in range(4,44) if T[y*64+x]=='w' and T[(y+1)*64+x]=='w' and T[(y-1)*64+x] in '.p')
    p.go(8,x,y-1,0); await asyncio.sleep(1.2); await b.press('S',.6); await asyncio.sleep(.4); out['afloat']=(g('Afloat'),g('PX'),g('PY'))
    for k in 'DAWS':
        await b.press(k,.15); await asyncio.sleep(.35); await b.shot('ride_boat'+k)
    p.go(8,x,y-1,0); await asyncio.sleep(.8); await b.press('Tab'); [await b.press('S') for _ in range(5)]; await b.press('E'); [await b.press('D') for _ in range(3)]; await b.press('E'); await asyncio.sleep(.8); await b.shot('ride_fly'); await asyncio.sleep(3); out['landed']=(g('Mode'),g('Area'))
    shutil.copy2(src+'pocket/user_save7/WildsparkPocket.sav',sav); d.set_editor_property('DayN',7); d.set_editor_property('TimeMin',22.0*60); p.load_game(); own()
    p.go(1,14,14,0); await asyncio.sleep(3); await b.press('R'); await b.press('R'); await b.press('R'); await b.press('D',.1); await asyncio.sleep(.4); await b.shot('ride_night')
    t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

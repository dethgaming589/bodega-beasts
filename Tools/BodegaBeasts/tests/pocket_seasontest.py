import asyncio,time,shutil
async def run(unreal,call_tool,src):
    out={}; d=unreal.get_default_object(unreal.load_asset('/Game/WildsparkPocket/Blueprints/BP_PocketSave').generated_class())
    try: await asyncio.wait_for(go(unreal,call_tool,src,out,d),85)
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
    out['fresh']=(g('Mode'),g('DayN'),round(g('TimeMin')),g('Season'))
    t0=g('TimeMin'); t=time.time(); await asyncio.sleep(2); out['minutes per second']=round((g('TimeMin')-t0)/(time.time()-t),2)
    def when(day,hour): shutil.copy2(src+'pocket/user_save7/WildsparkPocket.sav',sav); d.set_editor_property('DayN',day); d.set_editor_property('TimeMin',hour*60.0); p.load_game()
    async def at(a,x,y): p.go(a,x,y,0); await asyncio.sleep(1.0)
    for n,day,hour,a,x,y in(('spring_day',1,10,0,32,40),('spring_night',1,23,0,32,40),('summer_dusk',3,18.6,1,32,10),('summer_night',3,22,1,32,10),('autumn_day',5,12,2,32,24),('autumn_dawn',5,6.2,0,24,21),('winter_day',7,13,5,34,24),('winter_night',7,1,0,18,27)):
        when(day,hour); await at(a,x,y); out[n]=(g('Season'),round(g('Night'),2),round(g('Warm'),2)); await b.shot('sea_'+n)
    when(8,23.96); await asyncio.sleep(3); out['midnight after day 8']=(g('DayN'),round(g('TimeMin')),g('Season'))
    when(7,23); await at(0,32,40); p.start_battle(6,3,0); e=time.time()+8
    while (g('Mode')!=2 or g('Phase')==0) and time.time()<e: await asyncio.sleep(.1)
    await b.shot('sea_battle_night'); t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(1.5); out['battle fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

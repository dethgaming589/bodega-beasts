import asyncio,time,shutil,collections
async def run(unreal,call_tool,src,bed):
    out={}; d=unreal.get_default_object(unreal.load_asset('/Game/WildsparkPocket/Blueprints/BP_PocketSave').generated_class())
    try: await asyncio.wait_for(go(unreal,call_tool,src,out,d,bed),70)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    d.set_editor_property('DayN',0); d.set_editor_property('TimeMin',0.0)
    return out
async def go(unreal,call_tool,src,out,d,bed):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; sav=src+'../SaveGames/WildsparkPocket.sav'
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    def when(day,hour): shutil.copy2(src+'pocket/user_save7/WildsparkPocket.sav',sav); d.set_editor_property('DayN',day); d.set_editor_property('TimeMin',hour*60.0); p.load_game()
    clock=lambda:(g('DayN'),round(g('TimeMin')/60,1),g('Season'))
    when(2,22.5); p.go(0,32,40,0); await asyncio.sleep(1); await b.shot('sea_clock')
    for n in('sleep at 10:30 PM','nap at 7 AM'):
        for face,(dx,dy) in enumerate(((0,-1),(1,0),(-1,0),(0,1))):       # stand beside the bed, facing it
            p.go(3,bed[0]+dx,bed[1]+dy,(0,2,1,3)[face]); await asyncio.sleep(.7); before=clock(); await b.press('E'); await asyncio.sleep(.2)
            if g('Mode')==3 and ('bed' in g('Line') or 'sleep' in g('Line')): break
        line=g('Line'); await b.talk(); out[n]=(before,clock(),line[:44])
    p.save_game(); a=clock(); d.set_editor_property('DayN',0); d.set_editor_property('TimeMin',0.0); p.load_game(); out['saved and loaded']=(a,clock())
    ZA,ZN=list(g('ZoneA')),list(g('ZoneN')); fam=lambda k:next(('meadow pond amber grove summit city'.split()[i] for i in range(6) if ZA[i]<=(k-5)//3<ZA[i]+ZN[i]),'other') if k>=5 else 'guardian'
    for n,day,hour in(('spring noon',1,12),('spring midnight',1,23.5),('winter noon',7,12)):
        when(day,hour); p.go(0,38,28,0); await asyncio.sleep(.8); c=collections.Counter()
        for _ in range(1500):
            f=g('Mode'); p.arrive()
            if g('Mode')!=f or f in(2,5): c[fam(g('FoeS'))]+=1; p.go(0,38,28,0)
        out[n]=dict(c)

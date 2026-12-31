import asyncio,shutil,collections
async def run(unreal,call_tool,src):
    out={}; d=unreal.get_default_object(unreal.load_asset('/Game/WildsparkPocket/Blueprints/BP_PocketSave').generated_class())
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; sav=src+'../SaveGames/WildsparkPocket.sav'
    try:
        ZA,ZN=list(g('ZoneA')),list(g('ZoneN'))
        fam=lambda k:next(('meadow pond amber grove summit city'.split()[i] for i in range(6) if ZA[i]<=(k-5)//3<ZA[i]+ZN[i]),'other') if k>=5 else 'first five'
        for n,day,hour in(('spring noon',1,12),('spring midnight',1,23.5),('summer noon',3,12),('autumn noon',5,12),('winter noon',7,12)):
            shutil.copy2(src+'pocket/user_save7/WildsparkPocket.sav',sav); d.set_editor_property('DayN',day); d.set_editor_property('TimeMin',hour*60.0)
            p.load_game(); p.go(0,38,28,0); await asyncio.sleep(.5); c=collections.Counter(); last=g('FoeS')
            for _ in range(1500):
                p.arrive(); f=g('FoeS')
                if f!=last: c[fam(f)]+=1; last=f
            out[n]=dict(c)
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-500:]
    d.set_editor_property('DayN',0); d.set_editor_property('TimeMin',0.0); out['defaults']=(d.get_editor_property('DayN'),d.get_editor_property('TimeMin')); return out

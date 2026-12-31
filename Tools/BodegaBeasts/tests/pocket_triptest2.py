import asyncio,shutil
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_triptest.py').read(),ns); go=ns['run']; out={}
    ns2={}; exec(open(src+'pocket_bot.py').read(),ns2); b=ns2['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    sav=src+'../SaveGames/WildsparkPocket.sav'; d=unreal.get_default_object(p.get_class())
    if g('Mode')==11: await b.press('X'); await asyncio.sleep(.6)
    await b.press('E'); await asyncio.sleep(1.2)
    try:
        def when(day,h): shutil.copy2(src+'pocket/user_save7/WildsparkPocket.sav',sav); d.set_editor_property('DayN',day); d.set_editor_property('TimeMin',h*60.0); p.load_game()
        for tag,day,h,dest,skip in (('ta',5,11,9,False),('tp',1,10,11,False),('tk',5,11,12,True)):
            when(day,h); c=g('Coins'); await asyncio.sleep(.3); out[tag+' clock']=(g('DayN'),round(g('TimeMin')/60,1),g('Season'))
            out[tag]=await go(unreal,call_tool,src,dest,tag,skip)
    finally:
        d.set_editor_property('DayN',0); d.set_editor_property('TimeMin',0.0)
    return out

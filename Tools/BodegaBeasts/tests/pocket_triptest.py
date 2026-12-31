import asyncio,time
async def run(unreal,call_tool,src,dest,tag,skip=False):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    if g('Mode')==11: await b.press('X'); await asyncio.sleep(.6)
    if g('Mode')==0: await b.press('E'); await asyncio.sleep(1.2)
    for _ in range(30):
        if g('Mode') not in (3,12): break
        await b.press('X' if g('Mode')==12 else 'E')
    out['from']=(g('Mode'),g('Area'),g('PX'),g('PY'),g('Coins'))
    b.p.call_method('OpenMap'); await asyncio.sleep(.2)
    for _ in range(16):
        if g('Cursor')==dest: break
        await b.press('D',.03)
    tr=g('Trophies'); keep=list(tr)
    for i in range(10): tr[i]=1
    out['map']=(g('Mode'),g('Cursor'),g('Fare')); await b.press('E'); out['trip']=(g('Mode'),g('Slot'),g('Fare'))
    for i in range(10): tr[i]=keep[i]
    if skip:
        await asyncio.sleep(.9); await b.press('X'); await asyncio.sleep(.4); out['skipped']=(g('Mode'),g('Area'),round(g('TripT'),1))
    else:
        for n,t in enumerate((1.3,3.6,5.2,7.4,8.8)):
            while g('TripT')<t and g('Mode')==18: await asyncio.sleep(.01)
            unreal.AutomationLibrary.take_high_res_screenshot(1152,648,src+f'pocket/{tag}{n}.png')
            if n==1:
                f=unreal.SystemLibrary.get_frame_count(); q=time.time(); await asyncio.sleep(.9); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-q))
        for _ in range(60):
            if g('Mode')!=18: break
            await asyncio.sleep(.1)
    await asyncio.sleep(.3); out['end']=(g('Mode'),g('Area'),g('PX'),g('PY'),g('Coins'),g('TripHide'),g('TripFull'))
    return out

"""Wheels turn while a ride moves and stop when it stops."""
import asyncio,time
async def run(unreal,call_tool,src,_=0):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    for n in range(200):
        if g('Mode')==1: break
        await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and n%3==0 else 'E',.02); await S(.04)
    for i in range(5): g('Rides')[i]=1
    T=g('Sol'); out['rides']={}
    b.p.call_method('Go',(1,24,13,2)); await S(1.0)
    for want in (1,2,3):
        for n in range(6):
            if g('Ride')==want: break
            await b.press('R'); await S(.15)
        b.p.call_method('Go',(1,24,13,2)); await S(.9); b.G.set_global_time_dilation(b.w,.05); shots=[]; seen=set()
        asyncio.ensure_future(b.press('D',1.6)); e=time.time()+2.2
        while time.time()<e and len(shots)<4:
            f=int(4*g('MoveT'))%4 if g('Moving') else 0
            if f not in seen and g('Moving'): seen.add(f); n='sp_%d_%d'%(want,f); shots.append(n); unreal.AutomationLibrary.take_high_res_screenshot(1152,648,src+'pocket/'+n+'.png')
            await S(.02)
        b.G.set_global_time_dilation(b.w,1.0); await S(.5); out['rides'][want]=(g('Ride'),sorted(seen),g('Moving'),(g('PX'),g('PY')))
    return out

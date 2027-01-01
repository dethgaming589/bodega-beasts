"""The battle crosshair: shown on several arenas, colored by whether it would hit, and still catching."""
import asyncio,time
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; S=asyncio.sleep; out={}
    async def until(f,t=6):
        e=time.time()+t
        while time.time()<e and not f(): await S(.01)
        return f()
    dil=lambda v:b.G.set_global_time_dilation(b.w,v)
    if g('Mode') in (0,11):
        await b.press('X'); await S(.5); await b.press('E'); await S(1)
    for _ in range(150):
        if g('Mode')==1: break
        await b.press('X' if g('Mode') in (12,4,8) else 'E',.02); await S(.03)
    out['mode']=g('Mode')
    far=lambda:(g('AimX')**2+g('AimY')**2)**.5
    for n,arena in enumerate((0,2,5)):
        p.heal_team(); p.start_battle(203,3,arena); await until(lambda:g('Mode')==2)
        e=time.time()+10
        while g('Phase')!=1 and time.time()<e: await b.press('E',.02); await S(.04)
        await b.choose(3); await S(.3)
        if g('Phase')==7: await b.press('E'); await S(.2)
        out['phase%d'%arena]=g('Phase')
        await until(lambda:far()>50); dil(.005); out['miss%d'%arena]=round(far()); await b.shot('cr_miss%d'%arena); dil(1)
        await until(lambda:far()<14); dil(.005); out['hit%d'%arena]=round(far()); await b.shot('cr_hit%d'%arena); dil(1)
        if n==0:
            await until(lambda:far()<16 and g('Aimed')>.3); t=g('Mode'); await b.press('E',.02); await S(.3); out['fired']=(g('Phase'),str(g('Line'))[:60])
            await S(1.5)
    return out

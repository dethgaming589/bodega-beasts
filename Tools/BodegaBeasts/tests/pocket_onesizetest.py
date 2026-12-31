import asyncio
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; until=ns['until']; out={}; q=g('TTest')
    def m(): return (g('Mode'),round(g('TCell'),2),round(g('TMid'),1),round(g('TBig'),1))
    async def arrow(d):
        c=g('TCell'); dx,dy=dict(R=(1,0),L=(-1,0),U=(0,-1),D=(0,1))[d]
        q.resize(0); q.append((5+1.5*c+dx*c)*g('TS')); q.append((g('TH')-g('TMid')+dy*c)*g('TS')); await S(.09); q.resize(0); await S(.2)
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    await S(.4); await b.press('E'); await S(.5); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    if not g('TOn'): await ns['menu'](b,g,14); await S(.2); await b.press('X'); await S(.3)
    out['walk']=m(); await b.press('Tab'); await S(.3); out['menu']=m(); r=[g('Cursor')]
    for d in 'DDRU': await arrow(d); r.append(g('Cursor'))
    out['menu arrows']=r; await b.shot('os_menu'); await b.press('X'); await S(.3)
    for i in range(8):
        await ns['ready'](b,g,p); await ns['menu'](b,g,i); await S(.4); out['item%d'%i]=m()
        if i in (0,3): await b.shot('os_item%d'%i)
        for _ in range(3):
            if g('Mode')!=1: await b.press('X'); await S(.2)
    await ns['ready'](b,g,p); p.start_battle(5,12,0); await S(.2); out['intro']=m(); await until(lambda:g('Phase')==1,14); await S(.3); out['battle']=m()
    r=[g('Cursor')]
    for d in 'RDLU': await arrow(d); r.append(g('Cursor'))
    out['battle arrows']=r; await ns['nav'](b,g,4); await b.press('E'); await S(.3); out['team']=(g('Phase'),m()); r=[g('Cursor')]
    for d in 'DRUL': await arrow(d); r.append(g('Cursor'))
    out['team arrows']=r; out['sizes']=sorted({v[1] for k,v in out.items() if k in('walk','menu','intro','battle') or k.startswith('item')}); return out

import asyncio
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; until=ns['until']; q=g('TTest')
    async def raw(u,w,t=.2): q.resize(0); q.append(u*g('TS')); q.append(w*g('TS')); await S(.09); q.resize(0); await S(t)
    async def tap(x,y): await raw(x+.5*(g('TW')-384),y+.5*(g('TH')-216))
    async def arrow(d):
        c=g('TCell'); dx,dy=dict(R=(1,0),L=(-1,0),U=(0,-1),D=(0,1))[d]; await raw(5+1.5*c+dx*c,g('TH')-g('TUp')-1.5*c+dy*c)
    await S(.6)
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    await S(.4); await b.press('E'); await S(.4); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8); await ns['menu'](b,g,14); await S(.2); out['walk']=0
    await b.press('X'); await S(.4); out['walk']=(g('TCell'),g('TUp')); await b.shot('gl_walk')
    p.start_battle(5,12,0); await until(lambda:g('Phase')==1,14); await S(.3); out['size']=(g('TW'),g('TH'),g('TCell'),g('TUp')); r=[g('Cursor')]
    for d in 'RDLU': await arrow(d); r.append(g('Cursor'))
    out['fight arrows']=r; await b.shot('gl_fight'); await tap(220,183); out['moves']=g('Phase'); await b.shot('gl_moves'); await tap(30,181); out['first move']=(g('Chosen'),g('Phase'))
    await until(lambda:g('Phase')==1 or g('Mode')!=2,14); await tap(280,199); out['team']=(g('Phase'),g('TCell'),g('TUp')); await b.press('X'); await ns['until'](lambda:g('Phase')==1,3)
    for _ in range(10):
        if g('Mode')!=2: break
        if g('Phase')==1: await tap(338,199)
        await S(.4); await tap(190,190)
    await ns['ready'](b,g,p); await ns['menu'](b,g,9); await S(.6); out['title']=(g('Mode'),g('TCell'),g('TUp')); r=[g('Cursor')]
    for d in 'DDU': await arrow(d); r.append(g('Cursor'))
    out['title arrows']=r; await b.shot('gl_title'); return out

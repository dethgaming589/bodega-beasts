import asyncio
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; q=g('TTest')
    async def tap(x,y,w=.2):
        q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(w)
    await S(.6)
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    await S(.5); await b.press('E'); await S(.3)
    while g('Cursor')!=0: await b.press('W')
    await b.press('E'); await S(.4); out['slot']=(g('SaveN'),g('PlayerN')); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    for _t in range(3):
        if g('TOn'): break
        await ns['menu'](b,g,14); await S(.3)
    await S(.1); await b.press('X'); await S(.3)
    p.open_trial(2); await S(.6); await b.shot('tp_code0'); await tap(26+88+15,28); await tap(26+88+15,28); await tap(26+44+15,28); await tap(26+15,55); out['code']=(g('PKind'),g('PB')); await tap(300,100); out['tries']=g('Moves'); await b.shot('tp_code'); await b.press('X'); await S(.3)
    g('PLevel')[0]=70; g('Ruins')[3]=0; p.ruin(3); await S(.8)
    for _ in range(8):
        if g('Mode')!=3: break
        await b.press('E',.03); await S(.1)
    n=g('PN'); z=192/n; c=g('PB'); t=c-1 if c%n else c+1; m=g('Mode')
    await tap(14+z*(t%n+.5),12+z*(t//n+.5)); out['slide']=(m,c,t,g('PB'),g('Moves')); await b.shot('tp_slide')
    far=(t+2*n)%(n*n); await tap(14+z*(far%n+.5),12+z*(far//n+.5)); out['far tap']=(far,g('PB'),g('Moves')); return out

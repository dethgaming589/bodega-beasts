import asyncio
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; q=g('TTest'); out={}
    async def raw(u,w): q.resize(0); q.append(u*g('TS')); q.append(w*g('TS')); await S(.09); q.resize(0); await S(.25)
    async def tap(x,y): await raw(x+.5*(g('TW')-384),y+.5*(g('TH')-216))
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    await S(.4); await b.press('E'); await S(.5); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    for k,x in (('SSpecies',None),('SLevel',9),('SXP',0),('SHP',20),('SNick','')):
        z=g(k); z.resize(0)
        for i in range(40): z.append(i if x is None else x)
    for _t in range(3):
        if g('TOn'): break
        await ns['menu'](b,g,14); await S(.3)
    await S(.1); await b.press('X'); await S(.3); out['touch']=g('TOn')
    await ns['menu'](b,g,3); await S(.3); r=[g('Page')]
    for x in (360,290,290,360): await tap(x,9); r.append(g('Page'))
    out['pages']=r; own=list(g('SHP')); await raw(24,22); out['R button']=(g('SortBy'),g('Msg'))
    await b.press('R'); await S(.2); await raw(g('TW')-4-.5*g('TBig'),22); out['TAB button']=(list(g('SHP'))==own,g('Msg'),g('Mode'),g('Sub'))
    return out

import asyncio,time,traceback
async def body(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; until=ns['until']; out={}
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    await S(.4); await b.press('E'); await S(.5); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    R=('SSpecies','SLevel','SXP','SHP','SNick'); full=lambda:list(zip(*[list(g(a)) for a in R])); N=D['Names']
    for i,w in ((3,'zed'),(7,'Bo'),(40,'Bo Peep'),(60,'amber')): g('SNick')[i]=w
    own=full(); await ns['menu'](b,g,3); await S(.3); n=len(own); last=n//40; out['start']=(g('Mode'),g('Sub'),n,last)
    # paging with the left edge
    r=[]
    while g('GC')!=0: await b.press('A',.03); await S(.03)
    for _ in range(3):
        await b.press('A',.03); await S(.05); r.append((g('Page'),g('GC')))
        while g('GC')!=0: await b.press('A',.03); await S(.03)
    out['back pages']=r
    await b.press('A',.03); await S(.05); 
    while g('GC')!=9: await b.press('D',.03); await S(.03)
    await b.press('D',.03); await S(.05); out['forward from last']=(g('Page'),g('GC')); await b.shot('un_meadow')
    key={1:lambda x:-x[1],2:lambda x:(N[x[0]].lower(),-x[1]),3:lambda x:(0,x[4].lower(),'') if x[4] else (1,N[x[0]].lower(),-x[1]),4:lambda x:(x[0],-x[1]),0:lambda x:T['Elem'][x[0]] if 'Elem' in T else 0}
    for k in (1,2,3,4,0):
        t=time.time(); await b.press('R'); await S(.25); c=full(); ks=[key[k](x) for x in c]
        out['sort%d'%k]=(g('SortBy')==k,ks==sorted(ks),sorted(c)==sorted(own),g('Msg'))
        if k==3: out['nick first']=[x[4] for x in c[:5]]; await b.shot('un_nick')
    await b.press('S',.03); await S(.1); await b.shot('un_hint'); await b.press('Tab'); await S(.3); out['undo']=(full()==own,g('Mode'),g('Sub'),g('Msg'),len(g('Und')))
    # undo is off after someone is moved
    await b.press('R'); await S(.2); await ns['nav'](b,g,0,0)
    while g('GC')!=2: await b.press('D',.03); await S(.03)
    await b.press('E'); await S(.1); await b.press('D',.03); await S(.05); await b.press('E'); await S(.15); out['moved']=(g('Picked'),len(g('Und')))
    await b.press('Tab'); await S(.3); out['tab closes']=(g('Mode'),g('Sub'))
    return out
async def run(*a):
    try: return await body(*a)
    except Exception: return traceback.format_exc()[-1200:]

import asyncio,time,json
async def run(unreal,call_tool,src,part,limit=70):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-700:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; T=json.load(open(src+'pocket/tables.json'))
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    if g('Mode') in (0,11):
        await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2); out['old save']=(g('Mode'),len(g('Beat')),g('Area'),list(g('PLevel')))
        for i in range(14):
            if g('Mode')!=7: break
            await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    async def team(lv):
        for a,v in (('PSpecies',(16,31,88,97,40,67)),('PLevel',[lv]*6),('PXP',[0]*6),('PHP',[40]*6)):
            q=g(a); q.resize(6)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def at(a,x,y,d,w=.35): p.go(a,x,y,d); await asyncio.sleep(w)
    npc=[i for i in range(75,94)]; where=lambda j:(T['NA'][75+j],T['NX'][75+j],T['NY'][75+j])
    async def meet(j,w=.35):
        a,x,y=where(j); s=T['SolT'][a]
        dx,dy,d=next(q for q in((0,1,3),(-1,0,2),(1,0,1),(0,-1,0)) if s[(y+q[1])*64+x+q[0]]=='.'); await at(a,x+dx,y+dy,d,w); await b.press('E',.03); await asyncio.sleep(.08); return g('Line')[:34],g('Pending'),g('TalkTo')
    async def fight(j,shot=None,lv=50):
        await team(lv); r=await meet(j); await b.talk(); ok=await until(lambda:g('Mode')==2,5)
        if shot: await until(lambda:g('Phase')==1,6) or None; await asyncio.sleep(.3); await b.shot(shot)
        music=g('Music').get_editor_property('sound').get_name(); ar=g('Arena'); c=g('Coins'); e=time.time()+26
        while g('Mode')!=1 and time.time()<e:
            if g('Mode')==2 and g('Phase')==1: 
                await b.choose(0); await asyncio.sleep(.03)
                if g('Phase')==2: await b.choose(1)
            elif g('Mode')==2 and g('Phase')==4:
                i=next((i for i,h in enumerate(g('PHP')) if i and h>0),None)
                if i is None: await b.press('X'); continue
                while g('Cursor')!=i: await b.press('S',.02)
                await b.press('E')
            else: await b.press('E',.02)
        return r,ok,music,ar,g('Coins')-c,g('Beat')[44+j],g('Mode')
    if part=='doors':
        await at(1,24,11,3,3); await b.shot('v_tower'); await b.press('E'); out['tower shut']=(g('Line')[:60],g('Mode'),g('Area')); await b.talk()
        await at(1,57,35,3); await b.shot('v_bureau'); await b.press('E'); out['bureau shut']=(g('Line')[:60],g('Area')); await b.talk()
        out['meet']=[(T['RName'][44+j],*(await meet(j,.12)),await b.press('X'),g('Mode')) for j in range(14)]
        await at(1,32,20,3,3); await b.shot('v_street')
        out['fight crew']=(await fight(1,'v_fight1'),await fight(7,'v_fight2')); await b.press('X')
        out['beaten line']=await meet(1); await b.talk()
    if part=='hq':
        for j in (0,1,2,3,7,8,9,10): g('Beat')[44+j]=1
        out['mode after']=g('Mode'),list(g('Beat'))[44:]
    if part=='hq2':
        await at(1,24,11,3,.6); await b.press('E'); await asyncio.sleep(.8); out['tower open']=(g('Area'),g('PX'),g('PY'),g('Region')); await asyncio.sleep(1.2); await b.shot('v_lobby')
        out['crane waits']=await meet(15); await b.talk(); await at(3,13,29,3); await b.press('E'); out['lift']=g('Line')[:50]; await b.talk()
        out['vault']=await fight(14); out['crane']=await fight(15,'v_crane'); out['treats']=g('Treats')
    if part=='hq3':
        await at(1,57,35,3,.6); await b.press('E'); await asyncio.sleep(.8); out['annex']=(g('Area'),g('PX'),g('PY'),g('Region')); await asyncio.sleep(1.2); await b.shot('v_annex')
        out['holt waits']=await meet(17); await b.talk(); out['marsh']=await fight(16); out['holt']=await fight(17,'v_holt')
    if part=='end':
        await at(3,13,29,3); await b.press('E'); await asyncio.sleep(1.5); out['lift']=(g('Area'),g('PX'),g('PY'),g('Region')); await b.shot('v_vault')
        out['chair']=await fight(18,'v_chair'); out['ray']=g('OwnW')[22]; out['hp left']=list(g('PHP'))
        await at(3,2,33,3); await b.press('E'); out['cage']=g('Line')[:40]; await b.talk()
        await at(3,55,46,0,.5); await b.press('S',.5); await asyncio.sleep(.6); out['leave vault']=(g('Area'),g('PX'),g('PY')); await at(3,7,34,0,.5); await b.press('S',.5); await asyncio.sleep(.6); out['leave tower']=(g('Area'),g('PX'),g('PY'))
        p.save_game(); B=list(g('Beat')); p.load_game(); out['saved']=B==list(g('Beat')) and len(B)
        await asyncio.sleep(2); t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

import asyncio,time,json
async def run(unreal,call_tool,src,part,limit=75):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-700:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; T=json.load(open(src+'pocket/tables.json')); log=out.setdefault('scenes',[])
    async def until(f,t=2):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    async def scene(n,full=False,shots=()):         # wait for scene n, read or skip it
        ok=await until(lambda:g('Mode')==12 and g('Story')==n); r=[n,ok,g('CardT')>0]
        if not ok: log.append(r+[g('Mode'),g('Story'),g('Region'),g('Area')]); return False
        if g('CardT')>0:
            await asyncio.sleep(.8)
            if 'card' in shots: await b.shot('st_card%d'%n)
            await b.press('E')
        if full:
            seen=0; a=g('SLn')
            while g('Mode')==12 and g('Story')==n:
                L=g('SLn')
                if L-a in shots: p.set_editor_property('QT',9.0) if False else await b.press('E',.03); await asyncio.sleep(.1); await b.shot('st_%d_%d'%(n,L-a))
                seen=L-a+1; await b.press('E',.02)
            r.append(seen==T['BFirst'][n+1]-T['BFirst'][n])
        else: await b.press('X',.03)
        r.append(g('Story')==n+1); log.append(r); return True
    if part=='new':
        await b.press('X'); await asyncio.sleep(.4); out['old save']=g('Story')
        p.new_game(); await asyncio.sleep(.3); await b.press('W'); await b.press('E'); await asyncio.sleep(.1); out['after style']=g('Mode')
        await scene(0,True,('card',2,5,8)); await b.shot('st_goal'); out['saved']=g('Story')
        await b.press('Tab'); await asyncio.sleep(.1); await b.shot('st_menu'); await b.press('W'); await b.press('W'); await b.press('E'); await asyncio.sleep(.1); await b.shot('st_journal'); await b.press('X'); out['cursor']=(g('Sub'),g('Cursor')); await b.press('X')
        await asyncio.sleep(.5); out['waits']=(g('Mode'),g('Story'))
        for a,x in (('PSpecies',11),('PLevel',5),('PXP',0),('PHP',20)): g(a).append(x)
        await scene(1,True); g('Beat')[44]=1; await scene(2); p.go(1,33,3,0); await scene(3,True,(1,)); 
        p.go(3,55,20,3); await scene(4,True,(1,)); g('Beat')[45]=1; await scene(5); g('Beat')[51]=1; await scene(6)
    if part=='mid':
        tr=g('Trophies')
        def badges(n):
            for i in range(n): tr[i]=1
            p.refresh()
        badges(1); await scene(7,True,(0,)); badges(3); await scene(8)
        for i in (46,47): g('Beat')[i]=1
        out['three crew waits']=(await asyncio.sleep(.4),g('Mode'),g('Story'))[1:]; g('Beat')[48]=1; await scene(9,True)
        for i in (52,53,54): g('Beat')[i]=1
        await scene(10); badges(6); await scene(11); p.go(19,10,9,0); await scene(12,True,(1,)); 
        for n,i in ((13,58),(14,60),(15,59),(16,61)): g('Beat')[i]=1; await scene(n,n in(15,16),(5,) if n==15 else ())
        p.go(3,13,29,3); await asyncio.sleep(.6); await b.press('E'); await asyncio.sleep(.1); out['lift too early']=(g('Line')[:60],g('Region')); await b.talk()
        badges(10); await scene(17,True)
        p.go(3,13,29,3); await asyncio.sleep(.6); await b.press('E'); await asyncio.sleep(.2); await scene(18,True,('card',2)); g('Beat')[62]=1; await scene(19,True,(3,))
    if part=='end':
        for n,i in ((20,10),(21,11),(22,12)): g('Beat')[i]=1; await scene(n,True)
        p.go(18,47,45,3); await asyncio.sleep(.5); out['cave region']=g('Region'); await scene(23,True,(2,)); g('Beat')[43]=1; await scene(24,True,('card',4)); g('Dex')[4]=1; await scene(25,True)
        R=g('Ruins')
        for i in range(19): R[i]=2
        await asyncio.sleep(.4); out['nineteen waits']=(g('Mode'),g('Story')); R[19]=1; await scene(26,True); await asyncio.sleep(.3); out['finished']=(g('Mode'),g('Story'))
        p.save_game(); p.load_game(); out['loaded']=g('Story'); await b.press('Tab'); await b.press('W'); await b.press('W'); await b.press('E'); await b.press('A'); await asyncio.sleep(.1); await b.shot('st_journal2'); await b.press('X'); await b.press('X')
        await asyncio.sleep(1); t=time.time(); f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

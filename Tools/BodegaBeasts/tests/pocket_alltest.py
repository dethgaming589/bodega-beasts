import asyncio,json,time
async def run(unreal,call_tool,src,part):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),55)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    T=json.load(open(src+'pocket/tables.json')); S=asyncio.sleep
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await S(.02)
        return f()
    async def lead(sp,lv): g('PSpecies')[0]=sp; g('PLevel')[0]=lv; p.heal_team()
    async def fast(f,t=6):
        e=time.time()+t
        while time.time()<e and not f(): await b.press('E'); await S(.03)
        return f()
    if part=='ambush':
        await b.press('X'); await S(.5); await b.press('E'); await S(.8)
        for i in range(14):
            if g('Mode')!=7: break
            await b.press('W' if i==0 else 'E'); await S(.15)
        out['story']=g('Story')
        # before the story reaches chapter 1, nobody ambushes
        for _ in range(8):
            if g('Mode')==12: await b.press('X')
            await S(.1)
        await lead(16,20)
        # Dana stands at (32,19) in the city, looking down the avenue
        async def walk(area,x,y,d,k,n=3):
            p.go(area,x,y,d); await S(.9)
            for _ in range(n):
                if g('Mode')!=1: break
                await b.press(k,.16); await S(.12)
        out['start']=(g('Story'),g('Mode'))
        await walk(1,32,25,3,'W',2); out['early']=(g('Mode'),g('Story'))
        for i in range(44,63): pass
        # reach story 2 through real triggers: beat Finch flag
        g('Beat')[44]=1
        for _ in range(60):
            if g('Story')>=3 and g('Mode')==1: break
            if g('Mode')==12: await b.press('X')
            await S(.05)
        out['story now']=(g('Story'),g('Mode'))
        await walk(1,32,26,3,'W',4); 
        out['spotted']=(g('Mode'),g('AmbI'),g('AmbD'),g('PX'),g('PY'))
        await S(.25); await b.shot('am_1'); await S(.55); await b.shot('am_2')
        await until(lambda:g('Mode')==3,3); await S(.3); await b.shot('am_3')
        await fast(lambda:g('QI')==1 and g('QT')>90,3); await b.press('X'); await S(.15); out['X ignored']=g('Mode')==3
        await fast(lambda:g('Mode')==2,5); out['duel']=(g('Duel'),g('Mode'),g('Trap'))
    async def idle():
        for _ in range(80):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode') in (12,4,8) else 'E',.02); await S(.03)
    async def fight(limit=25):
        e=time.time()+limit
        while g('Mode')!=1 and time.time()<e:
            if g('Mode')==2 and g('Phase')==1:
                await b.choose(0); await S(.03)
                if g('Phase')==2: await b.press('E')
            else: await b.press('E',.02)
    async def equip(n):
        await b.press('Tab'); await S(.12); await b.press('S'); await S(.05); await b.press('E'); await S(.12)
        e=time.time()+3
        while g('Cursor')!=n and time.time()<e: await b.press('D' if (n-g('Cursor'))%36>=6 else 'S',.02); await S(.02)
        await b.press('E'); await S(.1)
    if part=='arms':
        await idle(); await S(.8); out['back at post']=g('AmbI')
        g('Beat').resize(63)
        await idle(); out['own len']=len(g('OwnW'))
        for i in range(36): g('OwnW')[i]=1
        await equip(27); out['equip']=(g('Weapon'),g('Msg')); await b.shot('gr_a')
        await b.press('X'); await b.press('X'); await S(.1)
        for n,(w,d) in enumerate(((None,6),(35,3),(33,11))):
            await idle()
            if w is not None: await equip(w); await (b.shot('gr_b') if n==1 else S(0)); await b.press('X'); await b.press('X'); await S(.1); await idle()
            await lead(16,50); p.start_duel(d); await until(lambda:g('Mode')==2,4); await fastphase(g,b,S)
            await S(.25); await b.shot('ar_%d'%n)
            await b.choose(1); await S(.1); await b.press('E',.02)
            ok=False; e=time.time()+7
            while time.time()<e and not ok:
                if g('Phase')==0 and g('BtlFx') in (11,12):
                    await until(lambda:g('FxT')>.16,1); ok=True; await b.shot('ar_%dx'%n)
                elif g('Phase')==0 and g('QT')>1.12: await b.press('E',.02)
                elif g('Phase') in (2,5): await b.press('E',.02); await S(.05)
                await S(.01); out['w%d'%n]=(ok,g('Weapon'),g('BtlFx'),round(g('FxT'),2))
            ok=False; e=time.time()+3
            while time.time()<e:
                if g('BtlFx')==15 and g('FxT')<.3: await b.shot('ar_%dr'%n); ok=True; break
                if g('QT')>.7: await b.press('E',.02)
                if g('Phase')==1: break
                await S(.01)
            out['r%d'%n]=ok
            await fight(9); out['end%d'%n]=(g('Mode'),g('Beat')[d-1])
    if part=='shop':
        await idle()
        for i in range(24,36): g('OwnW')[i]=0
        n=T['SId'].index(6); k=T['SKey'][n]; a,x,y=k//4096,k%64,k//64%64; out['at']=(a,x,y)
        p.go(a,x,y+1,3); await S(.9); await b.press('E'); await S(.2); out['mode']=(g('Mode'),g('Shop'))
        for _ in range(12): await b.press('S',.02); await S(.03)
        await b.shot('gr_c'); c=g('Coins'); await b.press('E'); await S(.1); out['buy']=(g('Cursor'),c,g('Coins'),g('Msg'))
        for _ in range(4): await b.press('S',.02); await S(.03)
        await b.shot('gr_d'); out['last']=g('Cursor'); await b.press('S'); out['wraps']=g('Cursor')
        f=unreal.SystemLibrary.get_frame_count(); q=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-q))
    if part=='pics':
        for _ in range(60):
            if g('Mode')==1: break
            await b.press('X'); await S(.05)
        g('Trophies')
        done={}
        want={T['BFirst'][q]+l:n for q,l,n in ((12,1,1),(15,4,2),(17,3,3),(18,2,4),(19,1,5),(24,5,6),(25,0,7),(26,1,8))}
        out['from']=(g('Story'),g('Mode'))
        for i in range(63): g('Beat')[i]=1
        for i in range(20): g('Ruins')[i]=2
        for i in range(15): g('Trophies')[i]=1
        g('Dex')[4]=1; p.refresh(); p.go(19,8,8,0); await S(.5)
        e=time.time()+48
        while time.time()<e and len(done)<len(want):
            if g('Mode')==1: await S(.05); continue
            if g('Mode')!=12: await b.press('E'); continue
            n=g('SLn')
            if g('CardT')<=0 and n in want and n not in done:
                await S(.12); await b.press('E'); await S(.12); await b.shot('pc_%d'%want[n]); done[n]=(g('Story'),g('Line')[:24])
            # scenes without a wanted line are skipped
            left=[k for k in want if g('SLn')<=k<g('SEnd') and k not in done]
            await b.press('E' if left or g('CardT')>0 else 'X',.02)
        out['pics']=done; out['story']=g('Story')
async def fastphase(g,b,S):
    for _ in range(80):
        if g('Mode')==2 and g('Phase')==1: return
        await b.press('E',.02); await S(.03)

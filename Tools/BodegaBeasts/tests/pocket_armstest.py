import asyncio,time
async def run(unreal,call_tool,src,part,limit=75):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    music=lambda:g('Music').get_editor_property('sound').get_name() if g('Music') else None
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    async def team(lv):
        for a,v in (('PSpecies',(14,26,8,95,20,40)),('PLevel',[lv]*6),('PXP',[0]*6),('PHP',[40]*6)):
            q=g(a); q.resize(6)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def leave():
        for _ in range(400):
            if g('Mode')==1: break
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            elif g('Mode')==7: await b.press('W'); await b.press('E')
            else: await b.press('E',.02)
    async def ready(): await until(lambda:g('Mode')==2,4); return await wait(lambda:g('Phase')==1)
    async def wait(f):
        for _ in range(200):
            if f(): return True
            await b.press('E',.02)
    async def weapon(i): g('OwnW')[i]=1; p.set_editor_property('Weapon',i) if False else None
    await leave()
    if part=='gear':
        out['own']=len(g('OwnW'))
        for i in range(24): g('OwnW')[i]=1
        await b.press('Tab'); await asyncio.sleep(.1); await b.press('S'); await b.press('E'); await asyncio.sleep(.1)
        for i in range(24):
            if g('Cursor')!=i: out.setdefault('bad',[]).append((i,g('Cursor')))
            await b.press('E')
            if g('Weapon')!=i: out.setdefault('badw',[]).append((i,g('Weapon')))
            if i in(2,20): await b.shot('x_gear%d'%i)
            await b.press('S')
        out['wrap']=g('Cursor'); await b.press('D'); await b.press('D'); await b.press('D'); out['page']=g('Cursor'); await b.press('A'); out['left']=g('Cursor')
        await b.press('X'); await asyncio.sleep(.1); await b.shot('x_menu'); await b.press('X')
    if part=='shop':
        for i in range(12,24): g('OwnW')[i]=0
        p.spot(7); await asyncio.sleep(.1); out['shop']=(g('Mode'),g('Shop')); seen=[]
        for i in range(16):
            await b.press('E'); seen.append((g('Cursor'),g('Weapon'),g('Msg')[:14]));
            if i==9: await b.shot('x_shop')
            await b.press('S')
        out['seen']=seen; out['wrap']=g('Cursor'); await b.press('X')
    if part.startswith('fight'):
        k,w,who=map(int,part[5:].split('-')); await team(45 if k else 5); g('OwnW')[w]=1
        await b.press('Tab'); await b.press('S'); await b.press('E'); await asyncio.sleep(.05)
        for _ in range(26):
            if g('Cursor')==w: break
            await b.press('S',.02)
        await b.press('E'); await b.press('X'); await b.press('X'); await asyncio.sleep(.1); out['w']=g('Weapon')
        p.start_duel(who); await ready(); out['music']=music(); out['rmax']=g('RMax'); await b.shot('x_f%d_%d'%(w,who)); n=0; foes=0; c0=g('Coins')
        for t in range(30):
            if g('Mode')!=2: break
            if g('Phase')!=1: await wait(lambda:g('Phase') in(1,4) or g('Mode')!=2); 
            if g('Mode')!=2: break
            if g('Phase')==4:
                i=next(i for i,h in enumerate(g('PHP')) if h>0)
                for _ in range(12):
                    if g('Cursor')==i: break
                    await b.press('S')
                await b.press('E'); continue
            n+=1; await b.choose(1); await wait(lambda:g('Phase')==2); await b.press('E',.02); await asyncio.sleep(.03)
            q=[(x[:42],f) for x,f in zip(g('QText'),g('QFx'))]; out['last']=q; out['hp']=(g('HHP'),g('RHP'),g('FoeI'),g('NextPhase'))
            if n==1:
                for _ in range(300):
                    if g('BtlFx') in(11,12): break
                    await b.press('E',.01) if g('QT')>.4 else await asyncio.sleep(.01)
                await b.shot('x_hit%d'%w)
        await until(lambda:g('Mode')!=2,3); out['end']=(n,g('Mode'),g('Line')[:40],g('Coins')-c0,g('Beat')[who-1],g('Area'),g('Duel'),list(g('PHP'))[:3]); await b.talk(); out['after']=(g('Mode'),music())
    if part=='music':
        r={}
        for a,x,y in ((0,31,40),(1,22,8),(2,31,24),(3,5,5),(5,32,26),(6,32,26),(7,32,26),(8,32,26),(15,15,21),(19,7,5)):
            p.go(a,x,y,0); await asyncio.sleep(.15); r[a]=(music(),g('Music').is_playing())
        out['areas']=r
        for s in (5,224,4): p.start_battle(s,5,0); await asyncio.sleep(.1); r['foe%d'%s]=music(); await leave()
        for d in (1,11,14,44): p.start_duel(d); await asyncio.sleep(.1); r['duel%d'%d]=music(); await leave()
        p.go(0,31,40,0); f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t)); await b.shot('x_walk')

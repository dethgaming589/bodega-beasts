import asyncio,time
async def run(u,c,s_,part):
    try: return await asyncio.wait_for(run_(u,c,s_,part),75)
    except asyncio.TimeoutError: return 'TIMED OUT'
async def run_(unreal,call_tool,src,part):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    to=lambda x,y,s=25: b.go(lambda a,c:(a,c)==(x,y),end=time.time()+s)
    if part==1:
        n=0; shots=False; await b.talk(); end=time.time()+45; kinds=[]
        spots=[(22,17),(26,22),(21,22),(26,17)]; i=0
        g('PLevel')[0]=14; b.p.heal_team()
        while time.time()<end and n<4:
            if g('Mode')==3: await b.talk()
            if g('Area')!=1: out['sent_home']=True; break
            b.p.heal_team(); i+=1; t=spots[i%4]
            while g('Mode')==1 and time.time()<end:
                pa=b.path(lambda a,c:(a,c)==t)
                if not pa: break
                await b.step(pa[0]); await asyncio.sleep(.01)
            if g('Mode') in(2,5):
                n+=1; kinds.append((g('Names')[g('FoeS')],g('FoeL'),g('Arena')))
                if not shots:
                    while g('Phase')!=1: await asyncio.sleep(.05)
                    await b.shot('b1'); shots=True
                await b.battle(True,30)
        out['wild']=kinds; out['log']=b.log; out['team']=[g('Names')[x] for x in g('PSpecies')]; out['music']=str(g('Music').get_editor_property('sound').get_name())
        await b.talk(); await b.press('Tab')
        while g('Cursor')!=2: await b.press('S')
        await b.press('E'); await b.press('A'); out['note']=g('Note'); await b.shot('b2'); await b.press('D'); out['note2']=g('Note'); await b.press('X')
        while g('Cursor')!=4: await b.press('S')
        await b.press('E'); await b.talk(); out['saved']=(g('Area'),g('PX'),g('PY'))
    else:
        await asyncio.sleep(.5); out['loaded']=(g('Area'),g('PX'),g('PY'),g('Kinds')); await b.press('E'); await asyncio.sleep(.2); b.sol=g('Sol'); out['music']=str(g('Music').get_editor_property('sound').get_name())
        await to(32,2); await b.press('W',.02); await asyncio.sleep(.5)
        if g('Area')==1: await b.press('W',.02); await asyncio.sleep(.5)
        b.sol=g('Sol'); out['home']=(g('Area'),g('PX'),g('PY'),g('Region'),str(g('Music').get_editor_property('sound').get_name())); await b.shot('b3')
        await to(32,46); await b.press('S'); await asyncio.sleep(.6); b.sol=g('Sol'); out['again']=(g('Area'),g('PX'),g('PY'))
        for i in range(len(g('PHP'))): g('PHP')[i]=1
        b.p.start_battle(205,30,5); e=time.time()+30
        while time.time()<e and g('Mode') in(2,5):
            if g('Mode')==2 and g('Phase')==1: await b.choose(0)
            elif g('Mode')==2 and g('Phase')==2: await b.press('E')
            elif g('Mode')==2 and g('Phase')==4:
                i=next(i for i,h in enumerate(g('PHP')) if h>0)
                while g('Cursor')!=i: await b.press('S')
                await b.press('E')
            else: await asyncio.sleep(.03)
        out['lost']=(g('Mode'),g('Line')[:50],g('Area'),g('PX'),g('PY'),min(g('PHP'))); await b.shot('b4')
    return out

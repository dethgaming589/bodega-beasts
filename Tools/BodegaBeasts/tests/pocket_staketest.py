import asyncio,json,time
async def run(unreal,call_tool,src,part):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),56)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; S=asyncio.sleep
    T=json.load(open(src+'pocket/tables.json')); seen=[]
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await S(.02)
        return f()
    async def idle():
        for _ in range(120):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode') in (12,4,8) else 'E',.02); await S(.03)
    async def boot():
        if g('Mode') in (0,11):
            await b.press('X'); await S(.5); await b.press('E'); await S(1)
            for i in range(14):
                if g('Mode')!=7: break
                await b.press('W' if i==0 else 'E'); await S(.15)
    async def team(lv):
        for a,v in (('PSpecies',(16,31,88,97,40,67)),('PLevel',[lv]*6),('PXP',[0]*6),('PHP',[40]*6)):
            q=g(a); q.resize(6)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def meet(j):
        x,y=T['NX'][75+j],T['NY'][75+j]; p.go(3,x,y+1,3); await S(.35); await idle(); await S(.1); await b.press('E',.03); await S(.1)
    async def fight(j,act,shot=None,t=26,stop=None):
        await meet(j); o=[g('Line')[:30]]; await b.talk(); o.append(await until(lambda:g('Mode')==2,5)); e=time.time()+t; shotdone=False
        while g('Mode')==2 and time.time()<e:
            l=g('Line')
            if g('Phase')==0 and (not seen or seen[-1]!=l): seen.append(l)
            if g('Phase')==1:
                if shot and not shotdone: await S(.25); await b.shot(shot); shotdone=True
                await b.choose(act); await S(.03)
                if g('Phase')==1: seen.append('MSG '+g('Msg'))
            elif g('Phase')==2: await b.press('E',.02)
            elif g('Phase')==4:
                i=next((i for i,h in enumerate(g('PHP')) if i and h>0),None)
                while i and g('Cursor')!=i: await b.press('S',.02)
                await b.press('E')
            else: await b.press('E',.02)
        return o
    await boot(); await idle()
    if part=='win':
        await team(50)
        for i in range(24): g('OwnW')[i]=1
        out['lenora']=await fight(14,1,'sk_len'); out['end']=[l for l in seen[-7:]]; out['beat']=g('Beat')[58]; out['mode']=g('Mode'); seen.clear()
        await idle(); await S(.4); p.go(3,5,31,3); await S(.8); await idle(); await S(.3); await b.shot('sk_mem'); await b.press('E'); await S(.1); out['mem']=(g('Line'),g('TalkTo')); await b.press('E'); await b.press('E'); await S(.6); await b.shot('sk_mem2'); out['mem2']=g('Line'); await idle()
        await team(50); out['crane by team']=await fight(15,0,None,22); out['end2']=seen[-8:]; out['beat2']=g('Beat')[59]
    if part=='lose':
        await team(50); g('Beat')[60]=1
        await team(4); out['holt']=await fight(17,1,'sk_holt',22); out['end']=seen[-5:]; await S(.2)
        out['hospital']=(g('Mode'),g('Area'),g('PX'),g('PY'),g('Region'),g('Line'),g('Beat')[61],list(g('PHP'))); await S(1.6); await b.shot('sk_hosp'); await idle()
        out['walk']=[]; 
        for k in 'DSAW': await b.press(k,.2); await S(.15); out['walk'].append((g('PX'),g('PY')))
    if part=='boss':
        for i in range(36): g('OwnW')[i]=1
        g('OwnW')[22]=0; await b.press('Tab'); await S(.12); await b.press('S'); await S(.05); await b.press('E'); await S(.12)
        e=time.time()+3
        while g('Cursor')!=35 and time.time()<e: await b.press('D' if (35-g('Cursor'))%36>=6 else 'S',.02); await S(.02)
        await b.press('E'); await S(.1); await b.press('X'); await b.press('X'); await idle(); out['weapon']=g('Weapon')
        await team(50); out['chair']=await fight(18,1,'sk_chair',36); out['end']=seen[-9:]; out['beat']=g('Beat')[62]; out['ray']=g('OwnW')[22]
        await idle(); await team(50); seen.clear(); out['crew']=await fight(1,1,None,1) if 0 else None
    if part=='rule':
        await team(50); p.start_duel(46); await until(lambda:g('Mode')==2,4)
        for _ in range(80):
            if g('Phase')==1: break
            await b.press('E',.02); await S(.03)
        await b.choose(1); await S(.1); out['crew']=(g('Phase'),g('Msg'))
    if part=='scenes':
        for i in range(44,63): g('Beat')[i]=1
        for i in range(44): g('Beat')[i]=1
        for i in range(20): g('Ruins')[i]=2
        for i in range(15): g('Trophies')[i]=1
        g('Dex')[4]=1; p.refresh(); p.go(1,32,25,3); await S(.5)
        want={T['BFirst'][q+1]-1:q for q in (13,14,15,16,19)}; done={}; e=time.time()+45
        while time.time()<e and len(done)<5:
            if g('Mode')==1: await S(.04); continue
            if g('Mode')!=12: await b.press('E',.02); continue
            n=g('SLn')
            if g('CardT')<=0 and n in want and n not in done: await b.press('E'); await S(.12); await b.shot('sk_s%d'%want[n]); done[n]=g('Line')[:50]
            left=[k for k in want if g('SLn')<=k<g('SEnd') and k not in done]
            await b.press('E' if left or g('CardT')>0 else 'X',.02)
        out['scenes']=done; out['story']=(g('Story'),g('Mode'))

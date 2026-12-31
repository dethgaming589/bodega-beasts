import asyncio,time,json
async def run(unreal,call_tool,src,part,part2=()):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; until=ns['until']
    async def phase1(t=14):
        e=time.time()+t
        while time.time()<e and not(g('Mode')==2 and g('Phase') in(1,4)) and g('Mode')!=1: await b.press('E',.02)
        return g('Mode'),g('Phase')
    async def finish(t=16):
        L=set(); e=time.time()+t
        while time.time()<e and g('Mode')!=1:
            L|=set(g('QText')); await b.press('E',.02)
        return L
    p.load_game(); await S(.3); await ns['ready'](b,g,p)
    if part=='battle':
        # 5: running from each kind of rival
        for d in (1,20,46,60,70):
            p.start_duel(d); await phase1(); await b.choose(5); L=await finish(); out['run%d'%d]=[x for x in L if 'bow' in x or 'slip' in x or 'alive' in x or 'call it' in x or 'got away' in x]; out['mode%d'%d]=g('Mode')
        # 1: win while the last partner goes down.  Weak lead against a fast foe, and a rival one hit from losing
        n=len(g('PHP')); tries=0; hit=False
        for tries in range(6):
            p.load_game(); await S(.3); await ns['ready'](b,g,p); p.heal_team(); g('PSpecies')[0]=0; g('PLevel')[0]=5
            for i in range(1,len(g('PHP'))): g('PHP')[i]=0
            g('PHP')[0]=1; q=g('WPow'); keep=list(q)
            for i in range(48): q[i]=900
            p.start_duel(10); await phase1(); await b.choose(0); await S(.08); await b.press('E'); await until(lambda:g('Phase')==5,2); await b.press('E',.02)
            L=await finish(); 
            for i,v in enumerate(keep): g('WPow')[i]=v
            out['t%d'%tries]=([x[:46] for x in L if 'rest' in x or 'gets back' in x or 'knocked out' in x or 'gains' in x or 'misses' in x or 'worn' in x],list(g('PHP'))[:3])
            if any('gets back' in x for x in L): break
    if part=='shops':
        F=set(T['Front']); bad=0; moves=0
        for a in (26,3,27):
            i=next(i for i,(A,w) in enumerate(zip(T['NA'],T['Wan'])) if A==a and w and any(f//4096==a and abs(f%64-T['HX'][i])<6 and abs(f%4096//64-T['HY'][i])<6 for f in F))
            x,y=T['HX'][i],T['HY'][i]; sol=T['SolT'][a]; c=next((u,v) for u in range(x-5,x+6) for v in range(y-3,y+6) if 0<=u<64 and 0<=v<48 and sol[v*64+u]=='.' and a*4096+v*64+u not in F and abs(u-x)>1)
            p.go(a,c[0],c[1],0); await S(.8); last=None
            for k in range(700):
                p.set_area if False else None
                g('NHere'); p.wander(); await S(0) if k%20 else await S(.36)
                now=tuple((g('NX')[j],g('NY')[j]) for j in g('NHere')); moves+=now!=last; last=now
                bad+=sum(1 for u,v in now if a*4096+v*64+u in F)
        out['moves']=moves; out['in front']=bad
    if part=='trips':
        p.go(1,30,30,2); await S(.8); car=g('Rides')[2]; g('Coins')
        for own,to,nm in ((0,5,'bus'),(1,3,'car'),(1,6,'coral'),(1,8,'moon'),(1,11,'thorn')):
            if part2 and nm not in part2: continue
            p.load_game(); await S(.3); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.7); g('Rides')[2]=own
            for i in range(10): g('Trophies')[i]=1
            p.heal_team(); await ns['menu'](b,g,5); await S(.2)
            for _ in range(16):
                if g('Cursor')==to: break
                await b.press('S',.02)
            out[nm]=[g('Mode'),g('Cursor')]; await b.press('E',.04); await S(.3)
            if g('Mode')!=18: await b.press('E',.04); await S(.3)
            out[nm]+=[g('Msg'),g('Fare'),g('Coins')]
            if g('Mode')!=18: await b.press('X'); await S(.2); continue
            await until(lambda:g('TripT')>1.0,3); await b.shot('t132_%s_a'%nm)
            if own==0: await until(lambda:g('TripT')>4.0,5); await b.shot('t132_bus_b')
            await until(lambda:g('TripT')>7.6,8); await b.shot('t132_%s_c'%nm); await until(lambda:g('Mode')==1,6); out[nm]+=[g('Area'),g('Mode')]; await ns['ready'](b,g,p)
    if part=='texts':
        await ns['menu'](b,g,14); await S(.2)
        if g('TouchM')!=1: out['touchm']=g('TouchM')
        await b.press('X'); await S(.4); st=g('Story'); keep=g('BGoal')[st-1]
        for nm,i in (('long',8),('nine',9)):
            g('BGoal')[st-1]=T['BGoal'][i]; p.go(1,30,30,2); await S(1.3); await b.shot('t132_goal_'+nm)
        g('BGoal')[st-1]=keep; p.spot(190); await S(4); await b.shot('t132_line'); await b.press('X'); await S(.2); await ns['ready'](b,g,p)
        # 2: a new hunter starts on foot
        g('Rides')[2]=1; p.go(0,31,41,0); await S(.7)
        for _ in range(6):
            if g('Ride')==3: break
            await b.press('R',.05); await S(.4)
        out['ride before']=g('Ride'); p.new_game(); await S(.3); out['ride after new game']=(g('Ride'),g('RunLock'),g('Mode'),g('SaveBad'),g('HasSave'))
    return out

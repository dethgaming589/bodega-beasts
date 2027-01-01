import asyncio,time
async def run(unreal,call_tool,src,part,limit=70):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception as e:
        import traceback; out['ERR']=traceback.format_exc()[-500:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    async def at(a,x,y,d): p.go(a,x,y,d); await asyncio.sleep(.6); b.sol=g('Sol')
    async def spot(a,x,y,d,n,shot=False):
        await at(a,x,y,d); await b.press('E'); await asyncio.sleep(.1); out[n]=(g('Mode'),g('Line')[:45] if g('Mode')==3 else g('Msg')[:45],g('Area'))
        if shot: await asyncio.sleep(.6); await b.shot(n)
    async def duel(n,secs=60):
        e=time.time()+secs; t=0; shots=0
        while time.time()<e and g('Mode') in(2,5):
            if g('Mode')==5 or g('Phase')==0:
                if shots<3 and g('Mode')==2 and g('BtlFx') in((11,12),(13,),(15,))[shots] and .12<g('FxT')<.5: await b.shot(n+str(shots)); shots+=1
                if g('Mode')==2 and g('BtlFx') not in (11,12,13,15): await b.press('E',.02)
                await asyncio.sleep(.02); continue
            ph=g('Phase')
            if ph==1:
                t+=1
                if t==1: await b.shot(n+'menu')
                await b.choose(0)
            elif ph==2:
                if g('Cursor')!=1: await b.press('S'); continue
                await b.press('E')
            elif ph==5:
                want=1 if t%2==0 and g('HMP')>=4 else 6 if g('PHP')[0]<30 and g('HMP')>=5 else 0
                if t==1 and g('Cursor')==0: await b.shot(n+'act')
                while g('Cursor')!=want: await b.press('S')
                await b.press('E')
            elif ph==4:
                i=next((i for i,h in enumerate(g('PHP')) if h>0),0)
                while g('Cursor')!=i: await b.press('S')
                await b.press('E')
        out[n]=dict(turns=t,mode=g('Mode'),area=g('Area'),coins=g('Coins'),troph=list(g('Trophies')),hhp=g('HHP'),duel=g('Duel'),spells=list(g('Spells')))
    if part=='start':
        await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(.2)
        if g('Mode')==7: await b.press('W'); await b.press('E'); await asyncio.sleep(.2)
        out['gear']=(g('Coins'),list(g('OwnW')),list(g('Spells')),g('HMP'),g('MMax'),g('Area'))
        await at(1,60,12,2)
        for _ in range(6):
            if g('Area')==2: break
            await b.press('D',.02); await asyncio.sleep(.35)
        await asyncio.sleep(.4); out['road']=(g('Area'),g('PX'),g('PY'),g('Region')); await b.shot('h1')
        for x,n in ((8,'dojo1'),(19,'dojo2'),(43,'dojo3')):
            await at(2,x,20,3); await b.press('W',.02); await asyncio.sleep(.8); out[n]=(g('Area'),g('PX'),g('PY'),g('Region'))
        await b.shot('h2')
        for _ in range(3):
            if g('Area')!=3: break
            await b.press('S',.02); await asyncio.sleep(.5)
        out['leave']=(g('Area'),g('PX'),g('PY'))
        await spot(2,31,13,3,'pagoda_locked'); await b.talk(); await spot(2,54,20,3,'villa_unowned'); await b.shot('h3'); await b.talk()
        await spot(3,(5%4)*16+7,18,3,'nurse',True); await b.talk()
        await spot(1,46,11,3,'apt_unowned'); await b.talk(); await spot(1,23,36,3,'vault_locked'); await b.talk()
        await spot(2,58,31,3,'rune'); await b.talk(); await asyncio.sleep(.6); out['grotto']=(g('Area'),g('Region'),g('HMP')); await b.shot('h4')
        await spot(3,(13%4)*16+7,41,3,'chest'); await b.talk(); out['found']=(list(g('OwnW')),list(g('Spells')),list(g('Found')))
    if part=='shop':
        await spot(3,3*16+7,6,3,'blades'); await b.press('S'); await b.press('S'); await b.press('S'); await b.press('E'); out['poor']=(g('Coins'),g('Msg')); await b.shot('s1'); await b.press('W'); await b.press('W'); await b.press('W'); await b.press('E'); out['bought']=(g('Coins'),g('Weapon'),g('Msg')); await b.press('X')
        for i in range(3): p.start_duel(1); g('Trophies')[0]=0; p.win_duel(); await asyncio.sleep(.05)
        out['paid']=g('Coins')
        p.start_battle(5,2,0); 
        while g('Mode')!=2 or g('Phase')!=1: await b.press('E',.02); await asyncio.sleep(.05)
        for _ in range(12):
            if g('Phase')==1 and g('Mode')==2: await b.choose(5)
            for _ in range(60):
                if g('Mode')==1 or g('Phase')==1: break
                await b.press('E',.02); await asyncio.sleep(.03)
            if g('Mode')==1: break
        out['after']=(g('Mode'),g('Duel'))
        await spot(3,4*0+7,18,3,'guns'); await b.press('S'); await b.press('E'); out['gun']=(g('Coins'),g('Weapon'),g('Msg')); await b.shot('s2'); await b.press('X')
        await spot(3,2*16+7,18,3,'realty'); await b.press('E'); out['home']=(g('Coins'),list(g('Homes')),g('Msg')); await b.shot('s3'); await b.press('X')
        await spot(0,22,46,3,'enter_home'); await asyncio.sleep(.5); out['inside']=(g('Area'),g('Region')); await b.shot('s4')
        await spot(3,7,3,3,'shelf'); await b.talk(); await spot(3,4,4,1,'bed'); await b.talk()
        await b.press('Tab'); await b.shot('s5')
        await b.press('S'); await b.press('E'); await b.shot('s6'); out['sub4']=g('Sub'); await b.press('X')
        await b.press('S'); out['cur']=g('Cursor'); await b.press('E'); await asyncio.sleep(.1); await b.press('E'); await asyncio.sleep(1); await b.shot('s7'); out['holo']=(g('Sub'),g('Msg')[:50]); await b.press('S'); await b.press('E'); out['snack']=(g('Coins'),g('Msg')[:40])
        for _ in range(7): await b.press('S')
        await b.press('E'); out['nosignal']=(g('Cursor'),g('Msg')); await b.press('X'); await b.press('X'); out['end']=g('Mode')
    if part.startswith('duel'):
        r=int(part[4]); lv=[14,20,26,34,38,44][r]; n=[4,4,6,6,6,6][r]
        for a,v in (('PSpecies',[0,5,26,8,95,14][:n]),('PLevel',[lv]*n),('PXP',[0]*n),('PHP',[40]*n)):
            q=g(a); q.resize(n)
            for i,x in enumerate(v): q[i]=x
        p.heal_team(); room=7+r; await at(3,(room%4)*16+8,(room//4)*12+6,3); await b.press('E'); await asyncio.sleep(.1); out['talk']=(g('Mode'),g('Line')[:50],g('Pending')); 
        if r==0: await b.shot('d_talk')
        await b.talk(); await asyncio.sleep(.1); await duel('d%d_'%r); await b.talk()
    if part=='home':
        for i in range(6): p.start_duel(2); g('Trophies')[1]=0; p.win_duel()
        g('Trophies')[1]=0; p.refresh(); p.start_battle(5,2,0)
        for _ in range(400):
            if g('Mode')==1: break
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            else: await b.press('E',.02)
        c=g('Coins'); await spot(3,2*16+7,18,3,'realty'); await b.press('E'); out['home']=(c,g('Coins'),list(g('Homes')),g('Msg')); await b.press('X')
        await at(0,22,46,3); await b.press('E'); await asyncio.sleep(1); out['inside']=(g('Area'),g('Region'),g('PX'),g('PY')); await b.shot('k1')
        await at(1,23,36,3); await b.press('E'); await asyncio.sleep(.1); await b.talk(); await asyncio.sleep(.8); out['vault']=(g('Area'),g('Region')); await b.shot('k2')
        await b.press('Tab'); await asyncio.sleep(.1); await b.shot('k3'); await b.press('S'); await b.press('S'); await b.press('E'); await b.press('S'); await b.press('S'); await b.press('E'); await asyncio.sleep(1); await b.shot('k4'); await b.press('X'); await b.press('X')
        p.save_game(); out['saved']=[g(k) if not hasattr(g(k),'__len__') else list(g(k)) for k in ('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','HMP','Area','PX','PY')]
    if part=='loaded':
        await asyncio.sleep(.5); out['saved']=[g(k) if not hasattr(g(k),'__len__') else list(g(k)) for k in ('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','HMP','Area','PX','PY')]; await b.press('E')
    if part=='last':
        await at(2,31,13,3); await b.press('E'); await asyncio.sleep(.6); out['pagoda']=(g('Area'),g('Region'))
        await at(3,(10%4)*16+12,24+4,3); await b.press('E'); await asyncio.sleep(.6); out['floor2']=(g('Region'),)
        await at(3,(11%4)*16+12,24+4,3); await b.press('E'); await asyncio.sleep(.6); out['floor3']=(g('Region'),)
        async def ready():
            for _ in range(400):
                if g('Mode')==2 and g('Phase')!=0 or g('Mode') in(1,3,6): return
                await b.press('E',.02) if g('Mode')==2 else await asyncio.sleep(.03)
        await at(2,20,20,0)
        for act,n in ((1,'weapon'),(2,'magic')):
            p.start_battle(8,40,3); await ready(); h=g('FoeHP'); mp=g('HMP'); await b.choose(act)
            if act==2: await asyncio.sleep(.05); await b.press('E')
            await asyncio.sleep(.05); out[n]=(h,g('FoeHP'),mp,g('HMP'),g('Duel')); await ready()
            for _ in range(8):
                if g('Mode')!=2: break
                if g('Phase')==1: await b.choose(5)
                await ready()
        k=len(g('PHP')); c=g('Coins'); await asyncio.sleep(.1); p.start_battle(20,6,3); await b.battle(True,20); out['wild']=(k,len(g('PHP')),c,g('Coins'),g('Mode'))
        p.start_duel(1); await ready(); await b.choose(3); out['nospark']=g('Msg'); await b.choose(5); await ready(); out['left']=(g('Mode'),g('Duel'),g('Coins'))
        for i in range(len(g('PHP'))): g('PHP')[i]=1
        p.start_duel(6); await duel('lost',25); out['lost2']=(g('Mode'),g('Area'),g('PX'),g('PY'),g('Duel')); await b.talk(); p.save_game()
        f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(2); out['fps']=(unreal.SystemLibrary.get_frame_count()-f)/2
        import json; json.dump([g(k_) if not hasattr(g(k_),'__len__') else list(g(k_)) for k_ in ('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','HMP','Area','PX','PY','PSpecies')],open('/tmp/wsp/st.json','w'))

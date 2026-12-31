import asyncio,time
async def run(unreal,call_tool,src,part,limit=75):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
KEYS=('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','HMP','Area','PX','PY')
DOJO=[(3,17),(13,17),(43,17),(53,17),(3,10),(13,10),(43,10),(53,10),(13,3),(43,3)]
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    snap=lambda:[list(g(k)) if hasattr(g(k),'__len__') else g(k) for k in KEYS]
    async def at(a,x,y,d,w=.5): p.go(a,x,y,d); await asyncio.sleep(w); b.sol=g('Sol')
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.03)
        return f()
    async def team(lv):
        for a,v in (('PSpecies',[14,26,8,95,20,40]),('PLevel',[lv]*6),('PXP',[0]*6),('PHP',[40]*6)):
            q=g(a); q.resize(6)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def duel(n,secs):
        e=time.time()+secs; t=0
        while time.time()<e and g('Mode') in(2,5):
            if g('Mode')==5 or g('Phase')==0:
                if g('Mode')==2: await b.press('E',.02)
                await asyncio.sleep(.02); continue
            ph=g('Phase')
            if ph==1:
                t+=1
                if t==1 and n in('d3','d9','d10'): await b.shot(n+'m')
                await b.choose(0)
            elif ph==2:
                if g('Cursor')!=1: await b.press('S'); continue
                await b.press('E')
            elif ph==5:
                want=1 if g('HMP')>=4 and t%2==0 else 0
                for _ in range(8):
                    if g('Cursor')==want: break
                    await b.press('S')
                await b.press('E')
            elif ph==4:
                i=next((i for i,h in enumerate(g('PHP')) if h>0),0)
                for _ in range(12):
                    if g('Cursor')==i: break
                    await b.press('S')
                await b.press('E')
        return t
    if part=='walk':
        await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(.3)
        if g('Mode')==7: await b.press('W'); await b.press('E'); await asyncio.sleep(.2); await b.talk()
        out['gear']=snap(); await at(2,31,24,3); await b.shot('t_street')
        await at(2,31,15,3); await b.press('E'); await asyncio.sleep(.1); out['locked']=(g('Mode'),g('Line')[:60],g('Area')); await asyncio.sleep(.8); await b.shot('t_pagoda'); await b.talk()
        for i,(x,y) in enumerate(DOJO):
            await at(2,x+3,y+5,3,.25); await b.press('W',.02); ok=await until(lambda:g('Area')==4); await asyncio.sleep(.35); r=(g('Area'),g('Region'),g('PX'),g('PY'))
            if i in(3,9): await b.shot('t_dojo%d'%i)
            for _ in range(3):
                if g('Area')!=4: break
                await b.press('S',.02); await asyncio.sleep(.4)
            out['dojo%d'%i]=(r,(g('Area'),g('PX'),g('PY'))==(2,x+3,y+5))
        await at(2,56,8,3); await b.press('E'); await asyncio.sleep(.1); out['villa']=g('Line')[:30]; await b.talk()
        await at(2,36,20,3); await b.press('E'); await asyncio.sleep(.1); out['sign']=g('Line')[:40]; await b.talk()
    if part.startswith('duels'):
        for i in map(int,part[5:].split(',')):
            L=list(p.get_editor_property('RLv'))[i]; await team(min(50,L+9))
            if i<10: await at(4,(i%4)*16+8,(i//4)*12+6,3)
            elif i==10:
                await at(2,31,15,3); await b.press('E'); await until(lambda:g('Area')==3); await asyncio.sleep(.4); out['pagoda']=(g('Area'),g('Region')); await b.shot('t_floor1'); r=10; await at(3,(r%4)*16+8,(r//4)*12+6,3)
            else:
                r=i-1; await at(3,(r%4)*16+12,(r//4)*12+4,3); await b.press('E'); await until(lambda:g('Region')==11+i); out['stairs%d'%i]=g('Region'); await at(3,(i%4)*16+8,(i//4)*12+6,3)
            await b.press('E'); await asyncio.sleep(.1); talk=(g('Line')[:34],g('Pending'),g('TalkTo'))
            if i in(3,9): await asyncio.sleep(.7); await b.shot('t_talk%d'%i)
            await b.talk(); await until(lambda:g('Mode') in(2,5)); d=g('Duel'); t=await duel('d%d'%i,50); await b.talk()
            out['d%d'%i]=(talk,d,t,g('Mode'),g('Area'),g('Trophies')[i],g('Badges'),g('Won7'),g('MMax'),g('Coins'))
    if part=='home':
        g('Homes')[0]=1; g('Homes')[2]=1; await at(2,56,8,3); await b.press('E'); await until(lambda:g('Area')==3); await asyncio.sleep(.5); out['villa']=(g('Area'),g('Region')); await b.shot('t_shelf')
        await b.press('Tab'); await asyncio.sleep(.15); await b.shot('t_menu'); await b.press('X'); await asyncio.sleep(.1)
        await at(2,58,31,3); await b.press('E'); await b.talk(); await asyncio.sleep(.6); out['grotto']=(g('Area'),g('Region'),g('Mode'))
        await at(1,23,36,3); await b.press('E'); await asyncio.sleep(.1); await b.talk(); await asyncio.sleep(.6); out['vault']=(g('Area'),g('Region'),g('Mode'))
        await at(4,24,30,3); p.save_game(); out['saved']=snap()
        f=unreal.SystemLibrary.get_frame_count(); await asyncio.sleep(2); out['fps']=(unreal.SystemLibrary.get_frame_count()-f)/2
    if part=='loaded': await asyncio.sleep(.5); out['saved']=snap(); out['b']=(g('Badges'),g('Won7'),g('HasSave'))
    if part=='old':      # write a save in the older seven-trophy form
        a=g('Trophies'); a.resize(7)
        for i,x in enumerate((1,1,1,1,0,0,1)): a[i]=x
        p.set_area(3); p.go(3,56,18,0); p.save_game(); out['saved']=snap()

import asyncio,time
async def run(unreal,call_tool,src,part,limit=60):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-600:]
    return out
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p
    async def until(f,t=4):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    async def leave():
        for _ in range(400):
            if g('Mode')==1: return
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            elif g('Mode')==2 and g('Phase') in(2,3,5): await b.press('X')
            elif g('Mode')==7: await b.press('W'); await b.press('E')
            elif g('Mode')==4: await b.press('X')
            else: await b.press('E',.02)
    async def team(lv):
        for a,v in (('PSpecies',(14,26,8)),('PLevel',[lv]*3),('PXP',[0]*3),('PHP',[40]*3)):
            q=g(a); q.resize(3)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def fight(): # let entrances finish, then reach the command menu
        await until(lambda:g('Mode')==2); t=time.time()+12
        while time.time()<t and g('Phase')!=1: await asyncio.sleep(.05)
        await asyncio.sleep(1)
    if part=='start': out['theme']=list(g('Theme')); await b.shot('y_title'); await leave(); return
    await leave()
    if part=='colors':
        await b.press('Tab'); await asyncio.sleep(.1); await b.shot('y_menu')
        for _ in range(11): await b.press('S',.02)
        await b.press('E'); await asyncio.sleep(.1); out['sub']=g('Sub'); await b.shot('y_colors'); T=lambda:list(g('Theme'))
        await b.press('D'); out['part']=g('Part'); await b.press('S'); t0=T(); await b.press('A'); out['red']=(t0[3],T()[3]); await b.press('S'); await b.press('D'); await b.press('S'); await b.press('D',1.2); out['held']=(t0[5],T()[5]); out['others_same']=T()[:3]==t0[:3] and T()[6:]==t0[6:]
        await b.press('S'); pr=[]
        for i in range(6):
            await b.press('D'); pr.append((g('Paint_'),T()[:6])); 
            if i in(3,4): await b.shot('y_paint%d'%i)
        out['presets']=pr
        for _ in range(3): await b.press('W')
        await b.press('D'); out['custom']=T(); await b.press('X'); await asyncio.sleep(.1); out['back']=(g('Sub'),g('Cursor')); await b.press('S'); await b.press('E'); out['closed']=g('Mode')
    if part=='loaded': out['theme']=list(g('Theme'))
    if part=='nofight':
        await team(40)
        for nm,f in (('wild',lambda:p.start_battle(5,6,0)),('cave',lambda:p.start_duel(15)),('dad',lambda:p.start_duel(44))):
            f(); await fight(); await b.shot('y_'+nm); r=[]
            for c in (1,2): await b.choose(c); await asyncio.sleep(.05); r.append((g('Phase'),g('Msg')[:30]))
            await b.choose(0); await asyncio.sleep(.05); r.append(('phase',g('Phase'))); await b.press('E'); await asyncio.sleep(.05); q=' '.join(g('QText')); n=g('RName')
            out[nm]=(r,'You fire' in q or 'You swing' in q or 'comes at you' in q or 'strikes' in q,g('HHP'),q[:110])
            await leave()
    if part.startswith('human'):
        d,w=map(int,part[5:].split('-')); await team(45); g('OwnW')[w]=1
        await b.press('Tab'); await b.press('S'); await b.press('E')
        for _ in range(26):
            if g('Cursor')==w: break
            await b.press('S',.02)
        await b.press('E'); await b.press('X'); await b.press('X')
        p.start_duel(d); await fight(); await b.shot('y_h%d'%d); await b.choose(1); await until(lambda:g('Phase')==2); await b.press('E'); t=time.time()
        await until(lambda:g('BtlFx') in(11,12),9); await asyncio.sleep(.02); await b.shot('y_hit%d'%d); out['q']=[x[:40] for x in g('QText')]; await until(lambda:g('Phase')==1 or g('Mode')!=2,14); out['hp']=(g('HHP'),g('RHP'),g('RMax')); await leave()
    if part=='styles':
        L=g('Look')
        for k,l in enumerate(([0,1,1,0,0,5,1,3,1],[1,3,0,0,0,2,0,1,2],[1,4,6,1,7,6,5,4,7])):
            for i,x in enumerate(l): L[i]=x
            p.start_duel((2,6,12)[k]); await fight(); await b.shot('y_s%d'%k); await leave()
        f=unreal.SystemLibrary.get_frame_count(); p.start_duel(3); await fight(); f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t)); await leave()

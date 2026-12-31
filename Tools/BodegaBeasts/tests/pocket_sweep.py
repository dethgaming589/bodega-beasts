import asyncio,time,json
async def run(unreal,call_tool,src,part,lo=0,hi=0,limit=70):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={'bad':[]}; end=time.time()+limit
    async def clear():
        for n in range(80):
            m=g('Mode')
            if m==1 and not g('Moving'): return True
            await b.press('X' if (m in (4,8,10,12) or n%4==3) else 'E',.02)
        return False
    p.load_game(); await S(.3); await ns['ready'](b,g,p)
    if part=='spots':
        ids=[i for i in sorted(set(T['SId'])) if i<1000 or i%6==0][lo:hi]; kinds={}
        for i in ids:
            if time.time()>end: out['stopped']=i; break
            a=(g('Area'),g('PX'),g('PY')); p.spot(i); await S(.06); m=g('Mode'); l=g('Line'); c=(g('Area'),g('PX'),g('PY'))
            kinds[m]=kinds.get(m,0)+1
            if m==1 and c==a: await S(.7); c=(g('Area'),g('PX'),g('PY'))
            if m==1 and c==a: out['bad'].append((i,'nothing happens'))
            if m==3 and len(l)<4: out['bad'].append((i,'empty line',l))
            if not await clear(): out['bad'].append((i,'stuck',g('Mode'),g('Phase'))); p.load_game(); await S(.3); await ns['ready'](b,g,p)
        out['kinds']=kinds; out['n']=len(ids)
    if part=='puzzles':
        for w in (10,11,12,13):
            p.open_trial(w); await S(.5); await ns['solve'](b,g,out,'trial%d'%w); await S(1.6); out['after%d'%w]=(g('Mode'),g('Line')[:60],g('Trial')[w]); await clear()
    if part=='legends':
        for k in range(lo,hi):
            if time.time()>end: out['stopped']=k; break
            p.heal_team(); p.start_battle(224+k,60,0); ok=await ns['until'](lambda:g('Mode')==2 and g('Phase')==1,9); hp=g('FoeHP')
            if k==lo: await b.shot('sw_legend')
            r=[]
            for t in range(6):
                if g('Mode')!=2 or g('Phase')!=1: break
                await b.choose(0); await S(.1); await b.press('E'); await ns['until'](lambda:g('Mode')!=2 or g('Phase') in(1,4),12) if False else None
                e=time.time()+12
                while time.time()<e and g('Mode') in(2,5) and g('Phase') not in (1,4): await b.press('E',.02)
                r.append((g('FoeHP'),g('PHP')[0]))
            out[D['Names'][224+k]]=(ok,hp,r,g('Mode'),g('Phase')); p.load_game(); await S(.4); await ns['ready'](b,g,p)
    if part=='weapons':
        q=g('OwnW')
        for i in range(48): q[i]=1
        for w in range(lo,hi):
            if time.time()>end: out['stopped']=w; break
            q=g('OwnW'); 
            for i in range(48): q[i]=1
            p.heal_team(); await ns['menu'](b,g,1); await S(.1); 
            for _ in range(50):
                if g('Cursor')==w: break
                await b.press('S',.02)
            await b.press('E'); await b.press('X'); await b.press('X'); await S(.1); eq=g('Weapon'); dbg=(g('Mode'),g('Phase'),g('Area'))
            p.start_duel(1); e=time.time()+12
            while time.time()<e and not(g('Mode')==2 and g('Phase')==1): await b.press('E',.02)
            h=(g('FoeHP'),g('RHP')); await b.choose(0); await S(.08); await b.press('E'); await ns['until'](lambda:g('Phase')==5,2); out.setdefault('ph',[]).append(g('Phase')); await b.press('E',.02); await S(.05); seen=set(); e=time.time()+10
            while time.time()<e and g('Mode') in(2,5) and g('Phase') not in(1,4):
                seen|={x[:40] for x in g('QText') if 'You ' in x or 'misses' in x}; await b.press('E',.02)
            out[w]=(eq,dbg,sorted(seen)[:3],h,(g('FoeHP'),g('RHP')),g('Mode'))
            for i in range(len(g('PHP'))): g('PHP')[i]=0
            e=time.time()+14
            while time.time()<e and g('Mode')!=1:
                if g('Mode')==2 and g('Phase')==1: await b.choose(0); await b.press('E'); await b.press('E')
                elif g('Mode')==2 and g('Phase')==4: break
                else: await b.press('E',.02)
            p.load_game(); await S(.4); await ns['ready'](b,g,p)
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))
    return out

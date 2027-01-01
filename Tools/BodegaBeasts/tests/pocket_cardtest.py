"""Plays full Stoop Clash games by keys against any of the twenty card players and checks the rules after every frame it looks at."""
import asyncio,time
async def run(unreal,call_tool,src,who=(0,),secs=50,shots=False,speed=6.0):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    D=b.p.get_class().get_default_object().get_editor_property; T={k:list(D(k)) for k in('CKs','CPre','CHp','CCo','CNe','CRe','CDm','CKn','CKe')}
    for _ in range(150):
        if g('Mode')==1: break
        await b.press('X' if g('Mode') in (4,12,8,0,11) and _%3==0 else 'E',.02); await S(.04)
    async def aim(cur):
        for _ in range(24):
            c=g('Cursor'); ph=g('CPh')
            if c==cur: return
            await b.press('D' if ph in(4,9) or ph==2 and c%3!=cur%3 else ('W' if ph==3 and cur<c else 'S'),.02); await S(.01)
    dil=lambda v:b.G.set_global_time_dilation(b.w,v)
    for w in who:
        c0=g('Coins'); g('CWin')[w]=0; b.p.call_method('StartCards',(w,)); await S(.3); r=out[w]={'bad':[]}; seen=set(); acts={}; note=lambda k:acts.__setitem__(k,acts.get(k,0)+1)
        async def pic(n):
            if shots and n not in seen: seen.add(n); dil(.01); await b.shot('kd_'+n); dil(speed)
        async def ok(cur=None):
            if cur is not None: await aim(cur)
            await S(.03+.2/speed); await b.press('E',.02)
        def check():
            I,H,E,O=[list(g(k)) for k in('KMon','KHp','KEn','KEo')]; bad=[]
            for q in range(8):
                if I[q]>=0 and not 0<=H[q]<=T['CHp'][I[q]]: bad.append(('hp',q,I[q],H[q]))
                if not 0<=O[q]<=E[q]: bad.append(('sparks',q,E[q],O[q]))
                if I[q]<0 and E[q]: bad.append(('ghost',q))
            for n,dk,hd,lo in(('me','CDeck','CHand',0),('foe','ODeck','OHand',4)):
                t=len(g(dk))+len(g(hd))+sum(I[lo+q]>=0 for q in range(4))+sum(E[lo:lo+4])
                if g('CPh')>1 and t>40: bad.append((n,'too many cards',t))
            if max(g('CSc'),g('OSc'))>4: bad.append('score')
            for x in bad:
                if len(r['bad'])<6: r['bad'].append(x)
        dil(speed); e=time.time()+secs/len(who); turns=0; last=None; stuck=time.time()
        while g('Mode')==19 and time.time()<e:
            ph=g('CPh'); I=list(g('KMon')); E=list(g('KEn')); O=list(g('KEo')); h=list(g('CHand')); N=list(g('KNew'))
            if ph!=0: check()
            can=lambda q,n:I[q]>=0 and E[q]>=T['CCo'][I[q]*2+n] and O[q]>=T['CNe'][I[q]*2+n]
            if ph==0: await pic('deck'); await ok(); await S(.1); r['deck']=len(g('CDeck'))+len(g('CHand')); r['foe']=len(g('ODeck'))+len(g('OHand'))
            elif ph==1: await pic('first'); await ok(next(i for i,c in enumerate(h) if T['CKs'][c]==0))
            elif ph==2:
                free=any(I[q]<0 for q in(1,2,3)); pick=None
                for i,c in enumerate(h):
                    k=T['CKs'][c]
                    if k==0 and free or k in(1,2) and any(I[q]==T['CPre'][c] and not N[q] for q in range(4)) or k==3 and not g('KAtt') or c in(401,404) and len(g('CDeck'))>8 or c==405 and can(0,0) and not g('KBst') or c==403 and E[4] or c==400 and g('KHp')[0]<=T['CHp'][I[0]]-30: pick=i; break
                if pick is not None:
                    note(('basic','evolve','evolve','spark','helper')[T['CKs'][h[pick]]]); await ok(0); await S(.05); await aim(pick); await pic('hand%d'%T['CKs'][h[pick]]); await ok(pick)
                elif (can(0,1) or can(0,0)) and not g('KSt')[0]: note('attack'); await pic('menu'); await ok(1); await S(.05); await aim(int(can(0,1))); await pic('attack'); await ok(int(can(0,1)))
                elif not g('KRet') and not g('KSt')[0] and E[0]>=T['CRe'][I[0]] and any(can(q,0) for q in(1,2,3)): note('retreat'); q=next(q for q in(1,2,3) if can(q,0)); await ok(3); await S(.05); await ok(q)
                else:
                    if turns==3: await ok(2); await S(.05); await pic('check'); await b.press('X',.02); await S(.08)
                    turns+=1; note('end'); await ok(4)
            elif ph==4:
                c=h[g('KSel')] if g('KSel')>=0 else -2; await pic('target')
                if c==-2: await ok(next(q for q in(1,2,3) if I[q]>=0))
                elif T['CKs'][c]==3: m=[q for q in range(4) if I[q]>=0 and T['CKe'][I[q]]==T['CKe'][c] and not can(q,1)] or [q for q in range(4) if I[q]>=0]; await ok(m[0])
                elif c<300: await ok(next(q for q in range(4) if I[q]==T['CPre'][c] and not N[q]))
                else: await ok(0)
            elif ph==9: note('replace'); await pic('replace'); await ok(next(q for q in(1,2,3) if I[q]>=0))
            elif ph==7:
                t=str(list(g('KQ'))[:1])
                if 'uses' in t: await pic('fight')
                await S(.01); await b.press('E',.02)
            elif ph in(3,5,6): await S(.05); (await b.press('X',.02)) if g('CPh')==ph else None
            else: await S(.02)
            st=(ph,g('CPh'),tuple(I),tuple(E),len(h),len(g('ODeck')),len(g('KQ')))
            if st!=last: last=st; stuck=time.time()
            elif time.time()-stuck>8: r['bad'].append(('stuck',ph,g('Cursor'),h)); break
        dil(1.0); r.update(acts=acts,prizes=(g('CSc'),g('OSc')),won=g('KWon'),mode=g('Mode'),say=str(list(g('QText')))[:110],coins=g('Coins')-c0,wins=g('CWin')[w],decks=(len(g('CDeck')),len(g('ODeck'))))
        for _ in range(20):
            if g('Mode')==1: break
            await b.press('E'); await S(.05)
        r['back']=g('Mode')
    return out

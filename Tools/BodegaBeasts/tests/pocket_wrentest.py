import asyncio,time,traceback
async def begin(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep
    for _ in range(12):
        if g('Mode')!=11: break
        await b.press('E',.02); await S(.4)
    if g('Mode')!=1: await S(.4); await b.press('E'); await S(.6); await ns['ready'](b,g,p)
    return ns,b,g,p,D,T
def arr(g,n,i,v): g(n)[i]=v
async def shops(unreal,call_tool,src):
    ns,b,g,p,D,T=await begin(unreal,call_tool,src); S=asyncio.sleep; out={'m':g('Mode'),'beat':len(g('Beat'))}
    for tag,a,x,y in (('valley',0,39,39),('heights',2,55,20)):
        p.go(a,x,y+1,3); await S(.9); await b.shot('wr_'+tag); await b.press('W',.12); await S(1.2)
        out[tag]=(g('Area'),g('PX'),g('PY'),g('Region') and T['RegN'][g('Region')]); await b.shot('wr_%s_in'%tag)
        X,Y=g('PX')//16*16,g('PY')//12*12
        t=time.time()
        while time.time()-t<12 and (g('PX'),g('PY'))!=(X+7,Y+6):
            b.sol=g('Sol'); q=b.path(lambda i,j:(i,j)==(X+7,Y+6))
            if not q: break
            await b.step(q[0])
        await b.press('W',.03); await S(.1); await b.press('E'); await S(.4); out[tag+' counter']=(g('PX')-X,g('PY')-Y,g('Mode'),g('Shop'),g('Line')[:50]); await b.shot('wr_%s_shop'%tag)
        await b.press('X'); await S(.3)
        t=time.time()
        while time.time()-t<14 and g('Area')!=a:
            if g('PY')-Y>=10 and g('PX')-X in (7,8): await b.press('S',.1); await S(.3); continue
            b.sol=g('Sol'); q=b.path(lambda i,j:(i,j)==(X+7,Y+10))
            if not q: break
            o=(g('PX'),g('PY')); await b.step(q[0])
            if o==(g('PX'),g('PY')): await b.press('A',.05); await S(.3)
        await S(.8); out[tag+' out']=(g('Area'),g('PX'),g('PY'))
    await ns['ready'](b,g,p); p.go(2,55,21,3); await S(.6); p.open_map(); await S(.5)
    for k in range(3): await b.shot('wr_map%d'%k); await b.press('D'); await S(.2)
    await b.press('X'); await S(.2); return out
async def wren(unreal,call_tool,src,stages=(1,2)):
    ns,b,g,p,D,T=await begin(unreal,call_tool,src); S=asyncio.sleep; until=ns['until']; out={}
    while g('Story')<len(T['BKind']): p.next_story()
    B,Tr=g('Beat'),g('Trophies'); beat0=list(B)
    async def sleep_(): await ns['ready'](b,g,p); p.spot(18); await S(.2); await ns['ready'](b,g,p); p.spot(18); await S(.2); await ns['ready'](b,g,p)
    async def visit():
        p.go(6,39,24,1); await S(.7)
        for k in 'SW':
            if g('Mode')==1: await b.press(k,.05); await S(.6)
    async def scene():
        k=0; seen=[]
        while g('Mode')==12 and k<40:
            if k==3: await b.press('E',.03); await S(.1); await b.shot('wr_scene%d'%st)
            if not seen or seen[-1]!=g('Line'): seen.append(g('Line'))
            await b.press('E',.03); await S(.05); k+=1
        return len(seen)
    async def accept():
        for _ in range(8):
            if g('Mode')!=3: break
            await b.press('E',.03); await S(.1)
        await until(lambda:g('Phase')==1,14); await S(.3)
    async def fight():
        t=time.time()
        while g('Mode')==2 and time.time()-t<25:
            if g('Phase')==4:
                i=next((i for i,h in enumerate(g('PHP')) if h>0),0)
                await ns['nav'](b,g,i,2)
            await b.press('E',.03); await S(.05)
            if g('Phase')==1 and g('Cursor')!=0: await ns['nav'](b,g,0)
    for st in stages:
        n,c={1:(2,0),2:(5,0),3:(8,0),4:(10,1)}[st]
        for i in range(10): Tr[i]=1 if i<n else 0
        Tr[12]=c; p.refresh()
        for i in range(86,98): B[i]=1 if i<86+3*(st-1) else 0
        r=out.setdefault('stage%d'%st,[]); await sleep_(); await visit(); r.append((g('Mode'),g('Extra'),g('DayN'))); r.append(('lines',await scene(),g('Mode'),g('Pending')))
        if st==1:
            await b.press('X'); await S(.2); r.append(('left',g('Mode'))); await visit(); r.append(('same day',g('Mode')))
            await sleep_(); await visit(); r.append(('next day',g('Mode'),g('Extra'),g('Line')[:40],g('Pending')))
        await accept(); r.append((g('Duel'),[D['Names'][i] for i in T['RTeam'][(g('Duel')-1)*3:g('Duel')*3]],g('FoeL'),g('Arena'))); await b.shot('wr_fight%d'%st)
        if st==1: # lose once
            for i in range(len(g('PHP'))): g('PHP')[i]=1 if i==0 else 0; g('PLevel')[i]=2
            await fight(); await S(.5); await ns['ready'](b,g,p); r.append(('lost',g('Area'),g('Region') and T['RegN'][g('Region')],list(g('Beat'))[86:89]))
            await sleep_(); await visit(); r.append(('again',g('Mode'),g('Extra')))
            if g('Mode')==3: await accept()
        for i in range(len(g('PHP'))): g('PLevel')[i]=95; g('PHP')[i]=600
        m,tr=g('Coins'),g('Treats'); await fight(); r.append(('won',g('Mode'),g('Line')[:80])); await S(.4); await ns['ready'](b,g,p)
        r.append((g('Coins')-m,g('Treats')-tr,list(g('Beat'))[86:98])); await sleep_(); await visit(); r.append(('after win',g('Mode')))
        if g('Mode')!=1: await ns['ready'](b,g,p)
    return out
async def run(unreal,call_tool,src,which='shops'):
    try: return await globals_[which](unreal,call_tool,src)
    except Exception: return traceback.format_exc()[-1200:]
async def opening(unreal,call_tool,src):
    ns,b,g,p,D,T=await begin(unreal,call_tool,src); exec(open(src+'pocket_nametest.py').read(),ns); out={}
    before=(g('WrenP'),g('WrenT'),g('WrenD')); await ns['new1'](unreal,call_tool,src,out); await ns['new2'](unreal,call_tool,src,out)
    out['wren']=(before,g('WrenP'),g('WrenT'),g('WrenD'),g('Duel'),g('Opening'),g('Mode')); return {k:out[k] for k in ('pick','took','duel','wren') if k in out}
globals_=dict(opening=opening,shops=shops,wren=wren,wren2=lambda *a:wren(*a,stages=(3,4)))

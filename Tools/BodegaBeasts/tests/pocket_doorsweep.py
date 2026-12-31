import asyncio,time,json
async def run(unreal,call_tool,src,part,limit=70):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={'bad':[],'ok':0}; end=time.time()+limit
    W=dict(zip(T['WKey'],zip(T['WA'],T['WX'],T['WY']))); seen=set(); L=[]
    for k,v in W.items():
        if v not in seen: seen.add(v); L.append((k,v))
    L=L[part::6]; out['n']=len(L); p.load_game(); await S(.3); await ns['ready'](b,g,p)
    for i in range(10): g('Trophies')[i]=1; g('Trial')[i]=1
    sol=T['SolT']
    async def clear():
        for n in range(60):
            if g('Mode')==1 and not g('Moving'): return
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            else: await b.press('X' if n%3==2 else 'E',.02)
    for k,v in L:
        if time.time()>end: out['stopped']=(k,v); break
        a,x,y=k//4096,k%64,k%4096//64; c=None
        for d,(i,j) in enumerate(((0,1),(-1,0),(1,0),(0,-1))):
            u,w=x-i,y-j
            if 0<=u<64 and 0<=w<48 and sol[a][w*64+u] in '.pgavsc': c=(u,w,d); break
        if not c: out['bad'].append(((a,x,y),'no floor beside door')); continue
        await clear(); p.go(a,c[0],c[1],c[2]); e=time.time()+3
        await ns['until'](lambda:g('Area')==a and (g('PX'),g('PY'))==c[:2] and g('Mode')==1,2.5); await S(.12)
        for t in range(3):
            await b.press('SADW'[c[2]],.05)
            if await ns['until'](lambda:(g('Area'),g('PX'),g('PY'))==v,1.1): break
            await clear()
        if (g('Area'),g('PX'),g('PY'))==v: out['ok']+=1
        else: out['bad'].append(((a,x,y),v,(g('Area'),g('PX'),g('PY')),g('Mode'),g('Line')[:50]))
    return out

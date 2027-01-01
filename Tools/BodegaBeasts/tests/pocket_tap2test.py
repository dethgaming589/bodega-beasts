import asyncio,time,traceback
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; until=ns['until']; q=g('TTest')
    async def tap(x,y,w=.2):
        q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(w)
    async def step(n,co):
        try: out[n]=await co
        except Exception: out[n]=traceback.format_exc()[-260:]
    if g('Mode')==11:
        await S(.6)
        for _ in range(12):
            if g('Mode')!=11: break
            await b.press('E',.02); await S(.4)
        await until(lambda:g('Mode')==0,8)
    await b.press('E'); await S(.3); 
    while g('Cursor')!=0: await b.press('W')
    await b.press('E'); await S(.4); out['slot']=(g('SaveN'),g('PlayerN')); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    for _t in range(3):
        if g('TOn'): break
        await ns['menu'](b,g,14); await S(.3)
    await S(.1); await b.press('X'); await S(.3); out['touch']=g('TOn')
    async def shops():
        r=[]
        for sh,i in ((0,4),(2,1),(3,3),(4,2),(5,1),(6,2)):
            p.set_editor_property('Shop',sh) if False else None
        for k in range(len(T['SId'])):
            a=T['SKey'][k]
            if len(r)>=7: break
            if T['SId'][k] in SH: SH.remove(T['SId'][k]); p.spot(T['SId'][k]); await S(.3)
            else: continue
            for _ in range(8):
                if g('Mode')!=3: break
                await b.press('E',.03); await S(.06)
            if g('Mode')!=8: r.append(('no',T['SId'][k],g('Mode'))); await ns['ready'](b,g,p); continue
            c=g('Coins'); await tap(80,34+24*2); one=(g('Shop'),g('Cursor'),g('Coins')-c); await tap(300,80); r.append(one+(g('Coins')-c,g('Msg')[:34])); await b.press('X'); await S(.3)
        return r
    SH=[i for i in sorted(set(T['SId'])) if i in (6,7,9,31,34,39,620)]
    await step('shops',shops())
    async def puzzles():
        r=[]
        for w in (0,1,3,13):
            p.open_trial(w); await S(1.0); k,n=g('PKind'),g('PN'); a=list(g('PZ'))
            if k==1: z=176/n; await tap(22+z*1.5,20+z*.5); r.append((k,g('PB'),a!=list(g('PZ'))))
            elif k==2: await S(1.2+.6*n); d=a[0]; await tap(107+54*(0,-1,1,0)[d],105+54*(1,0,0,-1)[d]); r.append((k,d,g('PB')))
            elif k==3: e=list(g('PG')); await tap(26+88+15,28); r.append((k,g('PB'),e,list(g('PG'))))
            await b.press('X'); await S(.2)
        return r
    await step('puzzles',puzzles())
    async def slide():
        p.ruin(3); await S(1.0)
        n=g('PN'); z=192/n; c=g('PB'); t=c-1 if c%n else c+1; m=(g('Mode'),g('PKind')); await tap(14+z*(t%n+.5),12+z*(t//n+.5)); r=(m,c,t,g('PB'),g('Moves')); await b.press('X'); await S(.2); return r
    await step('slide',slide())
    async def name():
        await ns['ready'](b,g,p); await ns['menu'](b,g,0); await S(.1); await tap(80,40); await tap(100,46+33+5); r=[g('Mode')]
        for ch in (1,14,65-65+3): await tap(26+34*(ch%10)+3,72+16*(ch//10)+3)
        r+=[g('Typed')]; await tap(26+34*8+4,72+16*6+3); r+=[g('Typed')]; await b.shot('tp_name'); return r
    await step('name',name())
    async def title():
        await tap(26+34*9+4,72+16*6+3); await S(.3); r=[g('Mode'),g('Sub')]
        for _ in range(4):
            if g('Mode')==4 and g('Sub')==0: break
            await b.press('X'); await S(.2)
        await tap(290,15+11.6*9); await S(.4); r+=[g('Mode')]; await tap(180,136); r+=[g('SlotStep')]; await b.press('X'); await S(.1); await tap(180,151); r+=[g('SlotStep'),g('Cursor')]
        await tap(180,122); r+=[g('Cursor'),g('Confirming'),g('SaveN')]; await tap(180,122+56); r+=[g('Cursor'),g('Confirming'),g('SaveN')]; await b.press('X'); await S(.1)
        await tap(180,136); await tap(180,150); await S(.4); r+=[('slot2',g('SaveN'),g('Mode'),len(g('PHP')),len(g('SHP')))]; return r
    await step('title',title()); return out

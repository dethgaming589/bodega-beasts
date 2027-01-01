import asyncio,time
async def run(unreal,call_tool,src):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; until=ns['until']; q=g('TTest')
    async def tap(x,y,w=.2):
        q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(w)
    row=lambda i:(290,15+11.6*i)
    if g('Mode')==11:
        await S(.6)
        for _ in range(12):
            if g('Mode')!=11: break
            await b.press('E',.02); await S(.4)
        await until(lambda:g('Mode')==0,8)
    if g('Mode')==0:
        await b.press('E'); await S(.3)
        if g('SlotStep')==1:
            while g('Cursor')!=0: await b.press('W')
            await b.press('E'); await S(.4)
    out['slot']=(g('SaveN'),g('PlayerN'),g('Mode')); await ns['ready'](b,g,p); p.go(1,30,30,2); await S(.8)
    for _t in range(3):
        if g('TOn'): break
        await ns['menu'](b,g,14); await S(.3)
    await S(.1); out['touch']=(g('TouchM'),g('TOn')); await b.press('X'); await S(.4)
    async def menu(i):
        for _ in range(6):
            if g('Mode')==4 and g('Sub')==0: break
            await b.press('Tab' if g('Mode')==1 else 'X'); await S(.15)
        await tap(*row(i))
    async def step(n,co):
        try: out[n]=await co
        except Exception as e: out[n]='ERR '+repr(e)[:90]
    async def team():
        await menu(0); r=[g('Sub')]; await tap(80,24+36*2+15); r+=[g('Cursor'),g('TeamO')]; await b.shot('tp_team'); await tap(100,185) if False else None
        await tap(330,30); r+=[g('TeamO')]; return r
    async def gear():
        await menu(1); a=g('Weapon'); await tap(60,60); r=[g('Sub'),g('Cursor'),g('Weapon')==a]; await tap(240,12); r+=[g('Cursor')]; return r
    async def holo(): await menu(2); await tap(50,132); return g('Sub'),g('Cursor'),g('Call')
    async def meadow():
        await menu(3); await tap(97+35*3+15,19+30+14); r=[g('GC'),g('GR'),g('Picked')]; await tap(97+35*3+15,19+30+14); r+=[g('Picked')]; await b.press('X'); await tap(330,10); r+=[g('Page')]; return r
    async def notes(): 
        await menu(4); n=g('Note'); await tap(20+35*4+12,26+35+12); r=[n,g('Note'),g('NoteO')]; await tap(20+35*4+12,26+35+12); r+=[g('NoteO')]; await b.press('X'); await tap(330,14); r+=[g('Note')]; return r
    async def map_():
        await menu(5); f=g('Cursor'); k=5 if f!=5 else 6; await tap(T['MapX'][k],T['MapY'][k]); r=[g('Mode'),f,g('Cursor'),g('Msg')]; await b.press('X'); return r
    async def rides(): await menu(6); await tap(100,28+26*2+10); r=[g('Sub'),g('Cursor')]; await tap(242+20*3+6,162); return r+[list(g('RideC')),list(g('Rides'))]
    async def vol(): await menu(7); a=g('Volume'); await tap(336,96); r=(round(a,2),round(g('Volume'),2)); await tap(312+48*a,96); return r+(round(g('Volume'),2),)
    async def colors():
        await menu(11); o=list(g('Theme')); await tap(148+64,44+18+3); r=[g('Sub'),g('Cursor'),o[0],g('Theme')[0]]; await tap(260,46); r+=[g('Part')]; await tap(80,146); r+=[g('Part')]
        for i,x in enumerate(o): g('Theme')[i]=x
        return r
    async def story(): await menu(12); a=g('Page'); await tap(60,100); return g('Sub'),a,g('Page')
    async def music(): await menu(13); await tap(60,28+12*3+3); r=(g('Sub'),g('Cursor'),g('Jam')); await tap(60,31); return r+(g('Jam'),)
    async def style():
        await menu(10); a=list(g('Look')); await tap(366,26+15*5+3); r=[g('Mode'),g('Cursor'),a[5],g('Look')[5]]; await tap(260,26+15*5+3); return r+[g('Look')[5]]
    async def close(): 
        await tap(200,26+15*10+3); await S(.2); m=g('Mode'); await ns['ready'](b,g,p); await menu(16); return m,g('Mode')
    for n,f in (('team',team),('gear',gear),('holo',holo),('meadow',meadow),('notes',notes),('map',map_),('rides',rides),('volume',vol),('colors',colors),('story',story),('music',music),('style',style),('close',close)): await step(n,f())
    async def shop():
        ks=[k for k in range(len(T['SKey'])) if T['SKey'][k]//4096==26]; out['shopk']=ks[:3]; return None
    async def fight():
        p.start_battle(5,12,0); await until(lambda:g('Phase')==1,14); await S(.2); r=[]
        await tap(280,199); r+=[('team',g('Phase'))]; await b.press('X'); await tap(272,183); r+=[('items',g('Phase'))]; await tap(60,200) if False else None; await b.press('X')
        await tap(220,199); r+=[('spark',g('Phase'))]; await tap(280,156); r+=[('combine',g('Cursor'),g('Phase'))]; await b.press('X')
        await tap(272,183); await tap(190,200); r+=[('weapons',g('Phase'))]; await tap(60,191); r+=[('picked',g('Phase'))]
        await tap(220,183); r+=[('moves',g('Phase'))]; await b.shot('tp_moves'); await tap(130,181); r+=[('move',g('Chosen'),g('Phase'))]
        await until(lambda:g('Phase')==1 or g('Mode')!=2,14); 
        if g('Mode')==2:
            for _ in range(8):
                if g('Mode')!=2: break
                if g('Phase')==1: await tap(338,199)
                await S(.4); await tap(190,190)
        r+=[('ran',g('Mode'))]; return r
    await step('fight',fight()); await ns['ready'](b,g,p)
    async def puzzles():
        r=[]
        for w in (0,1,4,3,13):
            p.open_trial(w); await S(1.0); k,n=g('PKind'),g('PN'); a=list(g('PZ'))
            if k==1: z=176/n; await tap(22+z*1.5,20+z*.5); r+=[(k,g('PB'),a!=list(g('PZ')))]
            elif k==2: await until(lambda:g('FxT')>.8+.6*n+.2,8); d=a[0]; await tap(107+54*(0,-1,1,0)[d],105+54*(1,0,0,-1)[d]); r+=[(k,d,g('PB'))]
            elif k==3: e=list(g('PG')); await tap(26+88+15,28); r+=[(k,g('PB'),e,list(g('PG')))]
            await b.press('X'); await S(.2)
        p.start_puzzle(3); await S(1.0); n=g('PN'); z=192/n; c=g('PB'); t=c-1 if c%n else c+1; await tap(14+z*(t%n+.5),12+z*(t//n+.5)); r+=[('slide',c,t,g('PB'),g('Moves'))]; await b.press('X'); await S(.2); return r
    await step('puzzles',puzzles()); return out

exec(open(src_+'pocket_routetest.py').read())
async def menu_(b,g): return await until(lambda:g('Phase')==1 and g('Mode')==2,12)
async def skip(b,g,t=12):
    e=time.time()+t
    while time.time()<e and g('Mode') in (2,5) and g('Phase')==0: await b.press('E',.02)
    return g('Phase')
async def wild(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index
    await ready(b,g,p); out['bag after old save']=list(g('Bag'))
    team(b,g,p,[N('Stormbellow'),0],[30,20]); fill(g,'OwnW',[1]*36); g('PHP')[1]=0
    p.start_battle(N('Brickit'),30,0); await until(lambda:g('Mode')==2); await skip(b,g)
    g('PHP')[0]=30; await S(.2); await b.shot('it_menu')
    await b.choose(1); out['items phase']=g('Phase'); await S(.3); await b.shot('it_items')
    await b.press('E'); m=list(g('QText')); out['wrap']=[m[:1],list(g('Bag')),list(g('QOwn'))[:2]]; await S(.4); await b.shot('it_heal'); await skip(b,g)
    await b.choose(1); await b.press('S'); await b.press('E'); out['tea']=[list(g('QText'))[:1],list(g('PHP')),list(g('Bag'))]; await skip(b,g)
    await b.choose(1); await b.press('S'); await b.press('E'); out['tea empty']=[g('Phase'),g('Msg')]; await S(.2); await b.shot('it_none')
    await b.press('D'); hp=g('PHP')[0]; await b.press('E'); await S(.3); out['switch']=[g('Phase'),len(g('OwnList')),g('Cursor')]; await b.shot('it_switch')
    await b.press('D'); await b.press('S'); await b.press('D'); c=g('Cursor'); await S(.2); await b.shot('it_switch2'); await b.press('E'); await S(.2); out['picked']=[c,T['WName'][g('Weapon')],g('Phase'),g('Msg'),g('PHP')[0]==hp]; await b.shot('it_ready')
    await b.choose(3); await S(.3); out['drop']=[g('Phase'),g('Cursor')]; await b.shot('it_drop')
    await b.press('E'); out['spark aim']=[g('Phase'),g('HAct')]; await b.press('X'); out['back']=[g('Phase'),g('Cursor')]
    await b.press('S'); await S(.2); await b.shot('it_drop2'); await b.press('E'); out['weapon aim']=[g('Phase'),g('HAct')]; await S(.3)
    f=g('FoeHP'); await b.press('E'); out['weapon catch']=[list(g('QText'))[:2],g('FoeHP')==f]; await skip(b,g)
    out['end']=(g('Mode'),g('Phase'))
    if g('Mode')==2:
        await b.choose(3); await b.press('X'); await b.press('X'); out['closed']=(g('Phase'),g('Cursor'))
async def duel(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index
    p.go(0,31,41,0); await S(.5); await ready(b,g,p); team(b,g,p,[N('Stormbellow')]*3,[50]*3); fill(g,'OwnW',[1]*36); fill(g,'Bag',[3,2,1])
    for d in (1,64):
        p.start_duel(d); await until(lambda:g('Mode')==2); await skip(b,g); o=out[d]={}
        await S(.2); await b.shot(f'it_duel{d}')
        await b.choose(3); o['spark']=[g('Phase'),g('Msg')]
        await b.choose(1); await b.press('D'); await b.press('S'); await b.press('E'); o['switch']=[g('Phase'),g('Msg')]; await S(.2); await b.shot(f'it_dsw{d}')
        if g('Phase')==8: await b.press('S'); await b.press('E'); o['now']=[T['WName'][g('Weapon')],g('Phase'),g('Cursor')]; await b.choose(1)
        else: await b.press('W')
        g('PHP')[0]=40
        while g('Cursor')!=1: await b.press('D' if g('Cursor') in (0,2) else 'W')
        await b.press('E'); o['plate']=[list(g('QText'))[:1],list(g('QOwn'))[0],list(g('Bag'))]; await skip(b,g)
        if d==1:
            await b.choose(0); await b.choose(1); o['side']=[g('Phase')]; await b.press('E'); o['attack']=list(g('QText'))[:5]; await skip(b,g)
        for _ in range(3):
            if g('Mode')!=2: break
            if g('Phase')==1: await b.choose(5)
            await skip(b,g); await S(.3)
        o['end']=(g('Mode'),g('Phase'),g('Duel')); await ready(b,g,p)
async def shop(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p); r=json.load(open(src+'pocket/tables.json'))
    p.spot(34); await S(.3); out['open']=(g('Mode'),g('Shop'),g('Coins')); g_=list(g('Bag'))
    for i in range(7):
        await b.press('S'); 
        if g('Cursor') in (5,6,7):
            c=g('Coins'); await b.press('E'); await S(.15); out[g('Cursor')]=(c-g('Coins'),list(g('Bag')),g('Msg'))
    await S(.2); await b.shot('it_shop'); await b.press('X'); out['closed']=g('Mode')

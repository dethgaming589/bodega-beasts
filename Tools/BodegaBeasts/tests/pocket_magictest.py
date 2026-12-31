exec(open(src_+'pocket_itemtest.py').read())
async def shopm(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p); out['charm on load']=g('Charm'); out['spells']=list(g('Spells'))
    p.go(1,51,12,3); await S(.8); await ready(b,g,p); await b.shot('mg_street')
    e=time.time()+4
    while g('Area')==1 and time.time()<e: await b.press('W',.06)
    await S(.8); out['in']=(g('Area'),g('PX'),g('PY'),T['RegN'][g('Region')],len(g('NHere'))); await b.shot('mg_room')
    e=time.time()+5
    while g('PY')>30 and time.time()<e: await b.press('W',.06); await S(.05)
    await S(.2); await b.press('E'); await S(.3); out['shop']=(g('Mode'),g('Shop'),g('Msg'),g('Coins')); await b.shot('mg_shop')
    for i in range(6):
        c=g('Coins'); k=g('Cursor'); 
        if k==5: fill(g,'Spells',list(g('Spells')))
        await b.press('E'); await S(.12); out['buy%d'%k]=(c-g('Coins'),g('Msg')[:60],g('Charm'),list(g('Spells')))
        if k==4: await b.shot('mg_shop2')
        await b.press('S')
    await b.press('E'); await S(.1); out['again']=g('Msg'); await b.press('X'); await S(.2); out['closed']=g('Mode')
async def comb(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p); A=g('CmbA'); B=g('CmbB')
    for d in (0,1,64):
        o=out[d]={}; team(b,g,p,[N('Stormbellow'),B[1]+1,A[1]+2,0],[40,22,25,10])
        if d: p.start_duel(d)
        else: p.start_battle(N('Brickit'),30,0)
        await until(lambda:g('Mode')==2); await skip(b,g); await b.choose(3); await S(.2); o['open']=(g('Phase'),g('Cursor')); await b.shot(f'mg_drop{d}')
        if d: await b.press('W'); await b.press('E'); o['weapon']=(g('Phase'),g('Msg')); await b.press('S')
        else: await b.press('W')
        g('PHP')[1]=0; await b.press('E'); o['asleep']=g('Msg'); g('PHP')[1]=20
        await b.press('E'); o['ask']=(g('Msg'),len(g('PSpecies'))); await S(.2); await b.shot(f'mg_ask{d}')
        await b.press('E'); await S(.4); o['grow']=(g('Mode'),[D['Names'][k] for k in g('PSpecies')],list(g('PLevel')),list(g('PHP'))); await S(3.6); await b.shot(f'mg_grow{d}')
        await b.press('E'); await S(.4); o['back']=(g('Mode'),g('Phase'),list(g('QText'))[:3],D['Names'][g('OwnS')]); await S(.5); await b.shot(f'mg_after{d}'); await skip(b,g); o['menu']=(g('Mode'),g('Phase'),D['Names'][g('OwnS')])
        await b.choose(0); await b.choose(1)
        if g('Phase')==5: await b.press('E')
        o['fight']=list(g('QText'))[:1]; await skip(b,g)
        for _ in range(4):
            if g('Mode')!=2: break
            if g('Phase')==1: await b.choose(5)
            await skip(b,g); await S(.3)
        o['end']=(g('Mode'),g('Duel')); p.go(0,31,41,0); await S(.5); await ready(b,g,p)
async def nocharm(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p); out['charm']=g('Charm')
    p.start_battle(N('Brickit'),12,0); await until(lambda:g('Mode')==2); await skip(b,g); await b.choose(3); await b.press('W'); await b.press('E'); await S(.2); out['msg']=(g('Phase'),g('Cursor'),g('Msg')); await b.shot('mg_none')
    await b.press('X'); await b.choose(5); await skip(b,g)

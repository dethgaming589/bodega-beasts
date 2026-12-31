exec(open(src_+'pocket_routetest.py').read())
KEYS="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 -'.!?"
async def goto(b,g,i):
    for _ in range(20):
        c=g('Cursor')
        if c==i: return
        if c//10!=i//10: await b.press('S' if (i//10-c//10)%7<=3 else 'W',.03)
        else: await b.press('D' if (i%10-c%10)%10<=5 else 'A',.03)
        await asyncio.sleep(.03)
async def spell(b,g,w):
    for ch in w: await goto(b,g,KEYS.index(ch)); await b.press('E',.03); await asyncio.sleep(.04)
async def lines(b,g,stop,n=60,name=None):
    seen=[]
    for _ in range(n):
        if stop(): break
        if g('Mode')==12 and g('CardT')<=0 and (not seen or seen[-1]!=g('Line')):
            seen.append(g('Line'))
            if name and len(seen)==2: await b.press('E',.03); await asyncio.sleep(.1); await b.shot(name)
        await b.press('E',.03); await asyncio.sleep(.05)
    return len(seen),[x[:70] for x in seen if '@' in x],(seen or [''])[-1][:60]
async def new1(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    if g('Mode')==11: await b.press('X'); await S(.5)
    out['title']=(g('Mode'),g('HasSave')); p.new_game(); await S(.3); out['radio']=(g('Mode'),g('Extra'))
    out['r']=await lines(b,g,lambda:g('Mode')==16,name='nm_radio'); out['name']=(g('Mode'),g('NameT'))
    await spell(b,g,'Zeee'); await b.press('X',.03); await b.press('X',.03); await S(.1); out['rub']=g('Typed'); await spell(b,g,'ke'); await b.shot('nm_name')
    await b.press('Tab',.04); await S(.1); out['jump']=g('Cursor'); await b.press('E'); await S(.3); out['look']=(g('Mode'),g('PlayerN'))
    await nav(b,g,10); await b.press('E'); await S(.6); out['card']=(g('Mode'),g('Story'),g('CardT'))
    out['p']=await lines(b,g,lambda:g('Mode')==12 and g('Extra')==2,name='nm_pro'); await S(.4)
    out['porch']=await lines(b,g,lambda:g('Mode')==17,name='nm_porch'); await S(.3); await b.shot('nm_pick'); out['pick']=(g('Mode'),g('Cursor'),g('Opening'))
async def new2(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    await b.press('D'); await S(.1); await b.press('E'); await S(.15); await b.shot('nm_sure'); await b.press('E'); await S(.3)
    out['took']=(g('Mode'),[D['Names'][i] for i in g('PSpecies')],list(g('PNick')),g('Opening'),g('NameT')); await spell(b,g,'Bulb'); await b.shot('nm_nick'); await b.press('Tab',.04); await b.press('E'); await S(.5)
    out['nick']=(list(g('PNick')),g('Mode')); out['wren']=await lines(b,g,lambda:g('Mode') in (5,2),name='nm_wren'); await S(1.4); out['duel']=(g('Mode'),g('Duel'),g('Arena'),g('FoeL'),g('Opening')); await b.shot('nm_duel')
    await until(lambda:g('Phase')==1,12); out['ask']=g('OwnN'); await b.shot('nm_duel2')
    n=0; t=time.time()
    while g('Mode')==2 and time.time()-t<34:
        if g('Phase')==1: n+=1; await b.press('E',.03); await S(.06); await b.press('D',.03); await S(.04); await b.press('E',.03)
        elif g('Phase')==4: await nav(b,g,1,4); await b.press('E',.03)
        else: await b.press('E',.03)
        await S(.08)
    out['end']=(g('Mode'),n,g('Beat')[80+3+g('Opening')*0] if len(g('Beat'))>83 else None,list(g('Beat'))[83:],g('Coins'),g('Opening'),g('Extra'),g('Line')[:80])
async def new3(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    for _ in range(40):
        if g('Mode')==12: break
        await b.press('E',.03); await S(.1)
    out['after']=await lines(b,g,lambda:g('Mode')==1); await S(.6); await b.shot('nm_goal'); out['free']=(g('Mode'),g('Opening'),g('Story'),g('GoalT'),list(g('PLevel')))
    await menu(b,g,0); await S(.1); await b.shot('nm_team'); await b.press('E'); await S(.15); out['pop']=(g('Sub'),g('TeamO')); await b.press('S'); await S(.1); await b.shot('nm_pop'); await b.press('E'); await S(.2); out['opened']=(g('Mode'),g('NameT'))
    await spell(b,g,"Boom-Boom!"); out['full']=(g('Typed'),g('Cursor')); await b.press('E'); await S(.2); out['back']=(g('Mode'),g('Sub'),list(g('PNick')))
    await b.press('E'); await S(.1); await b.press('E'); await S(.1); await b.press('S'); await S(.1); await b.press('E'); await S(.2); out['swap']=([D['Names'][i] for i in g('PSpecies')],list(g('PNick'))); await b.shot('nm_swap')
    await b.press('X'); await S(.1); await b.shot('nm_menu'); p.save_game()
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))
async def keep(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; st=lambda:(g('PlayerN'),[D['Names'][i] for i in g('PSpecies')],list(g('PNick')),[D['Names'][i] for i in g('SSpecies')],list(g('SNick')))
    p.load_game(); await S(.2); out['load']=st(); g('SPick') if 0 else None
    N=D['Names'].index
    p.move_friend(1,0); out['store']=st(); p.move_friend(1,0); out['out']=st()
    fill(g,'PSpecies',[N('Brickadon'),N('Vinewind'),0]); fill(g,'PLevel',[25,25,10]); fill(g,'PXP',[0]*3); fill(g,'PHP',[50]*3); fill(g,'PNick',['Aa','Bb','Cc'])
    out['pre']=st()
async def old(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    if g('Mode')==11: await b.press('X'); await S(.5)
    out['t']=(g('Mode'),g('HasSave'),g('PlayerN'),g('Opening'),len(g('PHP')),len(g('PNick')),len(g('SHP')),len(g('SNick')),g('Coins'),len(g('Beat')))
    await b.press('E'); await S(.4); out['ask']=(g('Mode'),g('NameT')); await spell(b,g,'Jo'); await b.press('Tab',.04); await b.press('E'); await S(.4); out['on']=(g('Mode'),g('PlayerN'),g('Area'),g('Story')); await b.shot('nm_old')
async def fights(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; b.G.set_global_time_dilation(b.w,4.0)
    try:
        await ready(b,g,p); res=[]
        for c,n in enumerate(('Dewbit','Moonkit','Eelet')):
            for k in range(2):
                fill(g,'PSpecies',[0,N(n)]); fill(g,'PLevel',[5,5]); fill(g,'PXP',[0,0]); fill(g,'PHP',[30,30]); fill(g,'PNick',['Tock','']); fill(g,'SPick' if 0 else 'SNick',[]); p.heal_team(); g('Beat')[83+c]=0
                p.start_duel(84+c); t=time.time(); turns=0; win=''
                while time.time()-t<14 and g('Mode') in (5,2):
                    if 'You win' in g('Line'): win=g('Line')
                    if g('Mode')==2 and g('Phase')==1: await b.press('E',.02); await S(.03); turns+=1
                    elif g('Phase')==2: await b.press('E',.02)
                    elif g('Phase')==4: await nav(b,g,1,3); await b.press('E',.02)
                    else: await b.press('E',.02)
                    await S(.02)
                res.append((n,g('Beat')[83+c],turns,win)); await ready(b,g,p)
        out['res']=res
    finally: b.G.set_global_time_dilation(b.w,1.0)
async def merge(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; nm=lambda:list(zip([D['Names'][i] for i in g('PSpecies')],g('PNick'))); await ready(b,g,p)
    fill(g,'PSpecies',[0,1,2]); fill(g,'PLevel',[9,9,9]); fill(g,'PXP',[0]*3); fill(g,'PHP',[40]*3); fill(g,'PNick',['Aa','Bb','Cc']); p.heal_team()
    await menu(b,g,0); await b.press('E'); await S(.1); await b.press('E'); await S(.1); await b.press('S'); await S(.1); await b.press('E'); await S(.15); out['swap']=nm()
    await b.press('S'); await S(.1); await b.press('E'); await S(.1); await b.press('S'); await S(.1); await b.press('E'); await S(.2)
    for _ in range(3): await b.press('X',.03); await S(.05)
    await b.press('Tab',.04); await S(.05); await b.press('E'); await S(.2); out['cleared']=(g('Mode'),g('Sub'),nm()); await b.press('X'); await S(.1); await b.shot('nm_menu'); await b.press('X'); await S(.2)
    p.move_friend(0,0); out['meadow']=(nm(),list(g('SNick'))); p.trade(0,0); out['trade']=(nm(),list(g('SNick'))); p.trade(0,0)
    p.save_game(); fill(g,'PNick',['x','y']); p.load_game(); await S(.2); out['reload']=(nm(),list(g('SNick')),g('PlayerN'))
    fill(g,'PSpecies',[N('Brickadon'),0,N('Vinewind')]); fill(g,'PLevel',[25,9,25]); fill(g,'PXP',[0]*3); fill(g,'PHP',[50]*3); fill(g,'PNick',['One','Two','Three']); g('Trophies')[0]; await menu(b,g,2); await nav(b,g,10); await b.press('E'); await S(.1); out['ask']=g('Msg'); await b.press('E'); await S(4.2); await b.press('E'); await S(.2); out['merged']=nm(); await ready(b,g,p)
    fill(g,'PNick',['Tock','Two']); fill(g,'PSpecies',[0,1]); p.start_battle(N('Burrbun'),4,0); await until(lambda:g('Phase')==1 and g('Mode')==2,9); out['bat']=g('OwnN'); await b.shot('nm_bat')

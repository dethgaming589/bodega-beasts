exec(open(src_+'pocket_nametest.py').read())
async def talk(b,g,n=12):
    for _ in range(n):
        if g('Mode')!=3: break
        await b.press('E',.03); await asyncio.sleep(.06)
async def t1(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    out['mode']=g('Mode'); 
    if g('Mode')==11:
        for i,w in enumerate((.6,.9,1.0,1.6)): await S(w); await b.shot('ls_sp%d'%i)
        await b.press('X'); await S(.5)
    p.load_game(); await S(.4); out['load']=(g('Mode'),g('Story'),g('Area'),len(g('PSpecies')),len(g('OwnW')),list(g('Trial')),list(g('RideC')),g('Coins'),list(g('Trophies')))
    # grass signs
    i=9; p.go(T['GSA'][i],T['GSX'][i],T['GSY'][i]+1,1); await S(.8); await b.shot('ls_sign'); p.spot(650+i); await S(.2); out['sign']=g('Line'); await talk(b,g)
    # dojo order: beaten, next, too far
    for k,n in ((0,'beaten'),(3,'next'),(6,'far')):
        p.dojo_talk(k); await S(.15); out['dojo_'+n]=(g('Line'),g('Pending')); 
        if n!='next': await talk(b,g)
        else: await b.press('X'); await S(.2)
        if g('Mode')!=1: g_=g('Mode'); out['stuck_'+n]=g_; await talk(b,g)
    out['m']=g('Mode')
async def solve(b,g,out,tag):
    S=asyncio.sleep; k=g('PKind'); n=g('PN')
    if k==1:
        N=n*n; nb=lambda a:sum(1<<j for j in range(N) if abs(j%n-a%n)+abs(j//n-a//n)<=1); start=sum(v<<i for i,v in enumerate(g('PZ'))); full=(1<<N)-1
        best=None
        for m in range(1<<N):
            c=start; q=m; i=0
            while q:
                if q&1: c^=nb(i)
                q>>=1; i+=1
            if c==full and (best is None or bin(m).count('1')<bin(best).count('1')): best=m
        for i in range(N):
            if best>>i&1:
                while g('PB')%n!=i%n: await b.press('D',.03); await S(.03)
                while g('PB')//n!=i//n: await b.press('S',.03); await S(.03)
                await b.press('E',.03); await S(.05)
    if k==2:
        await S(.8+.6*n+.2)
        for d in list(g('PZ')): await b.press({0:'S',1:'A',2:'D',3:'W'}[d],.03); await S(.1)
    if k==3:
        z=list(g('PZ'))
        for i in range(4):
            while g('PB')!=i: await b.press('D',.03); await S(.03)
            for _ in range(z[i]): await b.press('W',.03); await S(.05)
        await b.press('E',.03); await S(.05)
    out[tag]=(k,n,g('PDone'),g('Moves'))
async def t2(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    for w in (4,0,1,13,3):
        p.open_trial(w); await S(.5)
        await b.shot('ls_tr%d'%w); await solve(b,g,out,'trial%d'%w); await S(1.8); out['after%d'%w]=(g('Mode'),g('Line')[:60],g('Pending'),g('Trial')[w])
        if w==3:
            for _ in range(12):
                if g('Mode') in (2,5): break
                await b.press('E',.03); await S(.08)
            await until(lambda:g('Mode')==2,4); await S(.5); out['duel']=(g('Mode'),g('Duel'),g('Phase')); await b.shot('ls_holo'); await b.shot('ls_holo2'); await until(lambda:g('Phase')==1,14); await b.shot('ls_holo3'); p.load_game(); await S(.4)
        else:
            await b.press('X'); await S(.2); await talk(b,g)
    out['m']=g('Mode')
async def t3(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    p.go(3,3,28,1); await S(.9); await b.shot('ls_lobby'); p.spot(600); await S(.8); out['f2']=(g('Area'),g('PX'),g('PY'),g('Mode')); await talk(b,g); await b.shot('ls_f2')
    p.spot(602); await S(.2); out['stairs']=(g('Line')[:70],g('Area'),g('PX')); await talk(b,g); await S(.7); out['f3']=(g('Area'),g('PX'),g('PY'))
    p.hq_go(88); await S(.9); await b.shot('ls_f4'); out['f4']=(g('PX'),g('PY'))
    p.go(5,T['ItX'][0],T['ItY'][0]+2,1); await S(.9); await b.shot('ls_itemdoor'); await b.press('W',.6); await S(1.2); out['in']=(g('Area'),g('PX'),g('PY')); await b.shot('ls_item'); p.spot(620); await S(.2); c=g('Coins'); await b.press('E'); await S(.1); await b.shot('ls_itemshop'); out['buy']=(c,g('Coins'),list(g('Bag')),g('Msg')); await b.press('X'); await S(.2)
    await b.press('X'); await S(.2); out['m']=g('Mode')
async def t4(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    p.go(1,30,30,2); await S(.6); await menu(b,g,6); await S(.2); await nav(b,g,1,1); await S(.1); await b.press('D'); await S(.1); await b.press('D'); await S(.1); await b.shot('ls_rides'); out['col']=list(g('RideC')); await b.press('E'); await S(.3); out['ride']=(g('Ride'),g('Mode'),g('Msg')); await b.shot('ls_ride')
    await menu(b,g,4); await S(.2); await b.shot('ls_notes'); await b.press('E'); await S(.15); await b.shot('ls_card'); await b.press('S'); await S(.1); out['next']=g('Note'); await b.press('X'); await S(.1)
    await b.press('Tab',.04); await S(.2); out['search']=(g('Mode'),g('NameT')); await spell(b,g,'moon'); await b.shot('ls_search'); await b.press('Tab',.04); await b.press('E'); await S(.2); out['found']=(g('Mode'),g('Sub'),g('Note'),D['Names'][g('Note')],g('Msg')); await b.shot('ls_found')
    await b.press('X'); await S(.1); await b.press('X'); await S(.2); await menu(b,g,0); await S(.2); n=len(g('PSpecies')); a=list(g('PSpecies'))
    for _ in range(9): await b.press('S',.03); await S(.04)
    out['cur']=g('Cursor'); await b.press('E'); await S(.1); await b.press('S'); await S(.05); await b.press('S'); await S(.1); await b.shot('ls_rel'); await b.press('E'); await S(.1); await b.shot('ls_rel2'); await b.press('E'); await S(.15); out['rel']=(n,len(g('PSpecies')),g('Msg')); await b.press('X'); await S(.1); await b.press('X'); await S(.2)
    out['m']=g('Mode')
async def t5(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    p.load_game(); await S(.3); p.go(1,30,30,2); await S(.6)
    k=next(i for i,c in enumerate(g('Dex')) if c>0 and i>4); p.start_battle(k,12,0); await S(1.6); await b.shot('ls_out'); await until(lambda:g('Phase')==1,12); await b.shot('ls_caught'); await b.press('Tab',.04); await S(.15); out['card']=g('Phase'); await b.shot('ls_bcard'); await b.press('X'); await S(.1); out['back']=(g('Phase'),g('Mode'))
    p.load_game(); await S(.4)
async def t6(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    # ruins stay shut
    ks=[(w//4096,w%64,(w%4096)//64) for w,a in zip(T['WKey'],T['WA']) if a in(19,20)] if 'WKey' in T else []
    out['doors']=ks[:3]
    if ks: a,x,y=ks[0]; p.go(a,x,y+1,1); await S(.7); await b.press('W',.25); await S(.6); out['ruin']=(g('Mode'),g('Area'),g('Line'),g('Best')); await b.shot('ls_ruin'); await talk(b,g); await S(.3); out['ruin2']=(g('Mode'),g('PX'),g('PY'))
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

    p.go(5,45,11,1); await S(.8); await b.press('W',.3); await S(1.2); out['shopdoor']=(g('Area'),g('PX'),g('PY')); await b.shot('ls_item')
    p.go(3,3,28,1); await S(.9); await b.shot('ls_lobby'); p.spot(600); await S(.9); await b.shot('ls_f2'); p.hq_go(88); await S(.9); await b.shot('ls_f4')
    p.go(5,45,12,1); await S(.8); await b.shot('ls_itemdoor')

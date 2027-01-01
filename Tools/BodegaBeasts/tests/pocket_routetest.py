import asyncio,json,time
async def run(unreal,call_tool,src,fn,limit=58):
    out={}
    try: await asyncio.wait_for(globals()[fn](unreal,call_tool,src,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-700:]
    return out
def setup(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src)
    D=json.load(open(src+'pocket/dex.json')); T=json.load(open(src+'pocket/tables.json')); return b,b.g,b.p,D,T
async def until(f,t=4):
    e=time.time()+t
    while time.time()<e and not f(): await asyncio.sleep(.02)
    return f()
async def ready(b,g,p):
    if g('Mode') in (0,11):
        await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1)
    for _ in range(300):
        if g('Mode')==1 and not g('Moving'):
            await asyncio.sleep(.12)
            if g('Mode')==1: break
        m=g('Mode'); c=g('CPh') if m==19 else -1
        if c==1 and _%2: await b.press('S',.02); continue
        await b.press('X' if m in (12,4,8,7,20,9) or c in (0,2,3,4,5,6) else 'E',.02); await asyncio.sleep(.03)
def fill(g,a,v):
    q=g(a); q.resize(len(v))
    for i,x in enumerate(v): q[i]=x
def team(b,g,p,sp,lv):
    fill(g,'PSpecies',sp); fill(g,'PLevel',lv); fill(g,'PXP',[0]*len(sp)); fill(g,'PHP',[40]*len(sp)); p.heal_team()
async def world(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    out['start']=(g('Mode'),g('Area'),len(g('NF'))); await ready(b,g,p); team(b,g,p,[D['Names'].index('Stormbellow')]*2,[50]*2)
    # valley: cottage and exit
    p.go(0,20,42,3); await S(.7); await b.shot('rt_cottage'); await b.press('W',.12); await S(.2); await b.press('E'); await S(.3); out['cottage']=(g('Mode'),g('PX'),g('PY'),g('Line')[:60]); await ready(b,g,p)
    p.go(0,27,41,3); await S(.6); await b.press('W',.1); await S(.4)
    e=time.time()+3
    while g('Area')==0 and time.time()<e: await b.press('W',.05)
    await S(.7); out['house']=(g('Area'),g('PX'),g('PY'),T['RegN'][g('Region')],len(g('NHere'))); await b.shot('rt_house')
    ks=list(g('NHere')); pos=lambda:[(g('NX')[k],g('NY')[k]) for k in ks]
    a=pos(); await S(3); out['moved']=[a,pos()]
    await b.press('S',.05); await S(.3); await b.press('S',.05); await S(.8); out['left']=(g('Area'),g('PX'),g('PY'))
    # road east
    p.go(0,60,24,2); await S(.6)
    e=time.time()+4
    while g('Area')==0 and time.time()<e: await b.press('D',.1)
    await S(.8); out['road']=(g('Area'),g('PX'),g('PY'),T['RegN'][g('Region')]); await b.shot('rt_road')
    p.go(21,61,12,2); await S(.6)
    e=time.time()+4
    while g('Area')==21 and time.time()<e: await b.press('D',.1)
    await S(.8); out['town1']=(g('Area'),g('PX'),g('PY')); await b.shot('rt_town1')
    tr=list(g('Trophies')); g('Trophies')[0]=0
    p.go(5,61,24,2); await S(.6)
    for _ in range(4): await b.press('D',.08); await S(.05)
    await S(.3); out['locked']=(g('Mode'),g('Area'),g('PX'),g('Line')); await b.shot('rt_locked'); await ready(b,g,p)
    g('Trophies')[0]=1
    e=time.time()+4
    while g('Area')==5 and time.time()<e: await b.press('D',.1)
    await S(.6); out['open']=(g('Area'),g('PX'),g('PY'),T['RegN'][g('Region')])
    e=time.time()+3
    while g('Area')==21 and time.time()<e: await b.press('A',.1)
    await S(.5); out['back']=(g('Area'),g('PX'),g('PY'))
async def tour(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p)
    for n,(a,x,y) in dict(inn=(27,55,34),guns=(27,23,31),shop=(3,55,18),heal=(3,7,20)).items():
        p.go(a,x,y,3); await S(2.2); out[n]=(T['RegN'][g('Region')],len(g('NHere'))); await b.shot('rt_'+n); await ready(b,g,p)
    for i,(a,y) in enumerate(((21,36),(22,12),(23,12),(23,36),(24,36),(25,36))):
        p.go(a,30,y,2); await S(.75); await b.shot(f'rt_r{i}'); out[f'r{i}']=(T['RegN'][g('Region')],g('Mode'))
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))
async def nav(b,g,i,n=20):
    for _ in range(n):
        if g('Cursor')==i: return True
        await b.press('S',.03)
    return g('Cursor')==i
async def menu(b,g,i):
    for _ in range(12):
        await b.press('Tab',.04); await asyncio.sleep(.15)
        if g('Mode')==4: break
        await ready(b,g,b.p)
    # i is the row of the old one-page menu: {old: (row now, app inside the holo cast)}
    row,app={0:(0,0),1:(0,1),2:(0,None),3:(0,4),4:(0,8),5:(0,9),6:(0,5),10:(0,6),12:(0,7),18:(0,2),19:(0,3),7:(1,None),8:(2,None),9:(3,None),11:(4,None),13:(5,None),14:(6,None),15:(7,None),17:(8,None),16:(9,None)}[i]
    await nav(b,g,row); await b.press('E'); await asyncio.sleep(.15)
    if app is not None: await nav(b,g,app); await b.press('E'); await asyncio.sleep(.15)
async def grow(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p); p.go(0,31,41,0); await S(.7)
    keep=list(g('Trophies'))
    for i in range(15): g('Trophies')[i]=int(i<4)
    p.refresh(); await S(.5); await ready(b,g,p); team(b,g,p,[0,N('Tapkit')+1,N('Vinylet')+2,1],[25,24,30,12])
    await menu(b,g,2); out['holo']=(g('Mode'),g('Sub')); await nav(b,g,11); await b.press('E'); await S(.8); out['troph']=g('Msg'); await b.shot('gr_troph'); await b.press('X'); await S(.15)
    await nav(b,g,13); await b.press('E'); await S(.1); out['holo4']=g('Msg')
    g('Trophies')[4]=1; p.refresh()
    await b.press('E'); out['arm']=g('Msg'); await b.press('E'); await S(.7); out['anim']=(g('Mode'),list(g('GOld')),list(g('GNew'))); await b.shot('gr_h1'); await S(1.5); await b.shot('gr_h2'); await S(1.6); await b.shot('gr_h3'); await b.press('E'); await S(.2); out['after']=(g('Mode'),g('Sub'),[D['Names'][i] for i in g('PSpecies')],list(g('PHP')))
    await nav(b,g,12); await b.press('E'); await S(.1); out['cmb']=g('Msg'); await b.press('E'); await S(.6); await b.shot('gr_c1'); await S(3.4); await b.shot('gr_c3'); await b.press('E'); await S(.2); out['cmbafter']=(g('Mode'),[D['Names'][i] for i in g('PSpecies')],list(g('PLevel')))
    await b.press('E'); await S(.1); out['none']=g('Msg'); await b.shot('gr_none')
    await ready(b,g,p); fill(g,'Trophies',keep); p.refresh(); await menu(b,g,4)
    for _ in range(26): await b.press('S',.02)
    await b.shot('gr_notes'); await ready(b,g,p)
async def fight1(*a): await fight(*a,ds=(1,))
async def fight59(*a): await fight(*a,ds=(59,))
async def fight(unreal,call_tool,src,out,ds=(64,)):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p); big=N('Stormbellow'); team(b,g,p,[big]*3,[50]*3)
    for d in ds:
        p.start_duel(d); await until(lambda:g('Mode')==2); foes=[]; shots=0
        e=time.time()+40
        while time.time()<e and g('Mode') in (2,5):
            if g('ShownI')==1 and g('Phase')==1 and not shots: shots=1; await S(.3); await b.shot(f'fi_{d}')
            if g('Phase')==1: await b.choose(0)
            elif g('Phase')==2: await b.choose(1); 
            elif g('Phase')==5: await b.press('E')
            elif g('Phase')==0: await b.press('E',.02)
            elif g('Phase')==4: await b.press('S'); await b.press('E')
            else: await b.press('X')
            if g('ShownI') not in foes: foes.append(g('ShownI'))
            if d==59 and shots: break
        out[d]=(T['RName'][d-1],foes,g('Mode'),g('Beat')[d-1])
        if g('Mode')==2: p.go(0,31,41,0); await S(.6)
        await ready(b,g,p)
async def shops(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p); keep=list(g('Trophies')); hm=list(g('Homes')); rd=list(g('Rides'))
    for i in range(15): g('Trophies')[i]=int(i<2)
    p.refresh(); g('Homes')[2]=0; g('Rides')[4]=0
    r=json.load(open(src+'pocket/rooms.json')); s=next(q for q in r['spots'] if q[3]==31); h=next(q for q in r['spots'] if q[3]==30)
    for n,(a,x,y,_) in dict(ride=s,heal=h).items():
        for dy,k in ((1,3),):
            p.go(a,x,y+1,3); await S(.7); await b.press('E'); await S(.3); out[n]=(g('Mode'),g('Shop'),g('Line')[:60])
            if g('Mode')==8: await nav(b,g,4); await b.press('E'); await S(.1); out['lock']=g('Msg'); await b.shot('sh_lock')
            await ready(b,g,p)
    for i in range(3): g('Trophies')[i]=1
    p.refresh(); p.go(s[0],s[1],s[2]+1,3); await S(.7); await b.press('E'); await S(.2); await nav(b,g,4); await b.press('E'); await S(.1); out['open']=(g('Won7'),g('Msg')); await ready(b,g,p)
    fill(g,'Trophies',keep); fill(g,'Homes',hm); fill(g,'Rides',rd); p.refresh()
    # chest and sign and trainer talk
    q=json.load(open(src+'pocket/routes.json'))['sp'][0]; sol=g('SolT')[21]
    for n,(x,y) in dict(sign=q['s0'],chest=q['c'],hunter=q['t0']).items():
        dx,dy,d=next((i,j,d) for i,j,d in ((0,1,3),(0,-1,0),(1,0,1),(-1,0,2)) if sol[(y+j)*64+x+i] in '.gpavsc')
        c=g('Coins'); p.go(21,x+dx,y+dy,d); await S(.7); await b.press('E'); await S(.4); out[n]=(g('Line'),g('Coins')-c,g('Pending'))
        for _ in range(20):
            if g('Mode')!=3 or g('Pending'): break
            await b.press('E')
        if g('Pending'): await b.press('X')
        await ready(b,g,p)
    p.go(21,30,12,2); await S(.7); await menu(b,g,5); await S(.3); out['map']=(g('Mode'),g('MapFrom')); 
    for i in range(3,15): g('Trophies')[i]=0
    await nav(b,g,12); await b.press('E'); await S(.1); out['maplock']=g('Msg'); await b.shot('sh_map'); fill(g,'Trophies',keep); await ready(b,g,p)
async def music(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p)
    await menu(b,g,13); out['sub']=(g('Mode'),g('Sub'),g('Tune')); await nav(b,g,6); await b.press('E'); await S(.3); out['pick']=(g('Jam'),g('Tune')); await b.shot('mu_1')
    p.go(3,55,18,3); await S(.6); out['stays']=g('Tune'); await menu(b,g,13); await nav(b,g,21,30); await b.press('E'); await S(.2); out['shuffle']=(g('Jam'),g('Tune'))
    if g('Link')=='': await nav(b,g,23,30); await b.press('E')   # a saved link would open a real browser
    await S(.1); out['nolink']=(g('Msg'),g('Link'))
    await nav(b,g,22,30); await b.press('E'); await S(.8); out['box']=(g('Mode'),str(g('LinkW'))[:60]); await b.shot('mu_2')
    for t in ('javascript:x.y','hello','file:///etc/x.y','example.com/my-mix','https://example.com/list?id=42'):
        if g('Mode')!=15: await nav(b,g,22,30); await b.press('E'); await S(.3)
        p.close_link(t,True); await S(.15); out[t]=(g('Mode'),g('Link'),g('Msg'))
    await b.shot('mu_3'); await nav(b,g,0,30); await b.press('E'); await S(.2); out['auto']=(g('Jam'),g('Tune')); await ready(b,g,p)
async def last(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p)
    team(b,g,p,[N('Tapkit'),N('Stormbellow')],[13,50]); fill(g,'PXP',[130,0]); fill(g,'PHP',[40,240])
    # save and load on a road and in a house
    for n,(a,x,y) in dict(road=(22,30,36),home=(27,23,31)).items():
        p.go(a,x,y,0); await S(.6); await ready(b,g,p); p.save_game(); p.go(0,31,41,0); await S(.6); p.load_game(); await S(.2); out['load '+n]=(g('Area'),g('PX'),g('PY'),len(g('Beat')),len(g('Found')),g('Link')); await ready(b,g,p)
    # growing after a normal battle
    p.go(0,31,41,0); await S(.6); await ready(b,g,p); p.start_battle(N('Pebbin'),14,0); await until(lambda:g('Mode')==2)
    e=time.time()+25; q=list(g('PSpecies'))[0]; seen=0
    while time.time()<e and g('Mode') in (2,5):
        if g('Phase')==1: await b.choose(0)
        elif g('Phase')==2:
            await b.choose(1) if seen else await b.press('D'); 
            if not seen: seen=1; await S(.2); await b.shot('la_moves')
        elif g('Phase')==4: await b.press('S'); await b.press('E')
        else: await b.press('E',.02)
    out['grow']=(D['Names'][q],g('Mode'),[D['Names'][i] for i in g('GNew')],list(g('PLevel')))
    if g('Mode')==14: await S(3.8); await b.shot('la_grow'); await b.press('E'); await S(.3); out['then']=g('Mode')
    # catching sounds play without trouble, one weapon per kind of light
    await ready(b,g,p); team(b,g,p,[N('Stormbellow')],[50])
    await menu(b,g,2); await nav(b,g,11); await b.press('E'); await S(.9); await b.shot('la_troph'); await ready(b,g,p)
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))
async def catchs(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index; await ready(b,g,p); team(b,g,p,[N('Stormbellow')],[50]); own=list(g('OwnW'))
    for w in (0,1): g('OwnW')[w]=1
    p.start_battle(N('Mossolith'),45,0); await until(lambda:g('Mode')==2)
    e=time.time()+15
    while time.time()<e and g('Mode')==2:
        if g('Phase')==1: await b.choose(3)
        elif g('Phase')==3:
            if abs(g('AimX'))<16 and abs(g('AimY'))<14 and g('Aimed')>.3: await b.press('E',.02)
            else: await S(.005)
        elif g('BtlFx')==3: out['light']=(g('Weapon'),g('Line')); break
        else: await b.press('E',.02)
    p.go(0,31,41,0); await S(.6); await ready(b,g,p); fill(g,'OwnW',own)

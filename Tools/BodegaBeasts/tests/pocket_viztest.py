exec(open(src_+'pocket_itemtest.py').read())
async def viz(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; N=D['Names'].index
    async def watch(t=2.5):
        fr=[]; e=time.time()+t
        while time.time()<e: fr.append([round(x,2) for x in g('VizB')]); await S(.05)
        return dict(n=len(fr),max=[max(c) for c in zip(*fr)],min=[min(c) for c in zip(*fr)],mean=round(sum(map(sum,fr))/len(fr)/12,2),last=fr[-1],peaks=[round(x) for x in g('VizP')])
    await b.press('X'); await S(1.5); out['title']=(g('Mode'),g('Tune'),await watch()); await b.shot('vz_title')
    await ready(b,g,p); await S(1); out['walk']=(g('Tune'),await watch()); await b.shot('vz_walk'); await S(.4); await b.shot('vz_walk2')
    v=g('Volume')
    p.start_battle(N('Brickit'),12,0); await until(lambda:g('Mode')==2); await skip(b,g); await S(1); out['fight']=(g('Tune'),await watch(2)); await b.shot('vz_wild')
    await b.choose(5); await skip(b,g); await ready(b,g,p)
    p.start_duel(1); await until(lambda:g('Mode')==2); await skip(b,g); await S(1); out['dojo']=(g('Tune'),await watch(2)); await b.shot('vz_dojo')
    await b.choose(5); await skip(b,g); await ready(b,g,p)
    await menu(b,g,13); await S(.5); await b.shot('vz_player'); out['player']=(g('Mode'),g('Sub'))
async def quiet(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep; await ready(b,g,p)
    mix=unreal.load_asset('/Game/Wildspark/Audio/SMX_Wildspark'); sc=unreal.load_asset('/Game/Wildspark/Audio/SC_Wildspark'); w=b.w; G=unreal.GameplayStatics
    for lv in (.2,0.0,.8):
        G.set_sound_mix_class_override(w,mix,sc,lv,1.0,0.0,True); await S(1.8); q=[]
        for _ in range(20): q.append(list(g('VizB'))); await S(.05)
        out[lv]=(round(sum(map(sum,q))/240,3),round(max(map(max,q)),2))
    g('Music').stop(); await S(1.5); out['music off']=[round(x,2) for x in g('VizB')]
    fx=unreal.load_asset('/Game/WildsparkPocket/Audio/FX_Boom')
    for _ in range(3): G.play_sound2d(w,fx,1.0,1.0); await S(.15)
    out['only an effect']=[round(x,2) for x in g('VizB')]
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))

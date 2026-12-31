import asyncio,time,json
async def run(unreal,call_tool,src,part,limit=75):
    out={}
    try: await asyncio.wait_for(go(unreal,call_tool,src,part,out),limit)
    except asyncio.TimeoutError: out['TIMED OUT']=True
    except Exception:
        import traceback; out['ERR']=traceback.format_exc()[-700:]
    return out
KEYS=('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','Rides','Ruins','Beat','HMP','Area','PX','PY','Dex')
async def go(unreal,call_tool,src,part,out):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; H=json.load(open(src+'pocket/heights.json')); D=H['D']
    W=[(k//4096,k%64,k%4096//64,a,x,y) for k,a,x,y in zip(D['WKey'],D['WA'],D['WX'],D['WY'])]; S=[(k//4096,k%64,k%4096//64,i) for k,i in zip(D['SKey'],D['SId'])]
    snap=lambda:[list(g(k)) if hasattr(g(k),'__len__') else g(k) for k in KEYS]
    async def until(f,t=3):
        e=time.time()+t
        while time.time()<e and not f(): await asyncio.sleep(.02)
        return f()
    async def at(a,x,y,d,w=.12): p.go(a,x,y,d); await asyncio.sleep(w); b.sol=g('Sol')
    async def talk():
        for _ in range(40):
            if g('Mode')!=3: break
            await b.press('E',.02)
    async def team(lv,sp=(14,26,8,95,20,40)):
        for a,v in (('PSpecies',sp),('PLevel',[lv]*6),('PXP',[0]*6),('PHP',[40]*6)):
            q=g(a); q.resize(6)
            for i,x in enumerate(v): q[i]=x
        p.heal_team()
    async def duel(secs,shot=None):
        e=time.time()+secs; t=0; used=set()
        while time.time()<e and g('Mode') in(2,5):
            if g('Mode')==5 or g('Phase')==0:
                if g('Mode')==2: await b.press('E',.02)
                await asyncio.sleep(.02); continue
            ph=g('Phase')
            if ph==1: t+=1; await b.choose(0)
            elif ph==2:
                if shot and t==1: await asyncio.sleep(1); await b.shot(shot)
                k=[1,2,5,6,7,8,3,4][t%8] if g('PLevel')[0]>=38 else 1
                used.add(k); await b.choose(k)
            elif ph==5:
                want=0
                for _ in range(8):
                    if g('Cursor')==want: break
                    await b.press('S')
                await b.press('E')
            elif ph==4:
                i=next((i for i,h in enumerate(g('PHP')) if h>0),0)
                for _ in range(12):
                    if g('Cursor')==i: break
                    await b.press('S')
                await b.press('E')
        out['dbg']=(g('Mode'),g('Phase'),g('Cursor'),g('Line')[:40],list(g('PHP')),g('RHP')); return t,sorted(used)
    async def leave():
        for _ in range(500):
            if g('Mode')==1: return
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            elif g('Mode')==2 and g('Phase') in(2,3,5): await b.press('X')
            elif g('Mode')==2 and g('Phase')==4:
                i=next((i for i,h in enumerate(g('PHP')) if h>0),0)
                for _ in range(12):
                    if g('Cursor')==i: break
                    await b.press('S')
                await b.press('E')
            else: await b.press('E',.02)
    if part!='start': out['was']=(g('Mode'),g('Phase'),g('Cursor'),g('Line')[:30]); await leave()
    if part.startswith('trainers') and g('Weapon')!=23:
        g('OwnW')[23]=1; p.spot(7); await asyncio.sleep(.05); await b.press('W'); await b.press('E'); await b.press('X'); out['weapon']=g('Weapon')
    if part=='start':
        await asyncio.sleep(.4); await b.press('E'); await asyncio.sleep(.2)
        if g('Mode')==7: await b.press('W'); await b.press('E'); await asyncio.sleep(.2); await talk()
        out['snap']=snap()[:-1]; out['mode']=g('Mode')
        await b.press('Tab'); await asyncio.sleep(.1); await b.shot('w_menu')
        for _ in range(5): await b.press('S')
        await b.press('E'); await asyncio.sleep(.1); out['map']=(g('Mode'),g('Cursor'),g('Fare')); await b.press('D'); await b.press('D'); await b.press('D'); await asyncio.sleep(.1); out['fare']=(g('Cursor'),g('Fare'),g('Coins')); await b.shot('w_map')
        await b.press('E'); await until(lambda:g('Mode')==1,4); await asyncio.sleep(.5); out['arrive']=(g('Area'),g('Region'),g('PX'),g('PY'),g('Coins')); await b.shot('w_town0')
        await b.press('R'); await asyncio.sleep(.1); out['noride']=(g('Mode'),g('Line')[:40]); await talk()
    if part.startswith('doors'):
        n0,n1=map(int,part[5:].split('-')); bad=[]; n=0
        L=sorted({(a,x,y,A,X,Y) for a,x,y,A,X,Y in W if (5<=a<15) and not((a,x-1,y,A,X,Y) in W)})
        for a,x,y,A,X,Y in L[n0:n1]:
            await at(a,x,y+1,3,.05); await b.press('W',.02); ok=await until(lambda:g('Area')==A,1.5); await asyncio.sleep(.05); inn=(g('Area'),g('PX'),g('PY'),g('Region'))
            if inn[:3]!=(A,X,Y): bad.append(('in',a,x,y,inn)); continue
            await b.press('S',.02); await asyncio.sleep(.25)
            for _ in range(3):
                if g('Area')==a: break
                await b.press('S',.02); await asyncio.sleep(.25)
            if (g('Area'),g('PX'),g('PY'))!=(a,x,y+1): bad.append(('out',a,x,y,(g('Area'),g('PX'),g('PY'))))
            n+=1
        out['doors']=(len(L),n,bad)
    if part=='spots':
        res={}
        for a,x,y,i in S:
            if a in(2,) or 5<=a<15:
                if a==2 and i not in(31,32,33,3,22): continue
                if a>4 and i in (30,31,33) and a%3: continue
                if (a,i) in res: continue
                d=next(((dx,dy,k) for dx,dy,k in((0,1,3),(0,-1,0),(1,0,1),(-1,0,2)) if H_ok(H,a,x+dx,y+dy)),None)
                if not d: res[a,i]='BLOCKED'; continue
                await at(a,x+d[0],y+d[1],d[2],.04); await b.press('E',.02); await asyncio.sleep(.04); res[a,i]=g('Line')[:26] if g('Mode')==3 else 'mode%d'%g('Mode')
                if g('Mode')==8:
                    if a==5: await b.shot('w_rides')
                    await b.press('X',.02)
                await talk()
        out['spots']={'%d/%d'%k:v for k,v in res.items()}
    if part=='rides':
        p.set_editor_property if 0 else None
        for i in range(4): p.start_duel(13); g('Beat')[12]=0; p.win_duel(); await asyncio.sleep(.02)
        for i in range(8): p.start_duel(44); g('Beat')[43]=0; p.win_duel()
        g('Trophies')[12]=0; g('Trophies')[14]=0; g('Beat')[12]=0; g('Beat')[43]=0; p.refresh(); p.start_battle(5,2,0)
        for _ in range(300):
            if g('Mode')==1: break
            if g('Mode')==2 and g('Phase')==1: await b.choose(5)
            else: await b.press('E',.02)
        out['rich']=(g('Coins'),g('Mode'))
        t=next(s for s in S if s[0]==8 and s[3]==31); await at(8,t[1],t[2]+1,3); await b.press('E'); await asyncio.sleep(.1)
        for i in range(5): await b.press('E'); out['buy%d'%i]=(g('Coins'),g('Msg')[:32]); (await b.shot('w_garage') if i==2 else None); await b.press('S')
        await b.press('X'); w=H['wp'][6]; await at(8,w[2],w[3],0,.3)
        sp={}
        for r in range(4):
            out['ride%d'%r]=g('Ride'); await at(8,10,24,2,.2) if 0 else None
            p.go(8,8,24,2); await asyncio.sleep(.1); x0=g('PX'); T=time.time(); await b.press('D',.8); sp[g('Ride')]=round((g('PX')-x0)/(time.time()-T),1); await asyncio.sleep(.1); await b.shot('w_ride%d'%r); await b.press('R'); await asyncio.sleep(.1)
        out['speed']=sp; out['ride_end']=g('Ride')
        await at(8,w[2],41,0,.2); await b.press('S',.9); await asyncio.sleep(.3); out['sail']=(g('Afloat'),g('PX'),g('PY')); await b.press('D',.3); await asyncio.sleep(.2); await b.shot('w_boat'); await b.press('W',1.2); await asyncio.sleep(.2); out['shore']=(g('Afloat'),g('PY'))
        await b.press('Tab'); [await b.press('S') for _ in range(5)]; await b.press('E'); [await b.press('D') for _ in range(3)]; await asyncio.sleep(.1); out['skyfare']=(g('Cursor'),g('Fare')); await b.press('E'); await asyncio.sleep(.8); await b.shot('w_fly'); await until(lambda:g('Mode')==1,3); out['sky']=(g('Area'),g('Region'))
    if part.startswith('puzzle'):
        import heapq
        for k in (int(part[6:]),):
            for _ in range(300):
                if g('Mode')==1: break
                if g('Mode')==2 and g('Phase')==1: await b.choose(5)
                else: await b.press('E',.02)
            await team(30)
            await at(19+k//16,(k%16%4)*16+7,(k%16//4)*12+3,3,.3); g('Ruins')[k]=0; await b.press('E'); await asyncio.sleep(.1); n=g('PN'); out['open%d'%k]=(g('Mode'),n,list(g('PZ')),g('PB')); await b.shot('w_puz%d'%k)
            if k==0: await b.press('E'); await asyncio.sleep(.1); await b.shot('w_hint')
            st=tuple(g('PZ')); goal=tuple(range(n*n)); Wt=1 if n==3 else 3
            h=lambda s:sum(abs(t%n-i%n)+abs(t//n-i//n) for i,t in enumerate(s) if t!=n*n-1)
            def solve():
                Q=[(Wt*h(st),0,st,())]; seen={st}; e=time.time()+25
                while Q and time.time()<e:
                    f,c,s,pa=heapq.heappop(Q)
                    if s==goal:
                        r=[]
                        while pa: r.append(pa[1]); pa=pa[0]
                        return r[::-1]
                    z=s.index(n*n-1)
                    for key,dx,dy in(('D',1,0),('A',-1,0),('S',0,1),('W',0,-1)):
                        x,y=z%n-dx,z//n-dy
                        if 0<=x<n and 0<=y<n:
                            t=list(s); j=y*n+x; t[z],t[j]=t[j],t[z]; t=tuple(t)
                            if t not in seen: seen.add(t); heapq.heappush(Q,(Wt*h(t)+c+1,c+1,t,(pa,key)))
            m=solve(); out['moves%d'%k]=m and len(m)
            for key in m or []: await b.press(key,.02)
            await asyncio.sleep(.1); out['done%d'%k]=(g('PDone'),g('Moves'),g('Mode')); await b.shot('w_done%d'%k) if k==0 else None
            await asyncio.sleep(.8); await b.press('E'); await asyncio.sleep(.1); out['wake%d'%k]=(g('Mode'),g('Line')[:40],g('Pending'),g('Ruins')[k]); await talk(); await until(lambda:g('Mode') in(2,5),1)
            out['foe%d'%k]=(g('FoeS'),g('FoeL'))
            if k==0:
                await until(lambda:g('Mode')==2 and g('Phase')==1 or False,.1)
                for _ in range(80):
                    if g('Mode')==2 and g('Phase')==1: break
                    if g('Mode')==2: await b.press('E',.02)
                    await asyncio.sleep(.02)
                await asyncio.sleep(1); await b.shot('w_leg')
                for _ in range(3):
                    if g('Mode') not in(2,5): break
                    b.p.set_editor_property('FoeHP',1) if 0 else None
                    await b.battle(True,18); out.setdefault('blog',[]).append((b.log[-1],dict(b.stats),g('FoeHP'),g('FoeMax'),g('Phase')))
                out['catch']=(g('Ruins')[0],g('Dex')[224],g('Mode'),list(g('PSpecies')))
            else:
                for _ in range(200):
                    if g('Mode')==1: break
                    if g('Mode')==2 and g('Phase')==1: await b.choose(5)
                    else: await b.press('E',.02)
                out['ran']=(g('Mode'),g('Ruins')[k]); await b.press('E'); await asyncio.sleep(.1); out['again']=(g('Line')[:40],g('Pending')); await b.press('X')
    if part.startswith('trainers'):
        a_,b_=map(int,part[8:].split('-'))
        for A,x,y,ri in sorted(H['trn'],key=lambda t:t[3])[a_:b_]:
            L=list(p.get_editor_property('RLv'))[ri]; await team(min(50,L+12)); d=next((dx,dy,k) for dx,dy,k in((0,1,3),(1,0,1),(-1,0,2)) if H_ok(H,A,x+dx,y+dy)); await at(A,x+d[0],y+d[1],d[2],.3); await b.press('E'); await asyncio.sleep(.1); tk=(g('Line')[:30],g('Pending'),g('TalkTo'))
            if ri in(13,43): await asyncio.sleep(.6); await b.shot('w_tr%d'%ri)
            await talk(); await until(lambda:g('Mode') in(2,5),1); r=await duel(45,'w_d%d'%ri if ri in(13,43) else None); await talk(); out['t%d'%ri]=(tk,p.get_editor_property('RName')[ri],L,r,g('Mode'),g('Area'),g('Beat')[ri],g('Won7'))
    if part=='dad':
        g('Trophies')[12]=0; await at(2,6,8,3,.2); await b.press('E'); await asyncio.sleep(.1); out['locked']=(g('Area'),g('Line')[:40]); await talk(); g('Trophies')[12]=1; await b.press('E'); await until(lambda:g('Area')==18); await asyncio.sleep(.4); out['in']=(g('Area'),g('Region'),g('PX'),g('PY')); await b.shot('w_dad')
        for _ in range(3): await b.press('S',.02); await asyncio.sleep(.25)
        out['out']=(g('Area'),g('PX'),g('PY'))
    if part.startswith('wild'):
        r=out['wild']={}; w0,w1=map(int,part[4:].split('-')); await team(6)
        for a in range(w0,w1):
            sol=H['towns'][a-5] if a<15 else H['caves'][a-15]
            for q in range(1 if a<15 else 4):
                c=[(i%64,i//64) for i,t in enumerate(sol) if t in 'gpavsc' and (a<15 or (i%64//32)+(i//64//24)*2==q)]
                if not c: continue
                x,y=c[len(c)//2]; await at(a,x,y,0,.02); t=time.time()+3.5; k=0
                while time.time()<t and g('Mode')==1:
                    p.set_editor_property('Grace',0) if 0 else None
                    b.p.arrive(); k+=1
                    if k%40==0: await asyncio.sleep(0)
                if a in(5,15) and q==0:
                    pass
                r['%d.%d'%(a,q)]=(g('FoeS'),g('FoeL'),g('Arena')) if g('Mode') in(2,5) else 'none'
                p.heal_team(); await leave()
    if part=='save':
        g('Trophies')[14]=1; await at(15,15,21,3,.1); p.save_game(); out['s']=snap(); f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await asyncio.sleep(2); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t)); await b.shot('w_cave')
    if part=='loaded': await asyncio.sleep(.4); out['s']=snap()
def H_ok(H,a,x,y):
    s={2:H['s2'],3:H['s3'],4:H['s4']}.get(a) or (H['towns'][a-5] if a<15 else H['caves'][a-15] if a<19 else H['ruins'][a-19]); return s[y*64+x] in '.gpavsc'

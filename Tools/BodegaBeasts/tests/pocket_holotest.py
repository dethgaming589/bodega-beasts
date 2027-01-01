"""Holo cast apps, homes in every town, and the boat and plane you steer yourself.  part: menu, homes, boat, plane"""
import asyncio,time,json,math,collections
async def run(unreal,call_tool,src,part='menu'):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; S=asyncio.sleep; out={}; T=json.load(open(src+'pocket/tables.json')); end=time.time()+85
    async def free():
        for _ in range(60):
            if g('Mode')==1 and g('WarpT')<=0: return True
            m=g('Mode'); await b.press('X' if m in (4,7,8,9,10,12,16,19,20) else 'E',.02); await S(.04)
        return False
    async def to(c,n=14):
        for _ in range(n):
            if g('Cursor')==c: return
            await b.press('S',.02)
    out['free']=await free(); out['coins']=g('Coins'); out['ready']=(g('Area'),g('PX'),g('PY'))
    if part=='menu':
        if g('Area') not in (0,1,2): p.call_method('Go',(0,31,41,0)); await S(.9)
        await b.press('Tab'); await S(.1); out['tab']=(g('Mode'),g('Sub')); await b.shot('ho_tab'); await to(0); await b.press('E'); await S(.1); out['cast']=(g('Mode'),g('Sub')); await b.shot('ho_cast')
        for i,n in enumerate('team gear meadow rides style story notes map calls shelf combo grow'.split()):
            await to(i); out['at'+n]=g('Cursor'); await b.press('E'); await S(.15); r=(g('Mode'),g('Sub'),g('Cursor'),str(g('Msg'))[:40]); await b.shot('ho_'+n)
            if i<9:
                await b.press('X'); await S(.15)
                if g('Mode')==1: r+=('closed',); await b.press('Tab'); await S(.1); await to(0); await b.press('E'); await S(.1)
            out[n]=r+((g('Mode'),g('Sub'),g('Cursor')),)
        await free()
    if part=='tap':
        q=g('TTest')
        async def tap(x,y,w=.25): q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(w)
        if not g('TOn'):
            await b.press('Tab'); await S(.2); await to(6); await b.press('E'); await S(.3)
            await b.press('X'); await S(.2)
        out['touch']=(g('TouchM'),g('TOn'))
        for i,n in enumerate('team gear meadow rides style story notes map calls shelf combo grow'.split()):
            await free(); await b.press('Tab'); await S(.2); await tap(290,27); a=(g('Mode'),g('Sub')); (await b.shot('ht_cast')) if i==0 else None
            await tap(60,31+11.2*i); r=(g('Mode'),g('Sub'),g('Cursor'),g('Call'),str(g('Msg'))[:24])
            if r[:2]==(4,5) and i!=9: await tap(60,31+11.2*i); r+=(g('Mode'),g('Sub'),str(g('Msg'))[:24])
            out[n]=(a,r)
        await free(); p.call_method('Go',(1,32,24,0)); await S(1); p.call_method('StartVoyage',(1,1)); await S(.3); x=g('VoX'); await b.shot('ht_boat'); await free(); out['sailed']=g('Mode')
    if part=='homes':
        H=g('Homes'); old=list(H); out['homes']=len(H)
        for i in range(10):
            a,x,y=T['EsA'][i],T['EsX'][i]+2,T['EsY'][i]; H=g('Homes'); H[3+i]=0; p.call_method('Go',(a,x,y+1,3)); await S(.85); await b.press('W',.05); await S(.15); await b.press('E'); await S(.25); q=list(g('QText'))[:1] or [g('Line')]
            await b.shot('hm_%d'%i) if i in (0,3) else None
            sale=(g('Mode'),str(q)[:60]); await free(); H=g('Homes'); H[3+i]=1; await b.press('W',.05); await S(.1); await b.press('E'); await S(1.0); ins=(g('Area'),g('PX'),g('PY')); want=(T['EsR'][i],T['EsPX'][i],T['EsPY'][i])
            if i in (0,4,9): await b.shot('hi_%d'%i)
            await free(); await b.press('S',.3); await S(1.1); await free(); back=(g('Area'),g('PX'),g('PY')); out[i]=('ok' if ins==want and back[:2]==(a,x) and back[2]-y in (1,2) else 'BAD',sale,ins,want,back)
        H=g('Homes'); [H.__setitem__(k,v) for k,v in enumerate(old)]
    if part in('boat','plane'):
        k=1 if part=='boat' else 2; L=T['LandT']; W=96
        R=g('Rides'); R[3]=R[4]=1; Tr=g('Trophies'); [Tr.__setitem__(i,1) for i in range(10)]
        p.call_method('Go',(1,32,24,0)); await S(1); p.call_method('StartVoyage',(k,1)); await S(.2); out['start']=(g('Mode'),round(g('VoX')),round(g('VoY')),g('VoN')); await b.shot('vo_%s0'%part)
        P=[(T['PortX'][i],T['PortY'][i]) if k==1 else (4*T['MapX'][i],4*T['MapY'][i]) for i in range(13)]; goals=[i for i in range(13) if P[i][0]>=0 and i!=1]; cell=lambda v:(int(v[0]//16),int(v[1]//16)); ok=lambda c:0<=c[0]<96 and 0<=c[1]<54 and (k==2 or L[c[1]*96+c[0]]==0)
        # which harbors can be reached at all
        q=collections.deque([cell(P[1])]); par={q[0]:None}
        while q:
            c=q.popleft()
            for d in((1,0),(-1,0),(0,1),(0,-1)):
                n=(c[0]+d[0],c[1]+d[1])
                if n not in par and ok(n): par[n]=c; q.append(n)
        out['ports']=P; out['unreachable']=[i for i in goals if cell(P[i]) not in par and not any((cell(P[i])[0]+a,cell(P[i])[1]+b_) in par for a in(-1,0,1) for b_ in(-1,0,1))]
        goal=next(i for i in ((6,8,5,4,3) if k==1 else (5,)) if i in goals and i not in out['unreachable']); gc=min(par,key=lambda c:math.dist((c[0]*16+8,c[1]*16+8),P[goal])); way=[]; c=gc
        while c: way.append(c); c=par[c]
        way=way[::-1]; out['goal']=(goal,len(way)); i=0; shots=0
        while time.time()<end and g('Mode')==20 and g('VoN')!=goal:
            x,y=g('VoX'),g('VoY'); near=min(range(len(way)),key=lambda j:math.dist((way[j][0]*16+8,way[j][1]*16+8),(x,y))); t=way[min(len(way)-1,near+1)]; dx,dy=t[0]*16+8-x,t[1]*16+8-y
            await b.press(('D' if dx>0 else 'A') if abs(dx)>abs(dy) else ('S' if dy>0 else 'W'),.1); shots+=1
            if shots==12: await b.shot('vo_%s1'%part)
        out['there']=(round(g('VoX')),round(g('VoY')),g('VoN')); await b.shot('vo_%s2'%part); await S(.2); await b.press('E'); await S(1.2); out['landed']=(g('Mode'),g('Area'),g('PX'),g('PY'),T['MapA'][goal])
        await free(); p.call_method('Go',(1,32,24,0)); await S(1); p.call_method('StartVoyage',(k,1)); await S(.3); await b.press('X'); await S(.8); out['turned back']=(g('Mode'),g('Area'),g('PX'),g('PY'))
    return out

"""Real wild encounters with 0 and 4 trophies, card taps, and an old save made inside a leader's hall."""
import asyncio,time,json
async def run(unreal,call_tool,src,part):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    T=json.load(open(src+'pocket/tables.json')); dil=lambda v:b.G.set_global_time_dilation(b.w,v); N=list(g('Names'))
    async def free():
        for n in range(200):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and n%3==0 else 'E',.02); await S(.04)
    out['free']=await free()
    if part=='old': out['at']=(g('Area'),g('PX'),g('PY'),g('Region'),len(g('FlDone')),len(g('CWin')),len(g('Boul'))); await b.shot('ws_old'); return out
    if part=='tap':
        q=g('TTest')
        async def tap(x,y):
            q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(.25)
        await b.press('Tab'); await S(.3)
        for n in range(20):
            if g('Cursor')==6: break
            await b.press('S')
        for n in range(3):
            if g('TOn'): break
            await b.press('E'); await S(.2)
        out['ton']=(g('TouchM'),g('TOn')); await b.press('X'); await free(); b.p.call_method('StartCards',(3,)); await S(.5)
        await tap(22+68*4+30,104); out['element']=(g('Cursor'),g('CPh')); await tap(22+68*4+30,104); await S(.3); out['dealt']=(g('CPh'),len(g('CHand')),len(g('CDeck')))
        ks=T['CKs']; out['saw']=(g('Mode'),g('Cursor'),list(g('CHand'))); i=next((i for i,c in enumerate(g('CHand')) if ks[c]==0),0)
        await tap(80,24+18*i+8); (await tap(80,24+18*i+8)) if g('CPh')==1 else None; out['first']=(g('CPh'),g('KMon')[0]>=0,g('KMon')[4]>=0)
        for _ in range(40):
            if g('CPh')==2: break
            await tap(192,180)
        out['menu']=g('CPh'); await tap(14+124*2,182); await S(.2); out['check']=g('CPh'); await b.shot('ws_tap'); await tap(192,180); await S(.2); await tap(20,182); await S(.2); out['hand']=(g('CPh'),g('Cursor')); await tap(300,60); await S(.2); out['back']=g('CPh'); return out
    tr=list(g('Trophies')); tp=part
    for i in range(10): g('Trophies')[i]=int(i<tp)
    b.p.call_method('Refresh'); out['badges']=g('Badges'); dil(4.0); end=time.time()+95
    for a in ((0,21,6,18) if tp==0 else (21,9,13,18)):
        s=T['SolT'][a]; c=[(x,y) for y in range(1,47) for x in range(1,62) if s[y*64+x] in 'gc' and s[y*64+x+1]==s[y*64+x] and s[y*64+x-1]==s[y*64+x]]
        if not c: out[a]='nograss'; continue
        seen=[]; x,y=c[len(c)//3]; stop=time.time()+22
        while time.time()<min(stop,end) and len(seen)<9:
            b.p.call_method('HealTeam'); b.p.call_method('Go',(a,x,y,2)); await S(.12); k='A'
            for n in range(60):
                if g('Mode')!=1: break
                await b.press(k,.01); k='D' if k=='A' else 'A'; await S(.03)
            if g('Mode') in (2,5):
                f=g('FoeS'); seen.append((N[f],T['NeedT'][f])); e=time.time()+6
                while g('Mode') in (2,5) and time.time()<e+4:
                    if g('Mode')==2 and g('Phase')==1: await b.choose(5)
                    elif g('Mode')==2 and g('Phase') in (2,4,7): await b.press('X',.02)
                    else: await b.press('E',.02)
                    await S(.02)
            await free()
        out[a]=(seen,g('Mode'),g('Phase'))
    dil(1.0)
    for i in range(len(tr)): g('Trophies')[i]=tr[i]
    b.p.call_method('Refresh'); return out

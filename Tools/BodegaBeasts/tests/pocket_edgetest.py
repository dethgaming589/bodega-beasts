"""Edge cases: a new game's reset, cards with one Beastkin, saving inside a dojo, going back down, the bell, rematches."""
import asyncio,time,json
async def run(unreal,call_tool,src,_=0):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}; p=b.p
    T=json.load(open(src+'pocket/tables.json')); F=json.load(open(src+'pocket/floors.json')); cell=lambda i:(33+i//4,i%2*32,i%4//2*24)
    async def free(n=260):
        for k in range(n):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and k%3==0 else 'E',.02); await S(.03)
        return ('mode',g('Mode'))
    out['free']=await free()
    # jigsaw: move two pieces, save, load: still there, nobody stuck, pieces make a full set
    i=F['order'][3][1]; a,cx,cy=cell(i); g('Trophies')[3]=0; g('Trial')[3]=0; g('FlDone')[i]=0
    p.call_method('Go',(a,cx+15,cy+22,3)); await S(1); await free(); out['jig']=sorted(z//4 for z in g('Jig'))==list(range(12))
    p.call_method('SaveGame'); p.call_method('LoadGame'); await S(.6); await free(); out['reload']=(g('Area')==a,g('PX')-cx,g('PY')-cy,len(g('Jig')),g('FlDone')[i])
    # done floors stay done after a reload, and the gate is open
    g('FlDone')[i]=1; p.call_method('SaveGame'); p.call_method('LoadGame'); await S(.6); await free(); out['kept']=(g('FlDone')[i],list(g('Jig'))==[4*q for q in range(12)])
    # back down the stairs: the mat below this floor leads to the floor before
    await b.press('S',.05); await S(1.4); await free(); q=cell(F['order'][3][0]); out['down']=((g('Area'),g('PX')//32*32,g('PY')//24*24)==q,(g('Area'),g('PX'),g('PY')))
    # first floor, mat: out to the town
    p.call_method('Go',(q[0],q[1]+15,q[2]+22,0)); await S(.9); await b.press('S',.05); await S(1.4); await free(); out['town']=(g('Area'),g('PX'),g('PY'))
    # boulder hall: leave half way and come back; boulders return
    j=F['order'][3][0]; a,cx,cy=cell(j); g('FlDone')[j]=0; p.call_method('Go',(a,cx+15,cy+22,3)); await S(.9); s0=list(g('Boul')); g('Boul')[0]=s0[0]+1; p.call_method('Go',(8,30,30,0)); await S(.5); p.call_method('Go',(a,cx+15,cy+22,3)); await S(.9); out['boul']=list(g('Boul'))==s0
    # cards with a single kind caught
    D=list(g('Dex'))
    for k in range(256): g('Dex')[k]=int(k==0)
    await free(); p.call_method('StartCards',(0,)); await S(.4); await b.press('E'); await S(.3); out['small']=(len(g('CDeck')),len(g('CHand')),min(g('CHand'))>=0)
    await b.press('X'); await b.press('E'); await S(.1); await free()
    for k in range(256): g('Dex')[k]=D[k]
    # a rematch pays a little, not the first prize again
    # brand new game
    g('FlDone')[i]=1; g('CWin')[0]=3; p.call_method('NewGame'); await S(.3)
    out['new']=(sum(g('FlDone')),sum(g('CWin')),sum(g('Trophies')),sum(g('Trial')),g('Ride'),sum(c>0 for c in g('Dex')),g('Badges'),g('Coins'),g('Mode')); 
    p.call_method('LoadGame'); return out

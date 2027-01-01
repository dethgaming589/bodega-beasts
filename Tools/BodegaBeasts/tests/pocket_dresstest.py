"""Puts on every dress, skirt, pair of heels and hat, with a picture of each in the wardrobe, on foot and in battle pose."""
import asyncio
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; S=asyncio.sleep; out={}
    for _ in range(60):
        if g('Mode')==1 and g('WarpT')<=0: break
        await b.press('X' if g('Mode') in (4,7,8,9,10,12,16,19,20) else 'E',.02); await S(.04)
    L=g('Look'); old=list(L); C=list(g('StyleC')); out['counts']=C; out['names']=len(g('StyleN'))
    p.call_method('Go',(1,32,24,0)); await S(1.1); await b.press('Tab'); await S(.1)
    for _ in range(9):
        if g('Cursor')==0: break
        await b.press('S',.02)
    await b.press('E'); await S(.1); 
    for _ in range(4): await b.press('S',.02)
    await b.press('E'); await S(.3); out['mode']=g('Mode')
    def wear(**k):
        L=g('Look'); [L.__setitem__(i,v) for i,v in enumerate(old)]; L[0]=1
        for a,v in k.items(): L[int(a[1:])]=v
    for n,k in enumerate([dict(_5=20,_7=9,_4=0),dict(_5=23,_7=11,_4=0),dict(_5=26,_7=10,_4=6),dict(_5=3,_6=12,_7=12,_4=0),dict(_5=9,_6=14,_7=1,_4=11),dict(_5=13,_6=5,_7=9,_4=8)]):
        wear(**k); await S(.05); await b.shot('dr_%d'%n)
    # the row text must name the new pieces, and turning past the last piece must wrap around
    for _ in range(9):
        if g('Cursor')==5: break
        await b.press('S',.02)
    wear(_5=C[5]-1); await b.press('D'); await S(.05); out['wrap']=g('Look')[5]; await b.press('A'); await S(.05); out['last']=g('Look')[5]
    for _ in range(40):
        if g('Mode')==1: break
        await b.press('X',.03); await S(.04)
    for n,k in enumerate([dict(_5=21,_7=9,_4=0),dict(_5=4,_6=15,_7=11,_4=11)]): wear(**k); await S(.05); await b.shot('dw_%d'%n)
    L=g('Look'); [L.__setitem__(i,v) for i,v in enumerate(old)]; out['end']=(g('Mode'),list(g('Look'))==old); return out

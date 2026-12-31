import asyncio
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; out={}
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1.2)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    while g('Mode')==3: await b.press('E')
    R=g('Rides')
    for i in range(5): R[i]=1
    for n,x,y in(('a',17,14),('b',46,14),('c',42,28),('d',8,28)):
        p.go(1,x,y,0); await asyncio.sleep(3.2 if n=='a' else .8); await b.shot('al_'+n)
    for i in range(3): await b.press('R')
    out['ride']=g('Ride')
    for n,x,y,k in(('e',26,12,'A'),('f',16,13,'D'),('g',33,20,'W'),('h',32,20,'S')):
        p.go(1,x,y,1); await asyncio.sleep(.8); await b.press(k,.12); await asyncio.sleep(.35); await b.shot('al_'+n)
    return out

import asyncio
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    b.sol=g('Sol'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(.2)
    if g('Mode')==7: await b.press('W'); await b.press('E'); await asyncio.sleep(.2)
    out['old_save']=(g('Mode'),g('Area'),g('PX'),g('PY'),list(g('PSpecies')),len(g('Dex')))
    async def to(x,y): await b.go(lambda a,c:(a,c)==(x,y),end=__import__('time').time()+25)
    async def face(k): 
        await b.press(k); await asyncio.sleep(.35)
    await to(33,46); await b.shot('t1'); await b.press('S'); await asyncio.sleep(.9); b.sol=g('Sol')
    out['arrive']=(g('Area'),g('PX'),g('PY'),g('Region')); await b.shot('t2')
    async def talk(x,y,k,n):
        await to(x,y); await face(k); await b.press('E'); await asyncio.sleep(.1); out[n]=(g('Mode'),g('Line')[:40]); await b.press('E'); await b.shot('n'+n); await b.talk()
    await talk(36,3,'W','q'); await talk(43,12,'W','j')
    g('PHP')[0]=3; await talk(39,11,'W','y'); out['healed']=g('PHP')[0]
    await talk(29,25,'W','k'); await talk(36,37,'S','l'); await talk(23,36,'W','b'); await talk(33,43,'S','z'); await talk(12,26,'W','n')
    out['pos']=(g('PX'),g('PY')); return out

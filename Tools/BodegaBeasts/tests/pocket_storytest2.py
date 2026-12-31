import asyncio
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    await b.press('X'); await asyncio.sleep(.5); await b.press('E'); await asyncio.sleep(1)
    for i in range(14):
        if g('Mode')!=7: break
        await b.press('W' if i==0 else 'E'); await asyncio.sleep(.15)
    await asyncio.sleep(.4); out['your save opens the prologue']=(g('Mode'),g('Story'),list(g('PLevel')))
    for i in range(4): await b.press('X'); await asyncio.sleep(.3)
    out['then']=(g('Mode'),g('Story')); R=b.p
    await b.press('Tab'); await b.press('W'); await b.press('W'); await b.press('E'); await asyncio.sleep(.1); await b.shot('st_fix'); return out

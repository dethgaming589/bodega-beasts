import asyncio,time,os,shutil
async def run(unreal,call_tool,src,part):
    ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
    b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out={}; until=ns['until']; q=g('TTest')
    def art(x,y): return ((x+.5*(g('TW')-384))*g('TS'),(y+.5*(g('TH')-216))*g('TS'))
    async def tap(x,y):
        a=art(x,y); q.resize(0); q.append(a[0]); q.append(a[1]); await S(.09); q.resize(0); await S(.16)
    if g('Mode')==11:
        await S(.6)
        for _ in range(12):
            if g('Mode')!=11: break
            await b.press('E',.02); await S(.4)
        await until(lambda:g('Mode')==0,8)
    if part=='slots':
        out['boot']=(g('Mode'),g('SaveN'),list(g('SlotU')),list(g('SlotT')),list(g('SlotX')),len(g('SHP')))
        await b.shot('sl_title'); await b.press('S'); await b.press('E'); await S(.2); out['new']=(g('SlotStep'),g('Cursor')); await b.shot('sl_new')
        await b.press('W'); await b.press('E'); out['asks']=(g('Cursor'),g('Confirming'),len(g('SHP'))); await b.shot('sl_erase'); await b.press('S'); out['moved']=(g('Cursor'),g('Confirming'))
        await b.press('E'); await S(.6); out['made']=(g('Mode'),g('SaveN'),len(g('PHP')),len(g('SHP')),g('Coins'),g('Ride'))
        out['files']=sorted(os.listdir(src+'../SaveGames'))
        # leave the new game through the splash code path: back to the title by saving
        for _ in range(60):
            if g('Mode') in(16,7,1): break
            await b.press('E',.03); await S(.05)
        out['then']=(g('Mode'),g('PlayerN'))
    if part=='switch':
        out['boot']=(g('Mode'),g('SaveN'),list(g('SlotU')),list(g('SlotT')),len(g('PHP')),len(g('SHP')))
        await b.press('E'); await S(.2); out['list']=(g('SlotStep'),g('Cursor')); await b.shot('sl_list')
        await b.press('S'); await b.press('E'); await S(.1); out['empty']=(g('Msg'),g('SlotStep'),g('Mode')) if g('Cursor')==2 else g('Cursor')
        while g('Cursor')!=0: await b.press('S')
        await b.press('E'); await S(.5); out['mine']=(g('Mode'),g('SaveN'),g('PlayerN'),len(g('PHP')),len(g('SHP')),g('Coins'),g('Area'),g('PX'),g('PY'))
    return out

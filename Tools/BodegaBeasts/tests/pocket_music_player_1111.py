src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index
# music player: every row, battle songs only in battles
SN=T.get('x'); BATS=[6,7,20,21,22,8,9,23]; WALKS=[i for i in range(20) if i not in (6,7,8,9)]; bad=[]
j0,bj=g('Jam'),g('BJam')
async def player():
    await ns['menu'](b,g,2) if 0 else None
    for _ in range(12):
        await b.press('Tab',.04); await S(.2)
        if g('Mode')==4: break
    for _ in range(12):
        if g('Cursor')==5: break
        await b.press('S',.03); await S(.05)
    await b.press('E',.03); await S(.15)
await player(); out.append(('open',g('Mode'),g('Sub'),g('Cursor')))
async def goto(r):
    for _ in range(40):
        if g('Cursor')==r: return
        await b.press('S',.02); await S(.03)
for r in range(28):
    await goto(r); await b.press('E',.03); await S(.06); t=g('Tune')
    if r==0: ok=t not in BATS
    elif r<17: ok=t==WALKS[r-1]
    elif r==17: ok=t in WALKS
    elif r in (18,27): ok=t in BATS
    else: ok=t==BATS[r-19]
    if not ok: bad.append((r,t))
    if r in (4,21): await b.shot('mu_%d'%r)
await b.press('X',.03); await S(.2); out.append(('bad',bad,'after leaving',g('Tune') in WALKS,g('BJam')))
# a walking song picked; fights still get a battle song, and it goes back after
await ns['ready'](b,g,p); res=[]
for jr,br in ((3,18),(3,22),(17,27),(0,18)):
    await player(); await goto(jr); await b.press('E',.03); await S(.06); await goto(br); await b.press('E',.03); await S(.06); await b.press('X',.03); await S(.2); await ns['ready'](b,g,p); a=g('Tune'); p.call_method('PlayMusic',(2,)); c=g('Tune'); p.call_method('PlayMusic',(1,)); res.append((jr,br,a in WALKS,c in BATS,c,g('Tune') in WALKS))
out.append(res)
# a tap on a battle row and on a heading
await player(); await goto(20); p.call_method('TapMenu',(60.0,26.0+12*5+5)); out.append(('tap',g('Cursor'))); await b.press('X',.03); await S(.2); await ns['ready'](b,g,p); str(out)

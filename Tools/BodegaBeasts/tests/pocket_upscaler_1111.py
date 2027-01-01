src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index
# the menu row steps through all five; then the same place with each, and the frame rate
await ns['menu'](b,g,2) if False else None
seen=[]
for _ in range(12):
    await b.press('Tab',.04); await S(.2)
    if g('Mode')==4: break
for _ in range(12):
    if g('Cursor')==8: break
    await b.press('S',.03); await S(.06)
for k in range(5): await b.press('E',.03); await S(.25); seen.append(g('UpM')); await b.shot('um_%d'%g('UpM'))
out.append(seen); await ns['ready'](b,g,p)
async def setup_(k):
    for _ in range(12):
        await b.press('Tab',.04); await S(.2)
        if g('Mode')==4: break
    for _ in range(12):
        if g('Cursor')==8: break
        await b.press('S',.03); await S(.06)
    for _ in range(6):
        if g('UpM')==k: break
        await b.press('E',.03); await S(.1)
    await ns['ready'](b,g,p)
for k in (1,3,4,2):
    await setup_(k); p.go(1,32,24,0); await S(1.2); await ns['ready'](b,g,p); await S(.5); await b.shot('uw_%d'%k); f0=unreal.SystemLibrary.get_frame_count(); t0=time.time(); await S(2); out.append((g('UpM'),round((unreal.SystemLibrary.get_frame_count()-f0)/(time.time()-t0),1)))
await setup_(0); str(out)

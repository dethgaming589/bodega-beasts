src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index
# boat: every direction on the open sea, and in town water
for kind in (1,):
    p.go(1,32,24,0); await S(.9); p.call_method('StartVoyage',(kind,1)); await S(.4); await b.press('S',.8)
    for k in 'SADW':
        await b.press(k,.3); await S(.3); await b.shot('bt_%s'%k); out.append((g('Mode'),k,g('VoD')))
await ns['ready'](b,g,p); str(out)

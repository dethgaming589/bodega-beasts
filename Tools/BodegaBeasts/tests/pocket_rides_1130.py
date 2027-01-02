src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
for i in range(5): g('Rides')[i]=1
for k in (1,2):
    p.go(1,32,13,2); await S(1.1); await ns['ready'](b,g,p)
    for _ in range(6):
        if g('Ride')==k: break
        await b.press('R'); await S(.25)
    for d,key in enumerate('SADW'):
        await b.press(key,.12); await S(.35); await b.shot('r4_%d%d'%(k,d)); res.append((g('Ride'),g('Dir')))
p.go(0,18,31,1); await S(1.1); await ns['ready'](b,g,p); await b.press('A',.6); await S(.6)
for d,key in enumerate('SADW'):
    await b.press(key,.12); await S(.35); await b.shot('r4_4%d'%d); res.append((g('Afloat'),g('Dir')))
str(res)

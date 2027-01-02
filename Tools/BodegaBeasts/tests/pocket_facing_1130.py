src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]
for n,(me,foe) in enumerate(((7,104),(256,40),(60,256),(230,15))):
    for a in ('PSpecies','PLevel','PXP','PHP','PNick'):
        q=g(a)
        while len(q): q.pop()
    for a,v in (('PSpecies',me),('PLevel',40),('PXP',0),('PHP',150),('PNick','')): g(a).append(v)
    p.go(0,31,36,1); await S(1.0); await ns['ready'](b,g,p); p.call_method('StartBattle',(foe,5,0))
    for _ in range(60):
        if g('Phase')==1: break
        await b.press('E'); await S(.05)
    await S(.5); await b.shot('fc_%d'%n); out.append((g('FoeS'),g('OwnS'),g('Phase')))
    for _ in range(40):
        if g('Mode')==1: break
        await b.choose(0) if g('Phase')==1 else await b.press('E'); await S(.05)
    out.append(g('Mode'))
str(out)

src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]
for i in range(len(g('Beat'))): g('Beat')[i]=1
p.go(1,30,30,2); await S(1.2); await ns['ready'](b,g,p); out.append(g('Mode'))
for k in (1,2):
    for _ in range(6):
        if g('Ride')==k: break
        await b.press('R',.03); await S(.25)
    for key in 'DAWS':
        t=asyncio.ensure_future(b.press(key,.5)); await S(.2)
        await b.shot('rm_%d%s'%(k,key)); out.append((k,key,g('Ride'),g('Dir'),g('Moving'),round(g('MoveT'),2),g('PX'),g('PY'))); await t; await S(.4); await ns['ready'](b,g,p)
str(out)

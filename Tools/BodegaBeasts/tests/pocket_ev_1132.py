src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
call=lambda f,*a: p.call_method(f,tuple(a))
# young one grows up; two join; an egg hatches
for n,(was,now,mix) in enumerate(((5,6,-1),(0,7,14),(5,256,-9))):
    call('Grew',was,now,mix); call('ShowGrowth',1); await S(.6); await b.shot('ev_%d0'%n); res.append(g('Mode')); await S(4.2); await b.shot('ev_%d1'%n)
    await b.press('E'); await S(.4); res.append(g('Mode'))
str(res)

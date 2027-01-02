src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
for a,v in (('PSpecies',0),('PLevel',30),('PXP',0),('PHP',90),('PNick','')):
    q=g(a)
    while len(q): q.pop()
    q.append(v)
p.call_method('StartBattle',(104,10,0))
for _ in range(60):
    if g('Mode')==2 and g('Phase')==1: break
    await b.press('E'); await S(.1)
m=g('MvOff'); await b.press('R'); await S(.15); res.append(('R in main menu',g('MvOff')==1-m,g('Phase')==1)); await b.shot('r1_0')
p.call_method('TapPic',(80.0,52.0)); await S(.1); res.append(('label tap in main menu',g('MvOff')==m))
p.call_method('TapPic',(220.0,180.0)); await S(.2); res.append(('main menu still taps',g('Cursor')==0))
await b.press('E'); await S(.2); res.append(('attack menu',g('Phase')==2)); await b.press('R'); await S(.15); res.append(('R in attack menu',g('MvOff')==1-m)); await b.press('R')
await S(.1); await b.shot('r1_1'); str(res)

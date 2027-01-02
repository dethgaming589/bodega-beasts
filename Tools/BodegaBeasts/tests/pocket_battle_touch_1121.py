src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; q=g('TTest')
async def raw(u,w): q.resize(0); q.append(u*g('TS')); q.append(w*g('TS')); await S(.09); k=g('TGrab')[6]; q.resize(0); await S(.2); return k
pic=lambda x,y:(x+.5*(g('TW')-384),y+.5*(g('TH')-216)); c=g('TCell'); arrow=lambda dx,dy:(5+1.5*c+dx*c,g('TH')-g('TUp')-1.5*c+dy*c)
m0=g('TMid'); p.start_battle(5,12,0); await ns['until'](lambda:g('Phase')==1,14); await S(.3); out.append(('same place',m0==g('TMid'),g('TW'),g('TH')))
r=[g('Cursor')]
for d in ((1,0),(0,1),(-1,0),(0,-1)): out.append(await raw(*arrow(*d))); r.append(g('Cursor'))
out.append(r); out.append(('box',await raw(*pic(20,181)))); out.append(('fight',await raw(*pic(220,183)),g('Phase'))); out.append(('first move',await raw(*pic(20,181)),g('Chosen'),g('Phase')))
str(out)

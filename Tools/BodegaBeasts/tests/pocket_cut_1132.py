src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
call=lambda f,*a: p.call_method(f,tuple(a))
async def at(t):
    for _ in range(600):
        if g('GT')>=t: return
        await S(.03)
    raise Exception('clock stuck %s'%g('GT'))
# fusing, fusing with you, hatching
for tag,now,mix,ts in (('f',7,14,(1.2,3.2,4.6,6.4,7.5,8.25,9.5)),('y',7,-2,(1.2,4.4,6.4)),('h',256,-9,(1.9,3.2,4.3,6.0,6.95,8.5)),('m',7,-10,(8.0,))):
    call('Grew',0,now,mix); call('ShowGrowth',1); await S(.1); assert g('Mode')==14
    for k,t in enumerate(ts): await at(t); await b.shot('cu_%s%d'%(tag,k))
    await at((8.0 if mix>-9 else 6.6)+.8); await b.press('E'); await S(.3); res.append((tag,'closes',g('Mode')!=14,len(g('GOld'))==0))
# two in a row: E skips to the big moment of the first, next E opens the second
call('Grew',0,7,14); call('Grew',5,256,-9); call('ShowGrowth',1); await at(.8); await b.press('E'); await S(.1); t=g('GT'); res.append(('skip fuse',7.6<t<8.6,round(t,2)))
await at(8.7); await b.press('E'); await S(.1); res.append(('second starts',g('Mode')==14 and g('GT')<1,len(g('GOld'))))
await at(.8); await b.press('E'); await S(.1); t=g('GT'); res.append(('skip hatch',6.2<t<7.2,round(t,2))); await at(7.3); await b.press('E'); await S(.3); res.append(('done',g('Mode')!=14))
str(res)

src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
call=lambda f,*a: p.call_method(f,tuple(a))
def put(pre,l):
    for a in ('Species','Level','XP','HP','Nick'):
        q=g(pre+a)
        while len(q): q.pop()
    for sp,lv in l: g(pre+'Species').append(sp); g(pre+'Level').append(lv); g(pre+'XP').append(0); g(pre+'HP').append(50); g(pre+'Nick').append('')
g('Dex')[256]=1; put('P',[(0,20),(256,8),(5,10)]); put('N',[])
p.go(26,24,18,3); await S(1.2); await ns['ready'](b,g,p); await b.press('E'); await S(.2)
def tap(x,y): call('TapPic',x,y); call('TickNest')
tap(250.0,55.0); res.append(('first tap only picks',g('Cursor')==5 and len(g('NSpecies'))==0)); await S(.2)
tap(250.0,55.0); res.append(('second tap leaves friend',list(g('NSpecies'))==[5])); await S(.2)
tap(80.0,40.0); await S(.1); tap(80.0,40.0); res.append(('tap nest brings back',len(g('NSpecies'))==0,len(g('PSpecies'))==3)); await S(.2)
await b.press('X'); await S(.2)
for i in range(5): g('Rides')[i]=1
p.go(0,18,31,1); await S(1.2); await ns['ready'](b,g,p); await b.press('A',.3); await S(.6); res.append(('afloat',g('Afloat')))
for i,k in enumerate('SADW'):
    await b.press(k,.1); await S(.5); await b.shot('bt_%d'%i)
str(res)
